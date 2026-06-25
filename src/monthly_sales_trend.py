import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/train.csv")

df["Order Date"] = pd.to_datetime(df["Order Date"],dayfirst=True)

monthly_sales = df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum()

monthly_sales.plot(figsize=(10,5))

plt.title("Monthly Sales Trend")
plt.xlabel("Month")
plt.ylabel("Sales")

plt.tight_layout()

plt.savefig("outputs/monthly_sales_trend.png")

plt.show()