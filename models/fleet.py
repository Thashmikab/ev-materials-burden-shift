"""UK BEV fleet cohort model driven by FES 2025 (ED5) car stocks.

New registrations are backed out of the stock path:
    sales(t) = stock(t) - stock(t-1) + retirements(t)
where retirements come from a Weibull survival curve applied to every earlier
cohort. Stock before 2023 is initialised from a back-cast of earlier
registrations (exponential growth from 2012), scaled so that surviving cars
match the FES 2023 BEV stock.

Usage: python fleet.py [shape] [scale]   (Weibull, default 4.0, 16.0 yr)
"""
import sys
import numpy as np, pandas as pd

K = float(sys.argv[1]) if len(sys.argv) > 1 else 4.0      # Weibull shape
LAM = float(sys.argv[2]) if len(sys.argv) > 2 else 16.0   # Weibull scale, years
PATHWAYS = ["Holistic Transition", "Electric Engagement", "Hydrogen Evolution", "Falling Behind"]
BEV = "# Cars - Electric Vehicles - Battery Electric Vehicle"
TWH = "TWh Cars - Electricity - Battery Electric Vehicle"


def survival(age):
    return np.exp(-(np.maximum(age, 0) / LAM) ** K)


def run(stock, years, back_start=2012, growth=0.45):
    y0 = years[0]
    hist = np.arange(back_start, y0)
    shape = (1 + growth) ** (hist - back_start)
    surv0 = sum(s * survival(y0 - h) for h, s in zip(hist, shape))
    hist_sales = shape * stock[0] / surv0                       # matches FES stock in y0
    cohorts = dict(zip(hist, hist_sales))
    sales, retire = {}, {}
    for i, y in enumerate(years):
        alive_prev = sum(n * survival(y - 1 - c) for c, n in cohorts.items()) if i else stock[0]
        alive_now_old = sum(n * survival(y - c) for c, n in cohorts.items())
        retire[y] = alive_prev - alive_now_old if i else 0.0
        sales[y] = max(stock[i] - alive_now_old, 0.0) if i else 0.0
        if i:
            cohorts[y] = sales[y]
    return pd.Series(sales), pd.Series(retire)


def main():
    ed5 = pd.read_csv("/home/claude/data/fes_wb/fes2025_cars.csv")
    years = [int(c) for c in ed5.columns if c.isdigit()]
    out = []
    for p in PATHWAYS:
        st = ed5[(ed5["Data item"] == BEV) & (ed5.Pathway == p)][[str(y) for y in years]].values.ravel()
        twh = ed5[(ed5["Data item"] == TWH) & (ed5.Pathway == p)][[str(y) for y in years]].values.ravel()
        s, r = run(st, years)
        out.append(pd.DataFrame({"pathway": p, "year": years, "bev_stock": st, "new_bev": s.values,
                                 "retired_bev": r.values, "kwh_per_car": twh * 1e9 / st}))
    df = pd.concat(out)
    df.to_csv(f"fleet_{K}_{LAM}.csv", index=False)
    return df


if __name__ == "__main__":
    df = main()
    pd.set_option("display.width", 200)
    show = df[df.year.isin([2025, 2030, 2035, 2040, 2045, 2050])]
    print((show.pivot(index="year", columns="pathway", values="new_bev") / 1e6).round(2).to_string())
    print()
    print((show.pivot(index="year", columns="pathway", values="retired_bev") / 1e6).round(2).to_string())
    print()
    tot = df.groupby("pathway").new_bev.sum() / 1e6
    print("cumulative new BEVs 2024-2050 (millions):", tot.round(1).to_dict())
