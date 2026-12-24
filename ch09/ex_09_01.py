import pandas as pd
a = pd.DataFrame({"net": [92]})
b = pd.DataFrame({"net": [-10]})
d = pd.concat([a, b], keys=["Jan", "Feb"],
              names=["month", "row"])
t = d.reset_index()
print(t.month.tolist(), t.net.sum())
