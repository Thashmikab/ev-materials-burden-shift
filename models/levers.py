"""Copper and aluminium supply-chain lever models (D7, D8, D12).

For material m, product p, year t, case k, the cradle-to-gate factor per kg is
    EF_k(t) = r_k(t) * EF_sec,p(t) + (1 - r_k(t)) * sum_j w_k,j * EF_prim,j(t)
Cases (r = recycled input share; w = primary sourcing mix):
  REF   : r = global reference (D12: Cu 0.17, Al 0.34); w = world
          production-share mix (D14; Cu RER/RLA/RNA/RAS/AU/RoW, Al EU27&EFTA/RoW)
  L1    : r = GSSE-2050 global bound, linear 2024->2050 (Cu 0.41, Al 0.50)
  L2k   : preferential sourcing (D14): regions filled lowest-climate-change
          first, each capped at k x its world production share (k = 1, 2, 3);
          k = 1 reproduces REF. Chosen per year (the Al ranking changes as
          backgrounds decarbonise; Cu factors are static).
  L1+L2k: both
Effects are reported as ratios EF_k / EF_REF within this route model, then
applied to the vehicle-level material impacts I_m from the CSCA workbooks, so
the ecoinvent-market baseline of the vehicle LCA is kept.

Factor sources:
  Al: cut-off ecoinvent background bundled with carculator (lever_factors.py),
      both LCIA methods, prospective 2020-2050 (linear in between).
  Cu: Thash's copper model (copper-supply-chain-modelling-in-offshore,
      impacts.py; ecoinvent 3.9.1 APOS via SimaPro, ReCiPe 2016 only, static).
      PLACEHOLDER until the cut-off copper export (Q1).
Al product split (mass share wrought): GREET glider 0.295 (body/chassis
weighted); lightweighting, battery pack and cell foil wrought; motor and
electronics cast. One r is applied to both products (simplification).
"""
import os, sys
import numpy as np, pandas as pd, yaml

ROOT = "/home/claude/ev-materials-burden-shift/"
CU_REPO = "/home/claude/copper-supply-chain-modelling-in-offshore"
YEARS = list(range(2024, 2051))
REF = {"Cu": 0.17, "Al": 0.34}
GSSE = {"Cu": 0.41, "Al": 0.50}

CU_CAT = {  # copper model category -> carculator ReCiPe category
    "Global warming": "climate change", "Stratospheric ozone depletion": "ozone depletion",
    "Ionizing radiation": "ionising radiation",
    "Ozone formation, Human health": "photochemical oxidant formation: human health",
    "Fine particulate matter formation": "particulate matter formation",
    "Ozone formation, Terrestrial ecosystems": "photochemical oxidant formation: terrestrial ecosystems",
    "Terrestrial acidification": "acidification: terrestrial", "Freshwater eutrophication": "eutrophication: freshwater",
    "Marine eutrophication": "eutrophication: marine", "Terrestrial ecotoxicity": "ecotoxicity: terrestrial",
    "Freshwater ecotoxicity": "ecotoxicity: freshwater", "Marine ecotoxicity": "ecotoxicity: marine",
    "Human carcinogenic toxicity": "human toxicity: carcinogenic",
    "Human non-carcinogenic toxicity": "human toxicity: non-carcinogenic", "Land use": "land use",
    "Mineral resource scarcity": "material resources: metals/minerals",
    "Fossil resource scarcity": "energy resources: non-renewable", "Water consumption": "water use"}

# World production shares, 2024 (round 9, ChatGPT from BGS World Mineral Production
# 2020-2024; refined copper includes secondary, used as an availability proxy).
CU_SHARE = {"RER": 0.093, "RLA": 0.095, "RNA": 0.043, "RAS": 0.626, "AU": 0.015}
CU_SHARE["RoW"] = 1 - sum(CU_SHARE.values())            # rest of world (Africa etc.)
AL_SHARE = {"Al primary EU27&EFTA": 0.044, "Al primary RoW": 0.956}
KS = (1, 2, 3)   # L2: UK car sector may source up to k x a region's world share


def greedy_mix(factor_cc, shares, k):
    """Fill lowest-climate-change regions first, each capped at k x world share."""
    w, left = {}, 1.0
    for r in sorted(shares, key=lambda r: factor_cc[r]):
        w[r] = min(k * shares[r], left); left -= w[r]
    return w


WROUGHT = {"glider": 0.295, "glider lightweighting": 1.0, "battery pack": 1.0, "battery cells": 1.0,
           "motor": 0.0, "electronics": 0.0}


def gsse(year, m):
    return REF[m] + (GSSE[m] - REF[m]) * min(max(year - 2024, 0) / 26, 1.0)


def copper_factors():
    sys.path.insert(0, CU_REPO)
    cwd = os.getcwd(); os.chdir(CU_REPO)
    import impacts as I
    sc = yaml.safe_load(open("scenario.yaml")); os.chdir(cwd)
    prod = sc["production"]
    f = {"sec": I.first_impact_secondary(prod)}
    for r in ("RER", "RLA", "RNA", "RAS", "AU", "RoW"):
        f[r] = I.first_impact_primary(r, prod)
    df = pd.DataFrame(f, index=[CU_CAT[c] for c in I.categories]) / 1000.0   # per kg
    return df["sec"], df.drop(columns="sec")


def al_factors(method):
    al = pd.read_csv(ROOT + "results/lever_factors_al.csv")
    al = al[al.method == method].pivot_table(index="year", columns=["route", "category"], values="per_kg")
    al = al.reindex(range(2020, 2051)).interpolate()
    return al


def case_ratios(method):
    """EF_case / EF_REF per (material, year, category) for each case."""
    out = []
    # aluminium: vehicle-weighted wrought share from BEV content
    cont = pd.read_csv(ROOT + "results/material_content_per_car.csv")
    alc = cont[(cont.powertrain == "BEV") & (cont.material == "Al")]
    al = al_factors(method)
    cats = sorted({c for _, c in al.columns})
    for y in YEARS:
        v = min(max(y, 2020), 2050)
        c = alc[alc.vintage == (2020 if y < 2030 else 2030 if y < 2040 else 2040 if y < 2050 else 2050)]
        ws = (c.kg_per_car * c.component.map(WROUGHT)).sum() / c.kg_per_car.sum()
        cc = "climate change"
        prim = {r: {cat: al.loc[v, (r, cat)] for cat in cats} for r in AL_SHARE}
        mixes = {"REF": AL_SHARE}
        for k in KS:
            mixes[f"L2k{k}"] = greedy_mix({r: prim[r][cc] for r in AL_SHARE}, AL_SHARE, k)
        for cat in cats:
            sec = ws * al.loc[v, ("Al secondary wrought (remelter)", cat)] + (1 - ws) * al.loc[v, ("Al secondary cast (refiner)", cat)]
            P = {name: sum(w * prim[r][cat] for r, w in mx.items()) for name, mx in mixes.items()}
            ef = {"REF": REF["Al"] * sec + (1 - REF["Al"]) * P["REF"],
                  "L1": gsse(y, "Al") * sec + (1 - gsse(y, "Al")) * P["REF"]}
            for k in KS:
                ef[f"L2k{k}"] = REF["Al"] * sec + (1 - REF["Al"]) * P[f"L2k{k}"]
                ef[f"L1+L2k{k}"] = gsse(y, "Al") * sec + (1 - gsse(y, "Al")) * P[f"L2k{k}"]
            for kk, e in ef.items():
                out.append(("Al", y, cat, kk, e, e / ef["REF"] if ef["REF"] else np.nan))
    if method == "recipe":
        sec, prim = copper_factors()
        mixes = {"REF": CU_SHARE}
        for k in KS:
            mixes[f"L2k{k}"] = greedy_mix(prim.loc["climate change"].to_dict(), CU_SHARE, k)
        P = {name: sum(prim[r] * w for r, w in mx.items()) for name, mx in mixes.items()}
        for y in YEARS:
            for cat in sec.index:
                ef = {"REF": REF["Cu"] * sec[cat] + (1 - REF["Cu"]) * P["REF"][cat],
                      "L1": gsse(y, "Cu") * sec[cat] + (1 - gsse(y, "Cu")) * P["REF"][cat]}
                for k in KS:
                    ef[f"L2k{k}"] = REF["Cu"] * sec[cat] + (1 - REF["Cu"]) * P[f"L2k{k}"][cat]
                    ef[f"L1+L2k{k}"] = gsse(y, "Cu") * sec[cat] + (1 - gsse(y, "Cu")) * P[f"L2k{k}"][cat]
                for kk, e in ef.items():
                    out.append(("Cu", y, cat, kk, e, e / ef["REF"] if ef["REF"] else np.nan))
    return pd.DataFrame(out, columns=["material", "year", "category", "case", "EF_per_kg", "ratio_to_REF"])


def vehicle_effect(ratios, method):
    """Change in the BEV's material impact, as % of I_BEV and of the burden-shift gap |A|."""
    rows = []
    for y, chem in ((2030, "NMC-955"), (2040, "NMC-955"), (2050, "NMC-955")):
        wb = ROOT + f"results/csca_ev_full_{y}_{chem}_{method}.xlsx"
        sysd = pd.read_excel(wb, "system (Eq3)", index_col=0)
        Im = pd.read_excel(wb, "I_m per vkm (Eq2)", index_col=0)
        for m, col in (("Cu", "Copper"), ("Al", "Aluminium")):
            r = ratios[(ratios.material == m) & (ratios.year == y)].pivot(index="category", columns="case", values="ratio_to_REF")
            for cat in r.index.intersection(sysd.index):
                for k in [c for c in r.columns if c != "REF"]:
                    d = Im.loc[cat, col] * (r.loc[cat, k] - 1)
                    rows.append((y, m, cat, sysd.loc[cat, "direction"], k, 100 * d / sysd.loc[cat, "I_BEV"],
                                 100 * d / abs(sysd.loc[cat, "A"]) if sysd.loc[cat, "A"] else np.nan))
    return pd.DataFrame(rows, columns=["year", "material", "category", "direction", "case",
                                       "dI_pct_of_I_BEV", "dI_pct_of_|A|"])


def fleet_effect(ratios, method):
    """Cumulative 2024-2050 material impacts of new BEVs, HT pathway, per case."""
    sc = pd.read_csv(ROOT + "results/scrap_4.0_16.0_motorR2-0.8.csv")
    dem = sc[(sc.powertrain == "BEV")].groupby(["pathway", "year", "material"]).new_car_demand_kt.sum().reset_index()
    dem["material"] = dem.material.map({"Cu": "Cu", "Al": "Al", "Ni": "Ni"})
    x = ratios.merge(dem, on=["material", "year"])
    x["impact"] = x.EF_per_kg * x.new_car_demand_kt * 1e6       # kg x per-kg factor
    return x.groupby(["pathway", "material", "category", "case"]).impact.sum().reset_index()


if __name__ == "__main__":
    for method in ("recipe", "ef"):
        rt = case_ratios(method)
        rt.to_csv(ROOT + f"results/lever_ratios_{method}.csv", index=False)
        ve = vehicle_effect(rt, method)
        ve.to_csv(ROOT + f"results/lever_vehicle_effect_{method}.csv", index=False)
        fe = fleet_effect(rt, method)
        fe.to_csv(ROOT + f"results/lever_fleet_cumulative_{method}.csv", index=False)
