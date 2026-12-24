import pandas as pd
t = pd.to_datetime(["2026-01-31 23:59:59",
                    "2026-02-01 00:00:00"], utc=True)
a = pd.Timestamp("2026-01-01", tz="UTC")
b = pd.Timestamp("2026-02-01", tz="UTC")
print(((a <= t) & (t < b)).tolist())
