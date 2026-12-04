"""Scrap-availability module (decision D9).

Secondary copper, aluminium and nickel recoverable each year from UK car
retirements, compared with the metal needed for new cars that year.

Inputs (repo-relative):
  data/fes2025_cars.csv                 FES 2025 ED5 car stocks by pathway
  results/material_content_per_car.csv  kg of Cu/Al/Ni per car, by powertrain,
                                        component and vintage (2020-2050 anchors)
Method:
  * Cohort model as in fleet.py: Weibull survival (shape K, scale LAM),
    sales(t) = stock(t) - surviving earlier cohorts. BEVs are back-cast from 2012
    at 45%/yr growth; petrol cars (ICE + PHEV stock, PHEV treated as petrol
    content) are back-cast with constant historical sales.
  * Material content of a cohort is interpolated linearly between the anchor
    vintages; earlier vintages take the 2020 values.
  * Recovered metal = retirements x content x R2(component). R2 is the
    recycling-plant output rate (PEF definition): PEF Annex C v2.1 for
    vehicle parts, draft EV-battery annex Ares(2024)3131389 for the battery.
  * Upper-bound closed-loop recycled content R1_max(t) = recovered / demand,
    i.e. if every tonne recovered from UK cars went back into UK new cars.
Usage: python scrap.py [K] [LAM] [motor_R2]
"""
import sys
import numpy as np
import pandas as pd

ROOT = sys.argv[4] if len(sys.argv) > 4 else "/home/claude/ev-materials-burden-shift/"
K = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0
LAM = float(sys.argv[2]) if len(sys.argv) > 2 else 16.0
MOTOR_CU_R2 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.80
NO_LIGHTWEIGHTING = False   # D13 sensitivity: drop carculator glider-lightweighting Al

PATHWAYS = ["Holistic Transition", "Electric Engagement", "Hydrogen Evolution", "Falling Behind"]
ITEMS = {"BEV": ["# Cars - Electric Vehicles - Battery Electric Vehicle"],
         "ICEV-p": ["# Cars - Internal Combustion Engine",
                    "# Cars - Electric Vehicles - Plug-in Hybrid Electric Vehicle"]}
BACKCAST = {"BEV": 0.45, "ICEV-p": 0.0}

# R2 by (component, material). Annex C v2.1 rows: Aluminium/automotive 0.90;
# Copper/electrical applications (cables) 0.95; Copper/electronic 0.80;
# Copper/mechanical 0.80. Draft battery annex: Cu, Ni salts 0.9; Al pack
# (dismantling) 0.9; Al in cells 0.
R2 = {("glider", "Al"): 0.90, ("glider lightweighting", "Al"): 0.90, ("glider", "Cu"): 0.95,
      ("motor", "Al"): 0.90, ("motor", "Cu"): MOTOR_CU_R2,
      ("engine", "Al"): 0.90, ("engine", "Cu"): 0.80,
      ("electronics", "Al"): 0.90, ("electronics", "Cu"): 0.80,
      ("battery pack", "Al"): 0.90, ("battery cells", "Al"): 0.0,
      ("battery cells", "Cu"): 0.90, ("battery cells", "Ni"): 0.90}


def survival(age):
    return np.exp(-(np.maximum(age, 0) / LAM) ** K)


def cohorts(stock, years, growth, back_start=1990):
    """Return {cohort_year: sales} reproducing the stock path."""
    y0 = years[0]
    hist = np.arange(back_start if growth == 0 else 2012, y0)
    shape = (1 + growth) ** (hist - hist[0])
    scale = stock[0] / sum(s * survival(y0 - h) for h, s in zip(hist, shape))
    coh = dict(zip(hist.tolist(), (shape * scale).tolist()))
    for i, y in enumerate(years[1:], 1):
        alive_old = sum(n * survival(y - c) for c, n in coh.items())
        coh[y] = max(stock[i] - alive_old, 0.0)
    return coh


def content_table(cont, pt):
    """kg per car for every cohort year 1990-2050, by (component, material)."""
    t = cont[cont.powertrain == pt].pivot_table(index="vintage", columns=["component", "material"],
                                               values="kg_per_car")
    full = t.reindex(range(1990, 2051)).interpolate(limit_area="inside").bfill()
    return full


def main():
    ed5 = pd.read_csv(ROOT + "data/fes2025_cars.csv")
    cont = pd.read_csv(ROOT + "results/material_content_per_car.csv")
    if NO_LIGHTWEIGHTING:
        cont = cont[cont.component != "glider lightweighting"]
    years = [int(c) for c in ed5.columns if c.isdigit()]
    out = []
    for p in PATHWAYS:
        for pt, items in ITEMS.items():
            st = sum(ed5[(ed5["Data item"] == it) & (ed5.Pathway == p)][[str(y) for y in years]].values.ravel()
                     for it in items)
            coh = cohorts(st, years, BACKCAST[pt])
            ct = content_table(cont, pt)
            for y in years[1:]:
                ret = {c: n * (survival(y - 1 - c) - survival(y - c)) for c, n in coh.items() if c < y}
                for (comp, mat) in ct.columns:
                    contained = sum(r * ct.loc[c, (comp, mat)] for c, r in ret.items())
                    rec = contained * R2[(comp, mat)]
                    dem = coh[y] * ct.loc[y, (comp, mat)]
                    out.append((p, y, pt, comp, mat, contained / 1e6, rec / 1e6, dem / 1e6))
    df = pd.DataFrame(out, columns=["pathway", "year", "powertrain", "component", "material",
                                    "retired_contained_kt", "recovered_kt", "new_car_demand_kt"])
    tag = "_noLW" if NO_LIGHTWEIGHTING else ""
    df.to_csv(ROOT + f"results/scrap_{K}_{LAM}_motorR2-{MOTOR_CU_R2}{tag}.csv", index=False)
    return df


# UK-retention scenarios (rounds 6-7, ChatGPT; parameters checked by Claude 4 Dec).
# These give a UK-circularity indicator (UK ELV-to-UK automotive return), NOT the
# LCA recycled-content constraint, which is global-market based (Q8 / D12, proposed).
# e = share of recovered metal not processed in the UK.
#   closed_market     : e = 0 (theoretical UK upper bound).
#   uk_trade_retention: Al 0.5 (Make UK 2025/26: almost half of UK Al scrap is
#                       exported); Cu 1.0 = no UK secondary copper refining route
#                       (BGS OR/25/050), not an observed export share. Ni has no
#                       usable UK estimate (HS 750300 export quantities incomplete),
#                       so it is left out of this scenario.
#   half_retained     : half of the uk_trade_retention e (a policy case: new UK
#                       processing capacity).
TRADE = {"closed_market": {"Cu": 0.0, "Al": 0.0, "Ni": 0.0},
         "uk_trade_retention": {"Cu": 1.0, "Al": 0.5, "Ni": float("nan")}}
TRADE["half_retained"] = {m: e / 2 for m, e in TRADE["uk_trade_retention"].items()}

# Global-market reference bounds for recycled input (D12), and the named
# expansion scenario GSSE-2050 (Global Secondary-Supply Expansion; round 8).
#   Cu: 0.17 secondary refined share of refined output, 2024 (ICSG World Copper
#       Factbook 2025, 4.7 of 27.5 Mt). 2050: 0.41, IEA Global Critical Minerals
#       Outlook 2026, STEPS, secondary refined production share of demand
#       excluding direct-use scrap (read from a chart by ChatGPT; to confirm).
#   Al: 0.34 recycled share of production (IAI material flow model, 33 of 97 Mt).
#       2050: 0.50, IAI ("recycled aluminium could meet half of demand by 2050";
#       includes pre-consumer scrap).
#   Ni: all-nickel secondary share 0.26 in 2023 (OECD 2026, Enhancing Resilience
#       Through Traceability, citing IEA; includes direct-use scrap, dominated by
#       stainless steel) is context only, NOT a battery-grade nickel sulfate bound.
#       2050: ~0.30 under IEA NZE excluding steel-sector recycling (IEA 2024,
#       Recycling of Critical Minerals; to confirm). The battery-grade sulfate
#       bound stays unresolved (NaN) until a product-specific source is found.
GLOBAL_REF = {"Cu": 0.17, "Al": 0.34, "Ni": float("nan")}
GSSE_2050 = {"Cu": 0.41, "Al": 0.50, "Ni": float("nan")}
NI_CONTEXT = {"all_nickel_2023": 0.26, "iea_nze_2050_excl_steel": 0.30}


def global_bound(year, metal, scenario="reference"):
    """Global recycled-input bound: flat reference, or linear to GSSE-2050."""
    r0 = GLOBAL_REF[metal]
    if scenario == "reference":
        return r0
    y0 = 2024
    return r0 + (GSSE_2050[metal] - r0) * min(max(year - y0, 0) / (2050 - y0), 1.0)


def domestic_bound(df):
    """UK-retained recycled-content bound per pathway, year, material and trade scenario."""
    g = df.groupby(["pathway", "year", "material"])[["recovered_kt", "new_car_demand_kt"]].sum().reset_index()
    out = []
    for sc, e in TRADE.items():
        h = g.copy()
        h["scenario"] = sc
        h["retained_kt"] = h.recovered_kt * (1 - h.material.map(e))
        h["R1_bound"] = h.retained_kt / h.new_car_demand_kt
        out.append(h)
    return pd.concat(out)


if __name__ == "__main__":
    d = main()
    domestic_bound(d).to_csv(ROOT + f"results/scrap_trade_{K}_{LAM}.csv", index=False)
