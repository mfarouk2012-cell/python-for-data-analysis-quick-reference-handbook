import pandas as pd
a = pd.Series([10, 32], index=["001", "002"])
b = pd.Series([10, 32], index=["002", "001"])
print(a.sum() == b.sum())
assert a.index.is_unique and b.index.is_unique
assert set(a.index) == set(b.index)
bad = a.ne(b.reindex(a.index))
print(a.index[bad].tolist())
