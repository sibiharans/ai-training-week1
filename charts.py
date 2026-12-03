import matplotlib.pyplot as plt
import numpy as np

x = np.arange(1, 8)
y = np.array([3, 5, 4, 7, 6, 9, 8])
categories = ["A", "B", "C", "D"]
values = [23, 17, 35, 29]
data = np.random.default_rng(42).normal(50, 10, 200)

fig, axs = plt.subplots(2, 2, figsize=(10, 8))

axs[0, 0].plot(x, y, marker="o")
axs[0, 0].set_title("Line Chart")

axs[0, 1].bar(categories, values, color="teal")
axs[0, 1].set_title("Bar Chart")

axs[1, 0].scatter(x, y, color="crimson")
axs[1, 0].set_title("Scatter Plot")

axs[1, 1].hist(data, bins=15, color="orange", edgecolor="black")
axs[1, 1].set_title("Histogram")

fig.suptitle("Week 1 Charts")
plt.tight_layout()
plt.savefig("all_charts.png")
plt.show()