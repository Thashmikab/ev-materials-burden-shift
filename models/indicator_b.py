"""Differential material indicator B (decision D6).

B_m,i = I_m,i(BEV) - I_m,i(ICEV-p)   per vkm, per impact category i.

Positive B: the material adds burden in the BEV relative to the petrol car.
The same material tracing is used for both cars (csca_ev_full.py, steps 1-2):
traced foreground purchases plus composition-resolved aggregated components
(glider; BEV power electronics). Components left unresolved in csca_ev_full
(BEV electric motor, the ICE powertrain proxy) are reported as separate rows,
with their GREET copper and aluminium shown as an upper-bound extra, so B for
Cu and Al is given with and without them.

B is a complementary lens, not a decomposition of A (round 6, ChatGPT): the
material B values do not sum to the system difference unless non-material
carriers (electricity, fuel, direct emissions) are added.

Usage: python indicator_b.py YEAR CHEMISTRY  (LCIA env var: recipe | ef)
"""
import os, re, sys
import numpy as np, pandas as pd
import scipy.sparse as sp, scipy.sparse.linalg as spla

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import csca_ev_full as F

YEAR, CHEM = F.YEAR, F.CHEM


def trace(names, idx, A, Ad, M, cats, x, jC):
    n = len(names)
    mats = {m: np.zeros(len(cats)) for m in F.MAT_ORDER}
    kg = {m: 0.0 for m in F.MAT_ORDER}
    prod = x > 0
    for g, pat in F.TRACE.items():
        G = [i for i, k in names.items() if re.search(pat, k[0])]
        notG = np.ones(n, bool); notG[G] = False
        use = notG & prod
        q = ((-Ad[G][:, use]).toarray() * x[use]).sum(axis=1)
        mats[g] += M[:, G] @ q
        kg[g] += q.sum()
    for comp, (mix, _) in F.COMPONENTS.items():
        k = idx[comp]
        q_comp = -Ad[k, jC] * x[jC]
        if q_comp <= 0:
            continue
        for m, frac in mix.items():
            mats[F.merge(m)] += M[:, idx[F.EF_MARKET[m]]] * frac * q_comp
            kg[F.merge(m)] += frac * q_comp
    unres = {}
    for comp, (label, mix) in F.UNRESOLVED.items():
        k = idx[comp]
        q_comp = -Ad[k, jC] * x[jC]
        if q_comp <= 0:
            continue
        unres[label] = M[:, k] * q_comp
        for m in ("Copper", "Aluminium (cast)", "Aluminium (wrought)"):
            if m in mix:
                key = F.merge(m) + " (unresolved, GREET)"
                unres[key] = unres.get(key, 0) + M[:, idx[F.EF_MARKET[m]]] * mix[m] * q_comp
    return mats, kg, unres


def main():
    ic, ref = F.run(YEAR, F.COUNTRY, CHEM)
    names = {v: k for k, v in ic.inputs.items()}
    idx = {k[0]: i for i, k in names.items()}
    n = len(names)
    A = sp.csc_matrix(np.squeeze(ic.A[0, :, :, 0]))
    B = ic.B.interp(year=YEAR).values
    cats = list(ic.B.category.values)
    lu = spla.splu(A.T.tocsc())
    M = np.vstack([lu.solve(B[c]) for c in range(B.shape[0])])
    Ad = A.tocsr()
    out, kgs, tot = {}, {}, {}
    for pt in ("BEV", "ICEV-p"):
        f = np.zeros(n); f[idx[f"transport, car, {pt}, Medium"]] = 1.0
        x = spla.spsolve(A, f)
        mats, kg, unres = trace(names, idx, A, Ad, M, cats, x, idx[f"car, {pt}, Medium"])
        out[pt] = pd.DataFrame({**mats, **unres}, index=cats)
        kgs[pt] = pd.Series(kg) * 1e3
        tot[pt] = pd.Series(B @ x, index=cats)
    keep = [c for c in cats if c not in ("total", "Human noise impacts", "climate change w bio")]
    Ib, Ii = out["BEV"].loc[keep], out["ICEV-p"].loc[keep]
    cols = Ib.columns.union(Ii.columns)
    Bm = Ib.reindex(columns=cols, fill_value=0) - Ii.reindex(columns=cols, fill_value=0)
    sysdf = pd.DataFrame({"I_BEV": tot["BEV"], "I_ICEV": tot["ICEV-p"]}).loc[keep]
    sysdf["A"] = sysdf.I_ICEV - sysdf.I_BEV
    # B relative to the BEV total, comparable to CSCA S (Eq. 4)
    Brel = Bm.div(sysdf.I_BEV, axis=0)
    # CSCA attribution C = A * S for the same materials, for comparison
    S = Ib.div(sysdf.I_BEV, axis=0)
    C = S.mul(sysdf.A, axis=0)
    return sysdf, Ib, Ii, Bm, Brel, C, pd.DataFrame(kgs)


if __name__ == "__main__":
    sysdf, Ib, Ii, Bm, Brel, C, kg = main()
    tag = f"{YEAR}_{CHEM}_" + os.environ.get("LCIA", "recipe")
    with pd.ExcelWriter(f"indicator_b_{tag}.xlsx") as xw:
        sysdf.to_excel(xw, sheet_name="system")
        Ib.to_excel(xw, sheet_name="I_m BEV per vkm")
        Ii.to_excel(xw, sheet_name="I_m ICEV per vkm")
        Bm.to_excel(xw, sheet_name="B = BEV - ICEV")
        (Brel * 100).round(2).to_excel(xw, sheet_name="B as % of I_BEV")
        C.to_excel(xw, sheet_name="CSCA C = A x S")
        kg.to_excel(xw, sheet_name="material mass g per vkm")
    pd.set_option("display.width", 250, "display.max_columns", 30)
    show = ["Copper", "Aluminium", "Nickel", "Steel", "Lithium", "Cobalt"]
    print((Brel[show] * 100).round(1).to_string())
    print(kg.round(3).to_string())
