import numpy as np
sold = np.array([5, 4])
back = np.array([2, 0])
print(f"{(back / sold).mean():.2%}")
print(f"{back.sum() / sold.sum():.2%}")
