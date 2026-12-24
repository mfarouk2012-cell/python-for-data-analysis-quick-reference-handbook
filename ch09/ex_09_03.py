import pandas as pd
d = pd.DataFrame({"b": ["A", "A"],
                  "day": [1, 1], "v": [30, 32]})
r = d.pivot_table(index="b", columns="day",
                  values="v", aggfunc="sum")
print(r.loc["A", 1])
