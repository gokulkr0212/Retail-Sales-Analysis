import pandas as pd

df = pd.read_csv("data/train.csv")

top_products = df.groupby("Product Name")["Sales"].sum()

top_products = top_products.sort_values(ascending=False)

print(top_products.head(10))