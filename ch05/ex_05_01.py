import pandas as pd
q = pd.Series([2, 1, 3])
ok = pd.Series([True, True, None],
               dtype="boolean")
take = (q >= 2) & ok
print(q[take.fillna(False)].index.tolist(),
      take.isna().sum())
