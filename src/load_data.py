import pandas as pd

df = pd.read_csv("data/train.csv")

print(df.head())

print("\nShape:", df.shape)

print("\nColumns:")
print(df.columns)