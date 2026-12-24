from io import StringIO
import pandas as pd
d = pd.DataFrame({"sku": ["001"], "c": [3000]})
d["sku"] = d.sku.astype("string")
b = StringIO()
d.to_csv(b, index=False)
b.seek(0)
r = pd.read_csv(b, dtype={"sku": "string"})
print(d.equals(r))
