import pandas as pd
r = pd.DataFrame({"id": ["R1", "R1", "R2"],
                  "c": [1000, 1200, 1000]})
u = r.drop_duplicates()
bad = u.duplicated("id", keep=False)
print(u.loc[bad, "c"].tolist())
