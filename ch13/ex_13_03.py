from io import BytesIO
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(4, 2))
ax.bar(["A", "B"], [62, 40])
ax.set_ylabel("Gross USD")
fig.tight_layout()
b = BytesIO()
fig.savefig(b, format="png", dpi=300)
b.seek(0)
print(plt.imread(b, format="png").shape[1::-1])
plt.close(fig)
