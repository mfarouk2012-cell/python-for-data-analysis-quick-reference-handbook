from io import BytesIO
from openpyxl import Workbook
import pandas as pd
b = BytesIO()
w = Workbook()
s = w.active
s.append(["sku"])
s.append(["001"])
s.append([1])
s["A3"].number_format = "000"
w.save(b)
d = pd.read_excel(b, dtype={"sku": str})
print(d.sku.tolist())
