"""CSCA screening: which materials carry the burden shift when a BEV replaces a petrol car?

Implements Eqs. 3-6 of the CSCA paper (Bandara et al.):
  A_i   = I_i^fossil - I_i^RE              system-level avoided impact (per vkm)
  S_m,i = I_m,i / I_i^RE                   material contribution share
  C_m,i = A_i * S_m,i                      signed attribution
  NI_m,i = I_m,i - C_m,i                   net attributed impact

Inventory and characterisation come from carculator (PSI), which bundles an
ecoinvent-linked A matrix and ReCiPe 2016 midpoint (H) B matrices.

Material-level impact I_m,i: for a group G of market activities (e.g. all
lithium carbonate / hydroxide markets), take every purchase of a G product by
an activity outside G and multiply it by that product's cumulative
cradle-to-gate impact. Purchases inside G (e.g. LiOH made from Li2CO3) are
excluded so nothing is counted twice within a group.

Only purchases are counted (cradle-to-gate, as in the CSCA paper). End-of-life
scrap credits, which appear as negative inputs, are excluded.
Charging electricity is reported as its own carrier: the electricity bought
directly by the BEV transport activity.

Usage: python csca_ev.py YEAR COUNTRY CHEMISTRY   (e.g. 2020 GB NMC-622)
"""
import sys, re, warnings, os
import numpy as np, pandas as pd
import scipy.sparse as sp, scipy.sparse.linalg as spla

warnings.filterwarnings("ignore")
from carculator import CarInputParameters, fill_xarray_from_input_parameters, CarModel, InventoryCar

YEAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2020
COUNTRY = sys.argv[2] if len(sys.argv) > 2 else "GB"
CHEM = sys.argv[3] if len(sys.argv) > 3 else "NMC-622"

GROUPS = {
    "Lithium": r"^market for lithium (carbonate|hydroxide)|^market for lithium$|^market for lithium chloride",
    "Nickel": r"^market for nickel sulfate|^market for nickel, class 1",
    "Cobalt": r"^market for cobalt$|^cobalt sulfate production|^cobalt hydroxide",
    "Manganese": r"^market for manganese (sulfate|dioxide)",
    "Copper": r"^market for copper, (cathode|anode)$",
    "Aluminium": r"^market for aluminium, (primary, ingot|wrought alloy|cast alloy)",
    "Graphite": r"^market for (graphite|anode, graphite|anode, silicon coated graphite)",
    "Steel": r"^market for steel, (low-alloyed|unalloyed|chromium steel 18/8)",
}


def run(year, country, chem="NMC-622"):
    tip = CarInputParameters(); tip.static()
    _, arr = fill_xarray_from_input_parameters(
        tip, scope={"powertrain": ["BEV", "ICEV-p"], "size": ["Medium"], "year": [year]})
    cm = CarModel(arr, cycle="WLTC", country=country,
                  energy_storage={"electric": {("BEV", "Medium", year): chem}})
    cm.set_all()
    ic = InventoryCar(cm, method=os.environ.get("LCIA", "recipe"), indicator="midpoint", scenario="SSP2-NPi")
    res = ic.calculate_impacts()
    ref = res.sum("impact").sel(size="Medium", year=year).squeeze().to_pandas()
    return ic, ref


def main():
    ic, ref = run(YEAR, COUNTRY, CHEM)
    names = {v: k for k, v in ic.inputs.items()}
    n = len(names)
    A = sp.csc_matrix(np.squeeze(ic.A[0, :, :, 0]) if ic.A.ndim == 4 else np.squeeze(ic.A[0]))
    years = list(ic.B.year.values)
    B = ic.B.interp(year=YEAR).values if YEAR not in years else ic.B.sel(year=YEAR).values
    cats = list(ic.B.category.values)

    def col(pattern):
        hits = [i for i, k in names.items() if re.search(pattern, k[0]) and "Medium" in k[0]]
        assert len(hits) == 1, (pattern, [names[h][0] for h in hits])
        return hits[0]

    rows = {}
    for pt in ["BEV", "ICEV-p"]:
        j = col(rf"^transport, car, {re.escape(pt)}, Medium$")
        f = np.zeros(n); f[j] = 1.0
        x = spla.spsolve(A, f)                      # scaling vector per vkm
        tot = B @ x
        rows[pt] = (j, x, tot)

    # cumulative impact per unit of every activity: M = B A^-1  (solve A^T M^T = B^T)
    lu = spla.splu(A.T.tocsc())
    M = np.vstack([lu.solve(B[c]) for c in range(B.shape[0])])   # cats x activities

    jB, xB, totB = rows["BEV"]
    _, _, totI = rows["ICEV-p"]
    Ad = A.tocsr()

    mat = {}
    for g, pat in GROUPS.items():
        G = [i for i, k in names.items() if re.search(pat, k[0])]
        notG = np.ones(n, bool); notG[G] = False
        # purchases of each G product by non-G activities: -A[j, i] * x_i  (inputs are negative in A)
        flows = (-Ad[G][:, notG]).toarray() * xB[notG]
        sub = np.where(flows > 0, flows, 0).sum(axis=1)   # purchases only, no scrap credits
        mat[g] = M[:, G] @ sub
        mat[g + "_kg"] = sub.sum()
        mat[g + "_members"] = [names[i][0] + " | " + names[i][2] for i in G]

    # charging electricity bought directly by the BEV transport activity
    E = [i for i, k in names.items() if "electricity" in k[0] and -Ad[i, jB] * xB[jB] > 0]
    mat["Charging electricity"] = M[:, E] @ np.array([-Ad[i, jB] * xB[jB] for i in E])
    mat["Charging electricity_members"] = [names[i][0] + " | " + names[i][1] for i in E]
    GROUPS_ALL = list(GROUPS) + ["Charging electricity"]

    out = pd.DataFrame({"I_BEV": totB, "I_ICEV": totI}, index=cats)
    # sanity check against carculator's own totals
    chk = ref.reindex(cats)
    out["carculator_BEV"] = chk["BEV"].values
    out["A (ICEV-BEV)"] = out.I_ICEV - out.I_BEV
    for g in GROUPS_ALL:
        I_m = mat[g]
        S = I_m / out.I_BEV
        C = out["A (ICEV-BEV)"] * S
        out[f"S_{g}"] = S
        out[f"NI_{g}"] = I_m - C
    # first-tier view: impact of each direct input to the BEV transport and car activities
    jcar = col(r"^car, BEV, Medium$")
    tier = {}
    for par in (jB, jcar):
        for k in np.nonzero(Ad[:, par].toarray().ravel())[0]:
            if k in (jB, jcar):
                continue
            q = -Ad[k, par] * xB[par]
            tier[names[k][0]] = tier.get(names[k][0], 0) + M[:, k] * q
    direct = B[:, jB] * xB[jB] + B[:, jcar] * xB[jcar]          # tailpipe-free direct emissions (abrasion etc.)
    tier["direct emissions (tyre/brake/road abrasion, noise)"] = direct
    tier = pd.DataFrame(tier, index=cats)
    tier = tier.div(out.I_BEV, axis=0)
    mat["tier1"] = tier

    # Eq. 2 sensitivity: same lithium quantity (Li-content basis) sourced as battery-grade LiOH (spodumene route)
    iLC = [i for i, k in names.items() if k[0] == "market for lithium carbonate, battery grade"][0]
    iLH = [i for i, k in names.items() if k[0] == "market for lithium hydroxide, battery grade"][0]
    q_lce = mat["Lithium_kg"]
    q_lioh = q_lce * (0.1879 / 0.1654)          # kg LiOH.H2O carrying the same Li as q_lce kg Li2CO3
    mat["EF_Li2CO3"] = M[:, iLC]; mat["EF_LiOH"] = M[:, iLH]
    out["S_Lithium_if_LiOH"] = (M[:, iLH] * q_lioh) / out.I_BEV
    out = out.drop(index=[c for c in ["total", "Human noise impacts", "climate change w bio"] if c in out.index])
    return out, mat, GROUPS_ALL


if __name__ == "__main__":
    out, mat, groups = main()
    pd.set_option("display.width", 250, "display.max_columns", 40)
    tag = f"{YEAR}_{COUNTRY}_{CHEM}"
    out.to_csv(f"csca_ev_{tag}.csv")
    print(out[["I_BEV", "carculator_BEV", "I_ICEV", "A (ICEV-BEV)"]].to_string())
    print()
    print((out[[c for c in out if c.startswith("S_")]] * 100).round(1).to_string())
    t = mat["tier1"].drop(index=[c for c in ["total", "Human noise impacts", "climate change w bio"] if c in mat["tier1"].index])
    t = t.loc[:, (t.abs() > 0.03).any()]
    t.to_csv(f"tier1_{tag}.csv")
    print()
    print((t * 100).round(1).to_string())
    print()
    print("EF per kg, Li2CO3 vs LiOH (climate, water):", mat["EF_Li2CO3"][[0, 17]], mat["EF_LiOH"][[0, 17]])
    for g in groups:
        if g + "_kg" in mat:
            print(f"{g}: {mat[g + '_kg'] * 1e3:.3f} g purchased per vkm ->", mat[g + "_members"])
        else:
            print(g, "->", mat[g + "_members"])
