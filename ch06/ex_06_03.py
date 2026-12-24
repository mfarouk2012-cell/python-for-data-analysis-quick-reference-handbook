import pandas as pd
x = pd.Series([800, None], dtype="Int64")
full = x.sum(min_count=len(x))
print(x.sum(), pd.isna(full))
