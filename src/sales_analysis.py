import pandas as pd

df = pd.read_csv("data/train.csv")

print("Total Sales:")
print(df["Sales"].sum())

print("\nSales by Category:")
print(df.groupby("Category")["Sales"].sum())