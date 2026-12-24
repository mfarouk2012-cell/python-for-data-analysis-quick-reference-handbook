import pandas as pd
x = pd.Series(["0.00", "1.25", None, "1,25"],
              dtype="string")
ok = x.str.fullmatch(r"[0-9]+\.[0-9]{2}",
                     na=False)
c = x[ok].str.replace(".", "", regex=False)
print(c.astype(int).tolist())
print(x[x.isna()].index.tolist(),
      x[~ok & x.notna()].index.tolist())
