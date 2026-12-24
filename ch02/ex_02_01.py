import numpy as np
q = np.array([3, 2, 4], dtype="int64")
p = np.array([1000, 1600, 1000])
assert q.shape == p.shape
amount = q * p
print(amount.tolist())
print(amount.sum())
