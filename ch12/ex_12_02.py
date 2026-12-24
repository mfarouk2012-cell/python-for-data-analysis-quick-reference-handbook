import numpy as np
x = np.array([10, 10, 12, 12, 106])
a, b = np.quantile(x, [.25, .75], method="linear")
upper = b + 1.5 * (b - a)
print(x[x > upper].tolist(), x.sum())
