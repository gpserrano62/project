import pandas as pd 

df = pd.read_csv("data/raw/MTA_Subway_Trains_Delayed__Beginning_2020_20261213.csv")


print(df.groupby("line")["delays"].sum().head(3))

nums = pd.to_numeric(df["delays"], errors="coerce")
print("rows silently lost:", nums.isna().sum())

