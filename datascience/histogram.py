import matplotlib.pyplot as plt
import numpy as np

data = np.random.randn(1000)

plt.hist(data, bins=10, color="cyan", edgecolor="red")
plt.title("Histogram")
plt.xlabel("X- Axis")
plt.ylabel("Y- Axis")
plt.show()