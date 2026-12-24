import matplotlib.pyplot as plt
fig, ax = plt.subplots()
bars = ax.bar(["A", "B"], [40, 0])
ax.set(ylim=(0, 55), ylabel="Units returned (%)")
ax.bar_label(bars, labels=["40% (2/5)", "0% (0/4)"])
print([int(b.get_height()) for b in bars])
plt.close(fig)
