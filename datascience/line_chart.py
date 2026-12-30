import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5, 6]
y = [5, 6, 10, 8, 16, 20]

plt.plot(x, y, marker='+', color='orange')
plt.title('Line Plot')
plt.xlabel('Number of Students')
plt.ylabel('Marks')
plt.show()