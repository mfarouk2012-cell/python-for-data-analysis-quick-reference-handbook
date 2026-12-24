import numpy as np
sold = np.array([5, 4, 0])
back = np.array([2, 0, 0])
rate = np.full(sold.shape, np.nan)
np.divide(back, sold, out=rate, where=sold > 0)
print(rate.tolist())
