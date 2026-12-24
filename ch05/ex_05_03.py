import pandas as pd
s = pd.DataFrame({"sku": ["B", "C", "A"],
                  "net": [8, 3, 8]})
r = s.sort_values(["net", "sku"],
                  ascending=[False, True])
print(r.sku.tolist())
