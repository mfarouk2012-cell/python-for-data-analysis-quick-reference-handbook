import pandas as pd
s = pd.DataFrame({"line": ["L1", "L2", "L3"],
                  "gross": [30, 32, 40]})
r = pd.DataFrame({"line": ["L1", "L1"],
                  "id": ["R1", "R2"]})
j = s.merge(r, how="left", on="line")
print(s.gross.sum(), j.gross.sum())
print(j.line.tolist())
