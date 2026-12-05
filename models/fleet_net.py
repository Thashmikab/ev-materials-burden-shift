"""Time-resolved fleet net impact of UK car electrification (D15).

For FES pathway p, calendar year t (2024-2050) and impact category i:
    Net_i(t) = N(t) [P_i^BEV(t) - P_i^ICE(t)]  +  V(t) [U_i^BEV(t) - U_i^ICE(t)]
N(t)  new BEVs registered in year t (fleet cohort model, FES 2025)
V(t)  BEV vehicle-km driven in year t
P     production impact per car of model year t (booked in the production year)
U     use-phase impact per km in calendar year t (energy chain, exhaust, road,
      maintenance, end of life)
The counterfactual is the same number of new cars and the same vehicle-km by
petrol cars, so Net > 0 is a burden shift and Net < 0 a benefit.

The production term is split into material carriers with the differential
indicator, N(t)[P_m^BEV - P_m^ICE], plus "other production". The split sums
exactly to the production difference.

Factors are linear between the 2020, 2030, 2040 and 2050 model runs.

Mileage: constant 12,000 km per car per year (main, as in carculator), or an
age-declining profile 15,000 exp(-0.05 a) km (sensitivity).

Levers (lever_ratios_*.csv) scale the copper and aluminium production impacts
of the BEV fleet only: the electric fleet's supply-chain choices, with the
petrol counterfactual kept at the reference supply. Applying the levers to both
fleets is a sensitivity (BOTH=True).
"""
import os
import numpy as np, pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results")
K, LAM = 4.0, 16.0
YEARS = np.arange(2024, 2051)
ANCHORS = [2020, 2030, 2040, 2050]
CARRIERS = ["Copper", "Aluminium", "Nickel", "Steel", "Lithium", "Cobalt", "Manganese", "Graphite"]
LEVER_MAT = {"Copper": "Cu", "Aluminium": "Al"}


def interp(df):
    """Rows indexed by anchor year -> every year 2020-2050, linear."""
    return df.reindex(range(2020, 2051)).interpolate()


def survival(a):
    return np.exp(-(np.maximum(a, 0) / LAM) ** K)


def vkm(fleet_p, profile="constant"):
    """BEV vehicle-km per calendar year from cohorts (back-cast as in fleet.py)."""
    years = fleet_p.year.values
    stock = fleet_p.bev_stock.values
    hist = np.arange(2012, years[0]); shape = 1.45 ** (hist - 2012)
    scale = stock[0] / sum(s * survival(years[0] - h) for h, s in zip(hist, shape))
    coh = dict(zip(hist, shape * scale))
    coh.update(dict(zip(years[1:], fleet_p.new_bev.values[1:])))
    km = (lambda a: 12000.0) if profile == "constant" else (lambda a: 15000.0 * np.exp(-0.05 * a))
    return pd.Series({t: sum(n * survival(t - c) * km(t - c) for c, n in coh.items() if c <= t) for t in years})


def run(method, profile="constant", both=False):
    ff = pd.read_csv(os.path.join(RES, f"fleet_factors_{method}.csv"))
    fl = pd.read_csv(os.path.join(RES, f"fleet_{K}_{LAM}.csv"))
    lr = pd.read_csv(os.path.join(RES, f"lever_ratios_{method}.csv"))
    cats = sorted(ff.category.unique())
    F = {}
    for (pt, blk), d in ff.groupby(["powertrain", "block"]):
        F[(pt, blk)] = interp(d.pivot_table(index="year", columns="category", values="value"))
    out = []
    cases = ["REF", "L1", "L1+L2k2", "L2k2"]
    LR = {(r.material, r.year, r.category, r.case): r.ratio_to_REF for r in lr.itertuples()}
    for p, fp in fl.groupby("pathway"):
        fp = fp.sort_values("year")
        V = vkm(fp, profile)
        N = fp.set_index("year").new_bev
        for t in YEARS:
            for case in cases:
                for cat in cats:
                    if cat in ("total", "Human noise impacts"):
                        continue
                    prodB = F[("BEV", "production")].loc[t, cat]; prodI = F[("ICEV-p", "production")].loc[t, cat]
                    use = V[t] * (F[("BEV", "use")].loc[t, cat] - F[("ICEV-p", "use")].loc[t, cat])
                    comp = {}
                    msum = 0.0
                    for m in CARRIERS:
                        b = F[("BEV", m)].loc[t, cat] if ("BEV", m) in F and cat in F[("BEV", m)] else 0.0
                        i = F[("ICEV-p", m)].loc[t, cat] if ("ICEV-p", m) in F and cat in F[("ICEV-p", m)] else 0.0
                        b, i = np.nan_to_num(b), np.nan_to_num(i)
                        msum += b - i
                        if case != "REF" and m in LEVER_MAT:
                            ratio = LR.get((LEVER_MAT[m], t, cat, case))
                            if ratio is not None and np.isfinite(ratio):
                                b = b * ratio; i = i * ratio if both else i
                        comp[m] = N[t] * (b - i)
                    comp["Other production"] = N[t] * ((prodB - prodI) - msum)
                    comp["Use phase"] = use
                    for k, v in comp.items():
                        out.append((p, t, case, cat, k, v))
    df = pd.DataFrame(out, columns=["pathway", "year", "case", "category", "component", "value"])
    tag = f"{method}_{profile}" + ("_both" if both else "")
    df.to_csv(os.path.join(RES, f"fleet_net_{tag}.csv"), index=False)
    return df


if __name__ == "__main__":
    for m in ("recipe", "ef"):
        run(m)
    run("recipe", profile="declining")
    run("recipe", both=True)
