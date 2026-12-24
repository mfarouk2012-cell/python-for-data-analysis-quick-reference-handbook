import pandas as pd
t = pd.to_datetime(["2026-01-10", "2026-01-20",
                    "2026-01-25", "2026-02-03"],
                   utc=True)
cash = pd.Series([62, 40, -10, -10], index=t)
m = cash.resample("MS").sum(min_count=1)
print(m.tolist())
print(m.sum())
