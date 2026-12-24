import pandas as pd
r = pd.DataFrame({"id": ["R1", "R2"],
                  "line": ["L1", "L1"],
                  "qty": [2, 2]})
used = r.groupby("line").qty.cumsum()
print(r.loc[used > 3, "id"].tolist())
