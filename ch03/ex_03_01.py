import pandas as pd
s = pd.Series([4000, 6200], index=["B", "A"])
print(s.iloc[0], s.loc["A"])
