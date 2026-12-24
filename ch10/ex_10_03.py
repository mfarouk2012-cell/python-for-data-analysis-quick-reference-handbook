import pandas as pd
d = pd.DataFrame({"sku": ["001", "002", "003"],
                  "order": ["O1", "O1", "O2"]})
per = d.groupby("sku").order.nunique()
print(per.sum(), d.order.nunique())
