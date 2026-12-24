import pandas as pd
i = pd.to_datetime(["2026-01-02", "2026-01-10"])
x = pd.Series([5, 7], index=i)
print(int(x.rolling(2).sum().iloc[-1]),
      int(x.rolling("2D").sum().iloc[-1]))
