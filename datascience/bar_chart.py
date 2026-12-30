import matplotlib.pyplot as plt

categories = ['vanila', 'Butterscotch', 'Chocolate', 'strawbwrry']
values = [10, 20, 50, 80,]

plt.bar(categories, values, color='blue')
plt.title("BAR Graph")
plt.xlabel('Categories')
plt.ylabel('Values')
plt.show()