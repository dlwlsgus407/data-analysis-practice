import pandas as pd
import numpy as np

df=pd.read_csv("type1_data2.csv",index_col="year")
#print(df.head(5))

#데이터(행) 기준 평균값, 인덱싱

#1. 인덱스 2001 데이터에서 평균보다 큰 값의 개수를 구하싱ㅎ
#2. 인덱스 2003 데이터에서 평균보다 작은 값의 개수를 구하시오
#3. 두 개수를 더하시오
#df=pd.read_csv("type1_data2.csv",index_col="year") - year로 인덱스를 설정함

#1
m1=df.loc[2001].mean()
print(m1)
cond1=df.loc[2001]>m1 #boolean 형이므로 T/F values
r1=sum(cond1)
#print(r1)

#2
m2=df.loc[2003].mean()
cond2=df.loc[2003]<m2
r2=sum(cond2)
print(r2)

#3
print(r1+r2)