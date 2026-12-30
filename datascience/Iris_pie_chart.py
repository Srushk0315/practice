import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("Iris.csv")

species_count = df['Species'].value_counts()

plt.figure(figsize=(6,6))
plt.pie(species_count, labels=species_count.index, autopct='%1.1f%%', startangle=90)
plt.title("Distribution of Iris Species")
plt.show()