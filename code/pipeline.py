import pandas as pd
from clean_and_level import clean_count, label_level

try: 
    raw = pd.read_csv('data/raw/MTA_Subway_Trains_Delayed__Beginning_2020_20261213.csv')
except FileNotFoundError:
    print('CSV was not found.')
    raise SystemExit

df = raw.copy()
df = df[~df['line'].isin(['S 42nd', 'S Fkln', 'S Rock'])]
df['month_date'] = pd.to_datetime(df['month'])
df['year'] = df['month_date'].dt.year
df['delays_clean'] = df['delays'].apply(clean_count)
df['day_type_label'] = df['day_type'].map({1: 'Weekday', 2: 'Weekend'})

summary = df.groupby('line').agg({'delays_clean': 'sum', 'month_date': 'nunique'})
summary = summary.rename(columns={'delays_clean': 'total_delays', 'month_date': 'months_reported'})
summary['avg_monthly_delays'] = summary['total_delays'] / summary['months_reported']
summary['line'] = summary.index

q25 = summary['avg_monthly_delays'].quantile(0.25)
q75 = summary['avg_monthly_delays'].quantile(0.75)
summary['delay_level'] = summary.apply(
    lambda row: label_level(row['avg_monthly_delays'], q25, q75), axis=1)
summary = summary.sort_values('total_delays', ascending=False).reset_index(drop=True)


df.to_csv('data/processed/delays_clean.csv', index=False)
summary.to_csv('data/processed/line_delay_summary.csv', index=False)

print(summary.head(10))
print('The most delayed line:', summary.loc[0, 'line'], summary.loc[0, 'total_delays'])