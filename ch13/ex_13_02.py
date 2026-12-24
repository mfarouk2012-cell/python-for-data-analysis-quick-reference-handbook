import numpy as np
import matplotlib.pyplot as plt
fig, ax = plt.subplots()
line, = ax.plot(["Jan", "Feb", "Mar"],
                [92, np.nan, 76], marker="o")
ax.set_ylabel("Net activity (USD)")
print(np.isfinite(line.get_ydata()).sum())
plt.close(fig)
