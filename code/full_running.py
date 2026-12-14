import pandas as pd
import streamlit as st
import seaborn as sns
import matplotlib.pyplot as plt

st.title('Which NYC subway line is the most delayed(from 2020-present)?')

df = pd.read_csv('data/processed/delays_clean.csv')

categories = sorted(df['reporting_category'].unique())
chosen = st.multiselect('Delay categories', categories, default=categories)
measure = st.radio('Rank lines by', ['total_delays', 'avg_monthly_delays'])


filtered = df[df['reporting_category'].isin(chosen)]
if filtered.empty:
    st.write('Pick at least one category.')
    st.stop()

summary = filtered.groupby('line').agg({'delays_clean': 'sum', 'month_date': 'nunique'})
summary = summary.rename(columns={'delays_clean': 'total_delays', 'month_date': 'months_reported'})
summary['avg_monthly_delays'] = summary['total_delays'] / summary['months_reported']
summary['line'] = summary.index
summary = summary.sort_values(measure, ascending=False).reset_index(drop=True)

st.metric('Most delayed line', summary.loc[0, 'line'])

fig, ax = plt.subplots()
sns.barplot(data=summary, y='line', x=measure, ax=ax)
st.pyplot(fig)

pivot = filtered.pivot_table(index='line', columns='reporting_category',
                             values='delays_clean', aggfunc='sum')
fig2, ax2 = plt.subplots()
sns.heatmap(pivot, ax=ax2)
st.pyplot(fig2)

st.dataframe(summary)
