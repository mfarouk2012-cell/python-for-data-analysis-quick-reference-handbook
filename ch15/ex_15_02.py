import pandas as pd
g = pd.Series([3000, 3200, 4000],
              index=["001", "002", "003"])
for refunds in ([2000, 0, 0], [1000, 0, 1000]):
    n = g - pd.Series(refunds, index=g.index)
    assert n.eq(n.max()).sum() == 1
    print(n.sum(), n.idxmax())
