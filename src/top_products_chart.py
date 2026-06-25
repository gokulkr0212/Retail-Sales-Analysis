import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/train.csv")

top_products = df.groupby("Product Name")["Sales"].sum()

top_products = top_products.sort_values(ascending=False).head(10)

plt.figure(figsize=(10,6))

top_products.plot(kind="barh")

plt.title("Top 10 Products by Sales")

plt.xlabel("Sales")

plt.tight_layout()

plt.savefig("outputs/top10_products.png")

plt.show()