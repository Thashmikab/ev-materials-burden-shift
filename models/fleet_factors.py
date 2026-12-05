"""Split vehicle impacts into a per-car production block and a per-km use block (D15).

For each car (BEV, ICEV-p), model year (2020, 2030, 2040, 2050) and LCIA method:
  production per car = cumulative impact of one unit of "car, <PT>, Medium"
                       minus its end-of-life block (vehicle and battery manufacture)
  end of life per car = waste outputs of the car activity (used Li-ion battery,
                       used powertrain), booked in the retirement year
  use per km         = total impact per vkm - production per car x (car units per vkm)
                       (energy chain, direct emissions, road, maintenance, end of life)
Material production per car is taken from the traced material impacts per vkm
(csca_ev_full / indicator_b workbooks) divided by car units per vkm.

Output: results/fleet_factors_{method}.csv
  columns: method, year, powertrain, block (production|use|<material>), category, value
  units: production and materials per car; use per km.
"""
import os, sys, warnings
import numpy as np, pandas as pd
import scipy.sparse as sp, scipy.sparse.linalg as spla

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
RES = os.path.join(HERE, "..", "results")
MATS = ["Steel", "Aluminium", "Copper", "Lithium", "Nickel", "Cobalt", "Manganese", "Graphite"]


def factors(year, method):
    os.environ["LCIA"] = method
    import importlib, csca_ev
    importlib.reload(csca_ev)
    chem = "NMC-622" if year == 2020 else "NMC-955"
    ic, _ = csca_ev.run(year, "GB", chem)
    names = {v: k for k, v in ic.inputs.items()}
    idx = {k[0]: i for i, k in names.items()}
    A = sp.csc_matrix(np.squeeze(ic.A[0, :, :, 0]))
    B = ic.B.interp(year=year).values
    cats = list(ic.B.category.values)
    lu = spla.splu(A.T.tocsc())
    M = np.vstack([lu.solve(B[c]) for c in range(B.shape[0])])
    rows = []
    bev_wb = pd.read_excel(os.path.join(RES, f"csca_ev_full_{year}_{chem}_{method}.xlsx"), "I_m per vkm (Eq2)", index_col=0)
    ib_wb = pd.read_excel(os.path.join(RES, f"indicator_b_{year}_{chem}_{method}.xlsx"), "I_m ICEV per vkm", index_col=0)
    for pt in ("BEV", "ICEV-p"):
        f = np.zeros(A.shape[0]); f[idx[f"transport, car, {pt}, Medium"]] = 1.0
        x = spla.spsolve(A.tocsc(), f)
        jc = idx[f"car, {pt}, Medium"]
        units = x[jc]                                   # car units per vkm
        total = B @ x
        prod_car = M[:, jc]
        use_km = total - prod_car * units
        # end-of-life: waste outputs of the car activity (used battery, used powertrain)
        col = A[:, jc].toarray().ravel()
        eol_car = np.zeros(len(cats))
        for k in np.nonzero(col)[0]:
            if k != jc and col[k] > 0 and names[k][0].startswith("market for used"):
                eol_car += -col[k] * M[:, k]
        for c, cat in enumerate(cats):
            rows.append((method, year, pt, "production", cat, prod_car[c] - eol_car[c]))
            rows.append((method, year, pt, "eol", cat, eol_car[c]))
            rows.append((method, year, pt, "use", cat, use_km[c]))
        wb = bev_wb if pt == "BEV" else ib_wb
        for m in MATS:
            if m in wb.columns:
                for cat in wb.index:
                    rows.append((method, year, pt, m, cat, wb.loc[cat, m] / units))
        print(pt, year, method, "car units per vkm", units, "-> lifetime km", round(1 / units))
    return rows


if __name__ == "__main__":
    out = []
    for y in (2020, 2030, 2040, 2050):
        for m in ("recipe", "ef"):
            out += factors(y, m)
    df = pd.DataFrame(out, columns=["method", "year", "powertrain", "block", "category", "value"])
    for m, d in df.groupby("method"):
        d.to_csv(os.path.join(RES, f"fleet_factors_{m}.csv"), index=False)
    cc = df[(df.category == "climate change") & df.block.isin(["production", "use"])]
    print(cc.pivot_table(index=["powertrain", "block"], columns=["method", "year"], values="value").round(4).to_string())
