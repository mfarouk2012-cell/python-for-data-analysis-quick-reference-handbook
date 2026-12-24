import pandas as pd
r = pd.DataFrame({"id": ["R1", "R1", "R2"],
                  "line": ["L1"] * 3,
                  "units": [1, 1, 1]})
clean = r.drop_duplicates()
print(len(clean), clean.units.sum())
