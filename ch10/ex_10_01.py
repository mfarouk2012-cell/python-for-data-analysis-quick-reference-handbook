import pandas as pd
d = pd.DataFrame({"b": ["A", "A", "B"],
                  "v": [30, 32, 40]})
g = d.groupby("b", dropna=False).v
print(g.agg("sum").tolist())
print(g.transform("sum").tolist())
