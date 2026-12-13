import pandas as pd

df = pd.read_csv("data/raw/MTA_Subway_Trains_Delayed__Beginning_2020_20261213.csv")
print(df.head())
df.info()
print(df["line"].value_counts())
print(df["reporting_category"].value_counts())
