import matplotlib.pyplot as plt

classes = ['Class A', 'Class B', 'Class C', 'Class D', 'Class E']
values = [10, 50, 30, 10, 20]

plt.pie(values, labels=classes, autopct='%1.1f%%', startangle=140,
        colors=['pink', 'cyan', 'blue', 'red', 'black'])
plt.axis('equal')
plt.title("Pie Chart")
plt.show()