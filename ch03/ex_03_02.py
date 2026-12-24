import pandas as pd
q = pd.Series([3, 2], index=["x", "y"])
p = pd.Series([1600, 1000], index=["y", "x"])
assert q.index.is_unique and p.index.is_unique
assert set(q.index) == set(p.index)
print((q * p).reindex(q.index).tolist())
