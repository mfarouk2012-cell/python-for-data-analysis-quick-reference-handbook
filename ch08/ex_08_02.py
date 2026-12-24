import pandas as pd
s = pd.DataFrame({"line": ["L1", "L2"]})
r = pd.DataFrame({"line": ["L1", "L9"]})
assert not (s.line.hasnans or r.line.hasnans)
m = s.merge(r, on="line", how="outer",
            indicator=True)
bad = m["_merge"].eq("right_only")
print(m.loc[bad, "line"].tolist())
