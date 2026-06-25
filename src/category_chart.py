import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/train.csv")

category_sales = df.groupby("Category")["Sales"].sum()

category_sales.plot(kind="bar")

plt.title("Sales by Category")
plt.xlabel("Category")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("outputs/category_sales.png")

plt.show()