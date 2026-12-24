import pandas as pd
d = pd.DataFrame({"sku": ["A", "A"],
                  "price": [8, 9]})
prices = d.set_index("sku")
if not prices.index.is_unique:
    print("ambiguous price")
