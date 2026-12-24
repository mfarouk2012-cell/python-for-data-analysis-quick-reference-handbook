import pandas as pd
d = pd.DataFrame({"q": [3, 2]})
mask = d.q == 3
part = d.loc[mask]
part.loc[:, "q"] = 4
print(d.q.tolist())
d.loc[mask, "q"] = 4
print(d.q.tolist())
