"""Fill in the KNBS figure and the miss for any nowcast that can now be graded.

Only fills empty cells, so each quarter keeps the first figure it was graded on.
"""
import pandas as pd

tracker = pd.read_csv("data/forecast_tracker.csv", dtype={"quarter": str})
sectors = pd.read_csv("data/sectors_quarterly.csv", index_col=0)
sectors.index = pd.PeriodIndex(sectors.index, freq="Q")
growth = (sectors["gdp"].pct_change(4) * 100).round(2)

graded = 0
for i, row in tracker.iterrows():
    q = pd.Period(row["quarter"], freq="Q")
    if pd.isna(row["knbs_first_figure"]) and q in growth.index and pd.notna(growth[q]):
        tracker.loc[i, "knbs_first_figure"] = growth[q]
        tracker.loc[i, "miss"] = round(row["nowcast"] - growth[q], 2)
        graded += 1
        print(f"Graded {row['quarter']}: nowcast {row['nowcast']}, KNBS {growth[q]}, miss {tracker.loc[i, 'miss']}")

tracker.to_csv("data/forecast_tracker.csv", index=False)
done = tracker.dropna(subset=["miss"])
print(f"Newly graded: {graded} | Graded so far: {len(done)}", end="")
print(f" | Average miss: {done['miss'].abs().mean():.2f}" if len(done) else "")
