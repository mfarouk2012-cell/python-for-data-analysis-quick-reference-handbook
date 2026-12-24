import pandas as pd
q = pd.Series({"C": 0}, dtype="Int64")
for b, n in q.reindex(["C", "D"]).items():
    if pd.isna(n):
        print(b, "missing file")
    elif n == 0:
        print(b, "no sales")
