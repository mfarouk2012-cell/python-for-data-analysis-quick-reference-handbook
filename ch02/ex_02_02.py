import numpy as np
q = np.array([[2], [4], [6]])
p = np.array([3, 5, 7])
print((q * p).shape)
print((q.squeeze(axis=1) * p).tolist())
