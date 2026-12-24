import pandas as pd
d = pd.DataFrame({"b": ["A", None, "B"],
                  "v": [30, 32, 40]})
a = d.groupby("b").v.sum()
b = d.groupby("b", dropna=False).v.sum()
print(a.sum(), b.sum())
