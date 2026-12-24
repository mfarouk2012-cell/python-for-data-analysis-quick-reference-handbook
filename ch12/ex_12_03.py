import numpy as np
import matplotlib.pyplot as plt
x = [1, 2, 3, 4, 5]
y = [4, 1, 0, 1, 4]
fig, ax = plt.subplots()
ax.scatter(x, y)
print(abs(np.corrcoef(x, y)[0, 1]) < 1e-12)
plt.close(fig)
