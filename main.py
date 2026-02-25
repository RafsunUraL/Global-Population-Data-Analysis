import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("population.csv")

print(df.head())
print(df.describe())

top_countries = df.sort_values("population", ascending=False).head(10)

plt.bar(top_countries["country"], top_countries["population"])
plt.xticks(rotation=45)
plt.title("Top 10 Most Populated Countries")
plt.show()
