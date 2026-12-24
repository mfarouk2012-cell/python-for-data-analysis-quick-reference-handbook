from io import BytesIO
import pandas as pd
b = BytesIO()
d = pd.DataFrame({"net": [1000, 3200, 4000]})
total = pd.DataFrame({"net": [d.net.sum()]})
err = pd.DataFrame(columns=["reason"])
with pd.ExcelWriter(b, engine="openpyxl") as w:
    total.to_excel(w, sheet_name="Summary",
                   index=False)
    d.to_excel(w, sheet_name="Lines", index=False)
    err.to_excel(w, sheet_name="Exceptions",
                 index=False)
print(list(pd.read_excel(b, sheet_name=None)))
