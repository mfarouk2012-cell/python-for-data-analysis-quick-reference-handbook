import pandas as pd
s = pd.DataFrame({
    "order": ["O1", "O1", "O2"],
    "qty": [3, 2, 4]})
print(s.order.nunique(), len(s), s.qty.sum())
