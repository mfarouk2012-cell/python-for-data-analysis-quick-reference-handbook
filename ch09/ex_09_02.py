import pandas as pd
d = pd.DataFrame({"b": ["A", "B"],
                  "Jan": [52, 40], "Feb": [-10, 0]})
t = d.melt("b", var_name="m", value_name="v")
r = t.pivot(index="b", columns="m", values="v")
print(len(t), t.v.sum())
print(r[d.columns[1:]].equals(d.set_index("b")))
