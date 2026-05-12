import pandas as pd
import numpy as np

df=pd.read_csv('type1_data1.csv',encoding='utf-8')

#1
cond=df["f5"]!=0
df=df[cond]
print(df)

#2
min_value=df["views"].min()
df["views"].fillna(min_value)

#3
median_value=df["views"].median()
print(int(median_value))

#4
most_count=df["subscribed"].mode()[0]
print(most_count)

#5
print(most_count[-2:])