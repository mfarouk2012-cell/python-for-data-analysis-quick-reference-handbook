import pandas as pd
s = pd.DataFrame({"order": [1, 1, 2],
                  "line": [1, 2, 1]})
print(s.line.is_unique)
keys = ["order", "line"]
assert not s[keys].isna().any().any()
print(not s.duplicated(keys).any())
