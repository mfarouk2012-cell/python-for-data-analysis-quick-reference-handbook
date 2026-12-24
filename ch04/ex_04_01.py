from io import StringIO
import pandas as pd
src = "sku;region\n001;NA\n002;\n"
d = pd.read_csv(StringIO(src), sep=";",
    dtype={"sku": "string"},
    keep_default_na=False, na_values=[""])
print(d.sku[0], d.region[0])
print(pd.isna(d.region[1]))
