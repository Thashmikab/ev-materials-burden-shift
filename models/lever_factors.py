"""Route-level cradle-to-gate factors per kg for the supply-chain lever models.

Aluminium (cut-off, from the carculator-bundled ecoinvent background, both LCIA
methods, prospective background years 2020-2050):
  primary  : market for aluminium, primary, ingot  [IAI Area, EU27 & EFTA] and [RoW]
  secondary: treatment of aluminium scrap, post-consumer, prepared for recycling,
             at remelter [RER] (wrought) and at refiner [RER] (cast)
  baseline : market for aluminium, wrought alloy / cast alloy [GLO]
Copper is not resolved in this background (one aggregated cathode market), so
copper routes come from Thash's copper model (copper_routes.py).

Output: results/lever_factors_al.csv (year, method, route, category, per_kg)
"""
import os, sys, warnings
import numpy as np, pandas as pd
import scipy.sparse as sp, scipy.sparse.linalg as spla

warnings.filterwarnings("ignore")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

AL_ROUTES = {
    "Al primary EU27&EFTA": ("market for aluminium, primary, ingot", "IAI Area, EU27 & EFTA"),
    "Al primary RoW": ("market for aluminium, primary, ingot", "RoW"),
    "Al secondary wrought (remelter)": ("treatment of aluminium scrap, post-consumer, prepared for recycling, at remelter", "RER"),
    "Al secondary cast (refiner)": ("treatment of aluminium scrap, post-consumer, prepared for recycling, at refiner", "RER"),
    "Al market wrought (baseline)": ("market for aluminium, wrought alloy", "GLO"),
    "Al market cast (baseline)": ("market for aluminium, cast alloy", "GLO"),
    "Cu market cathode (baseline)": ("market for copper, cathode", "GLO"),
}


def factors(year, method):
    os.environ["LCIA"] = method
    import importlib, csca_ev
    importlib.reload(csca_ev)
    ic, _ = csca_ev.run(year, "GB", "NMC-622" if year == 2020 else "NMC-955")
    names = {v: k for k, v in ic.inputs.items()}
    A = sp.csc_matrix(np.squeeze(ic.A[0, :, :, 0]))
    B = ic.B.interp(year=year).values
    cats = list(ic.B.category.values)
    lu = spla.splu(A.T.tocsc())
    M = np.vstack([lu.solve(B[c]) for c in range(B.shape[0])])
    rows = []
    for route, (act, loc) in AL_ROUTES.items():
        hit = [i for i, k in names.items() if k[0] == act and k[1] == loc]
        if not hit:
            print("missing:", act, loc)
            continue
        i = hit[0]
        sign = 1.0   # all listed activities output the aluminium product (ref_product column)
        for c, cat in enumerate(cats):
            rows.append((year, method, route, names[i][3], cat, sign * M[c, i]))
    return rows


if __name__ == "__main__":
    out = []
    for y in (2020, 2030, 2040, 2050):
        for m in ("recipe", "ef"):
            out += factors(y, m)
    df = pd.DataFrame(out, columns=["year", "method", "route", "ref_product", "category", "per_kg"])
    df.to_csv(os.path.join(os.path.dirname(__file__), "..", "results", "lever_factors_al.csv"), index=False)
    gw = df[df.category.isin(["climate change"])]
    print(gw.pivot_table(index="route", columns=["method", "year"], values="per_kg").round(3).to_string())
    print(df[["route", "ref_product"]].drop_duplicates().to_string())
