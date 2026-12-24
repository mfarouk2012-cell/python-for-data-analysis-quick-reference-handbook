import pandas as pd
raw = pd.Series([" East ", "EAST", None],
                dtype="string")
key = raw.str.strip().str.casefold()
print(raw.nunique(), key.nunique())
print(key.isna().sum())
