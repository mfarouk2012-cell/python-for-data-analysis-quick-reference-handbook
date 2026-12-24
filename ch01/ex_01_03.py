import pandas as pd
q = pd.Series([3, 2, None], dtype="Int64")
s = q.to_frame("qty")
print(s.shape, s.qty.dtype)
print(q.count(), q.isna().sum())
