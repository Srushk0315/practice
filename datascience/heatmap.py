import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

data = np.array([[3, 4, 5, 3],
                 [1, 5, 6, 7],
                 [5, 6, 2, 1],
                 [3, 4, 5, 6]])

sns.heatmap(data, annot=True, cmap="magma", linewidths=0.5, linecolor="blue")
plt.title("Heatmap")
plt.show()