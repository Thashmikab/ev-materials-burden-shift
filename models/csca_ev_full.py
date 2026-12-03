"""Full-material CSCA for a battery EV replacing a petrol car (UK, carculator + ecoinvent).

CSCA (Bandara et al.), per impact category i and material m:
  A_i    = I_i^ICEV - I_i^BEV           system-level avoided impact per vkm   (Eq. 3)
  S_m,i  = I_m,i / I_i^BEV              material contribution share           (Eq. 4)
  C_m,i  = A_i * S_m,i                  signed attribution                    (Eq. 5)
  NI_m,i = I_m,i - C_m,i                net attributed impact                 (Eq. 6)

How I_m,i is built:
1. Resolved foreground (the NMC battery supply chain, glider lightweighting):
   every purchase of a material-market product by an activity outside that
   material group, times the product's cumulative cradle-to-gate impact.
   Only activities with positive scaling (production, not end-of-life) count.
2. Aggregated components (glider, motor, power electronics, the ICE dataset
   carculator uses for the remaining drivetrain): component mass x GREET
   material composition x ecoinvent material factor (CSCA Eq. 2, Q x EF).
   The rest of each component's impact (forming, assembly, electronics,
   energy) is kept as a "manufacturing/other" residual, so carriers sum to
   the carculator total.
Non-material carriers are reported as well: charging electricity, battery
cell manufacturing and other battery parts, road infrastructure, maintenance,
direct emissions, end-of-life treatment.

Composition sources: Argonne GREET vehicle material composition memo (Oct 2020,
Table 4: body, chassis, ICEV powertrain) and Burnham (2012) GREET update
(Table 10: traction motor, electronic controller). Average plastic is proxied
by polypropylene and steel by low-alloyed steel.

Usage: python csca_ev_full.py YEAR CHEMISTRY   (e.g. 2020 NMC-622)
"""
import sys, re, warnings
import numpy as np, pandas as pd
import scipy.sparse as sp, scipy.sparse.linalg as spla

warnings.filterwarnings("ignore")
sys.path.insert(0, ".")
from csca_ev import run

YEAR = int(sys.argv[1]) if len(sys.argv) > 1 else 2020
CHEM = sys.argv[2] if len(sys.argv) > 2 else "NMC-622"
COUNTRY = "GB"

# material -> ecoinvent market used as its cradle-to-gate factor (EF_m)
EF_MARKET = {
    "Steel": "market for steel, low-alloyed",
    "Cast iron": "market for cast iron",
    "Aluminium (wrought)": "market for aluminium, wrought alloy",
    "Aluminium (cast)": "market for aluminium, cast alloy",
    "Copper": "market for copper, cathode",
    "Magnesium": "market for magnesium",
    "Plastics": "market for polypropylene, granulate",
    "GFRP": "market for glass fibre reinforced plastic, polyamide, injection moulded",
    "Rubber": "market for synthetic rubber",
    "Glass": "market for flat glass, uncoated",
}

# GREET compositions (mass fractions)
BODY = {"Steel": .653, "Aluminium (wrought)": .031, "Aluminium (cast)": .002, "Copper": .019,
        "GFRP": .008, "Glass": .044, "Plastics": .217, "Rubber": .018}
CHASSIS = {"Steel": .668, "Aluminium (wrought)": .015, "Aluminium (cast)": .186, "Copper": .013,
           "Magnesium": .001, "GFRP": .002, "Plastics": .023, "Rubber": .092}
wb, wc = 51.6, 24.8                           # GREET EV car mass shares of body and chassis
GLIDER = {m: (wb * BODY.get(m, 0) + wc * CHASSIS.get(m, 0)) / (wb + wc) for m in set(BODY) | set(CHASSIS)}
ICE_PT = {"Steel": .424, "Aluminium (wrought)": .048, "Aluminium (cast)": .223, "Copper": .068,
          "GFRP": .025, "Plastics": .190, "Rubber": .022}
MOTOR = {"Steel": .361, "Aluminium (cast)": .361, "Copper": .278}
ELECTRONICS = {"Steel": .05, "Aluminium (cast)": .47, "Copper": .082, "Plastics": .238, "Rubber": .037}

COMPONENTS = {   # aggregated dataset -> (composition, residual carrier label)
    "market for glider, passenger car": (GLIDER, "Glider forming, assembly & other parts"),
    "market for inverter, for electric passenger car": (ELECTRONICS, "Power electronics (circuit boards, components)"),
    "market for charger, electric passenger car": (ELECTRONICS, "Power electronics (circuit boards, components)"),
    "market for converter, for electric passenger car": (ELECTRONICS, "Power electronics (circuit boards, components)"),
    "market for power distribution unit, for electric passenger car": (ELECTRONICS, "Power electronics (circuit boards, components)"),
}
# GREET compositions overshoot these ecoinvent datasets (materials > 100% of the
# dataset's impact in toxicity categories), so they stay unresolved carriers.
# Their GREET copper is used only for the copper upper bound.
UNRESOLVED = {
    "market for electric motor, electric passenger car": ("Electric motor (unresolved)", MOTOR),
    "market for internal combustion engine, passenger car": ("Drivetrain, ICE-dataset proxy (unresolved)", ICE_PT),
}

# groups traced through the resolved foreground (battery + lightweighting)
TRACE = {
    "Lithium": r"^market for lithium (carbonate|hydroxide)|^market for lithium$|^market for lithium chloride",
    "Nickel": r"^market for nickel sulfate|^market for nickel, class 1",
    "Cobalt": r"^market for cobalt$|^cobalt sulfate production|^cobalt hydroxide",
    "Manganese": r"^market for manganese (sulfate|dioxide)",
    "Copper": r"^market for copper, (cathode|anode)$",
    "Aluminium": r"^market for aluminium, (primary, ingot|wrought alloy|cast alloy)|^market for aluminium alloy, AlLi",
    "Graphite": r"^market for (graphite|anode, graphite|anode, silicon coated graphite)",
    "Steel": r"^market for steel, (low-alloyed|unalloyed|chromium steel 18/8)",
}
MAT_ORDER = ["Steel", "Aluminium", "Copper", "Plastics", "Rubber", "Glass", "Cast iron", "Magnesium", "GFRP",
             "Lithium", "Nickel", "Cobalt", "Manganese", "Graphite"]


def merge(name):
    return "Aluminium" if name.startswith("Aluminium") else name


def main():
    ic, ref = run(YEAR, COUNTRY, CHEM)
    names = {v: k for k, v in ic.inputs.items()}
    idx = {k[0]: i for i, k in names.items()}
    n = len(names)
    A = sp.csc_matrix(np.squeeze(ic.A[0, :, :, 0]))
    B = ic.B.interp(year=YEAR).values
    cats = list(ic.B.category.values)
    lu = spla.splu(A.T.tocsc())
    M = np.vstack([lu.solve(B[c]) for c in range(B.shape[0])])     # cumulative impact per unit
    Ad = A.tocsr()

    def solve(name):
        f = np.zeros(n); f[idx[name]] = 1.0
        return spla.spsolve(A, f)

    xB, xI = solve("transport, car, BEV, Medium"), solve("transport, car, ICEV-p, Medium")
    totB, totI = B @ xB, B @ xI
    jT, jC = idx["transport, car, BEV, Medium"], idx["car, BEV, Medium"]

    mats = {m: np.zeros(len(cats)) for m in MAT_ORDER}
    other = {}                                      # non-material carriers
    kg = {m: 0.0 for m in MAT_ORDER}

    # 1. traced foreground material flows (production activities only)
    prod = xB > 0
    for g, pat in TRACE.items():
        G = [i for i, k in names.items() if re.search(pat, k[0])]
        notG = np.ones(n, bool); notG[G] = False
        use = notG & prod
        flows = (-Ad[G][:, use]).toarray() * xB[use]
        q = flows.sum(axis=1)
        mats[g] += M[:, G] @ q
        kg[g] += q.sum()

    # 2. aggregated components: composition x EF, residual as manufacturing/other
    comp_check = {}
    for comp, (mix, label) in COMPONENTS.items():
        k = idx[comp]
        q_comp = -Ad[k, jC] * xB[jC]                # kg of component per vkm
        if q_comp <= 0:
            continue
        I_comp = M[:, k] * q_comp
        I_mat = np.zeros(len(cats))
        for m, frac in mix.items():
            I = M[:, idx[EF_MARKET[m]]] * frac * q_comp
            mats[merge(m)] += I; kg[merge(m)] += frac * q_comp; I_mat += I
        other[label] = other.get(label, 0) + (I_comp - I_mat)
        comp_check[comp] = pd.Series(I_mat / I_comp, index=cats)
    cu_extra = np.zeros(len(cats))
    for comp, (label, mix) in UNRESOLVED.items():
        k = idx[comp]
        q_comp = -Ad[k, jC] * xB[jC]
        other[label] = M[:, k] * q_comp
        cu_extra += M[:, idx[EF_MARKET["Copper"]]] * mix["Copper"] * q_comp
        I_mat = sum(M[:, idx[EF_MARKET[m]]] * f * q_comp for m, f in mix.items())
        comp_check[comp] = pd.Series(I_mat / other[label], index=cats)

    # 3. non-material carriers from the first tier of the BEV
    first = {}
    for par in (jT, jC):
        for k in np.nonzero(Ad[:, par].toarray().ravel())[0]:
            if k in (jT, jC):
                continue
            first[names[k][0]] = first.get(names[k][0], 0) + M[:, k] * (-Ad[k, par] * xB[par])
    battery_total = first.pop([k for k in first if k.startswith("market for battery")][0])
    lightweight_total = first.pop("glider lightweighting")
    for comp in list(COMPONENTS) + list(UNRESOLVED):
        first.pop(comp, None)
    # battery residual = battery total + lightweighting - traced material impacts
    traced = {}
    for g, pat in TRACE.items():
        G = [i for i, k in names.items() if re.search(pat, k[0])]
        notG = np.ones(n, bool); notG[G] = False
        use = notG & prod
        traced[g] = M[:, G] @ ((-Ad[G][:, use]).toarray() * xB[use]).sum(axis=1)
    other["Battery cell manufacturing & other battery parts"] = battery_total + lightweight_total - sum(traced.values())
    other["Charging electricity"] = sum(v for k, v in first.items() if "electricity" in k)
    other["Road & road maintenance"] = sum(v for k, v in first.items() if "road" in k)
    other["Car maintenance"] = sum(v for k, v in first.items() if k.startswith("maintenance"))
    other["End-of-life treatment"] = sum(v for k, v in first.items() if k.startswith("market for used"))
    listed = [k for k in first if "electricity" in k or "road" in k or k.startswith("maintenance") or k.startswith("market for used")]
    other["Direct emissions (abrasion, refrigerant)"] = sum(v for k, v in first.items() if k not in listed) \
        + B[:, jT] * xB[jT] + B[:, jC] * xB[jC]

    carriers = {**{m: mats[m] for m in MAT_ORDER}, **other}
    I = pd.DataFrame(carriers, index=cats)
    keep = [c for c in cats if c not in ("total", "Human noise impacts", "climate change w bio")]
    I = I.loc[keep]
    sysdf = pd.DataFrame({"I_BEV": totB, "I_ICEV": totI}, index=cats).loc[keep]
    sysdf["A"] = sysdf.I_ICEV - sysdf.I_BEV
    sysdf["direction"] = np.where(sysdf.A > 0, "benefit", "burden shift")
    sysdf["closure"] = I.sum(axis=1) / sysdf.I_BEV               # should be 1.0
    S = I.div(sysdf.I_BEV, axis=0)
    NI = I - S.mul(sysdf.A, axis=0)
    sysdf["S_Copper_upper (+GREET motor & drivetrain Cu)"] = (I["Copper"] + pd.Series(cu_extra, index=cats).loc[keep]) / sysdf.I_BEV
    return sysdf, I, S, NI, kg, pd.DataFrame(comp_check).loc[keep]


if __name__ == "__main__":
    sysdf, I, S, NI, kg, chk = main()
    tag = f"{YEAR}_{CHEM}_" + __import__("os").environ.get("LCIA", "recipe")
    pd.set_option("display.width", 300, "display.max_columns", 40)
    with pd.ExcelWriter(f"csca_ev_full_{tag}.xlsx") as xw:
        sysdf.to_excel(xw, sheet_name="system (Eq3)")
        (S * 100).round(2).to_excel(xw, sheet_name="S_share_% (Eq4)")
        NI.to_excel(xw, sheet_name="NI per vkm (Eq6)")
        I.to_excel(xw, sheet_name="I_m per vkm (Eq2)")
        pd.Series(kg, name="g per vkm").mul(1e3).to_excel(xw, sheet_name="material mass")
        (chk * 100).round(1).to_excel(xw, sheet_name="composition check %")
    print(sysdf.to_string())
    print()
    print((S * 100).round(1).T.to_string())
    print()
    print("mass g/vkm:", {k: round(v * 1e3, 3) for k, v in kg.items()})
    print()
    print("materials-by-composition as % of each aggregated component's impact:")
    print((chk * 100).round(0).to_string())
