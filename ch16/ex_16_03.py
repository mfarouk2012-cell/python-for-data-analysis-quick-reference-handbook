import pandas as pd
d = pd.DataFrame({"rev": [1, 2], "v": [10, 12]})
r = d.iloc[::-1]
def latest(x):
    assert x.rev.is_unique
    return x.sort_values("rev").v.iloc[-1]
print(d.v.iloc[0], r.v.iloc[0])
print(latest(d), latest(r))
