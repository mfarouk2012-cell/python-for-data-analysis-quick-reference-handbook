import pandas as pd
s = pd.DataFrame({"line": [1, 2, 3],
                  "c": [3000, 3200, 4000]})
r = pd.DataFrame({"line": [1, 1],
                  "back": [1000, 1000]})
u = r.groupby("line", as_index=False).sum()
j = s.merge(u, on="line", how="left",
            validate="one_to_one")
b = j.back.fillna(0).astype("int64")
print(j.c.sum(), (j.c - b).sum())
