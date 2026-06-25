import pandas as pd

df = pd.read_csv("data/train.csv")

region_sales = df.groupby("Region")["Sales"].sum()

print(region_sales)