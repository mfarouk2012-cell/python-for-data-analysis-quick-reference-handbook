import pandas as pd
s = pd.DataFrame({"q": [3, 2, 4],
                  "p": [1000, 1600, 1000]},
                 index=["L1", "L2", "L3"])
events = pd.Series(["L1", "L1"])
counts = events.value_counts()
u = s.index.to_series().map(counts)
back = u.fillna(0).astype(int)
net = (s.q - back) * s.p
print(net.tolist())
print(net.sum())
