import pandas as pd
import numpy as np

df=pd.read_csv('type1_data1.csv',encoding='utf-8')
#print(df.head())

"""
#문제1. f5컬럼이 0이 아닌 데이터(행)을 구하시오
cond=df["f5"]!=0
#print(cond)
#문제2. 앞에서 구한 데이터에 views 컬럼 결측치를 views컬럼의 최솟값으로 채우시오.
cond_min=df["views"].min()
df["views"].fillna(cond_min,inplace=True)
print(cond_min)
print(df)

#문제3. view 컬럼의 중앙ㅇ값을 계산해 정수로 바꾸시오
median_cond=df["views"].median()
print(int(median_cond))
"""
"""
#문제4. 섭스크라이브 컬럼에서 가장 빈도구사 많은 날짜를 구하시오.
most=df["subscribed"].mode()
print(most)
#문제5. 앞에서 구한 날짜의 일값을 정수로 구하시오
print(most[0][-2:])


#문제6. 결측치가 있는 데이터(행)을 제거하시오
df.dropna()
print(df)
#문제7.뷰 칼럼을 f1 칼럼으로 나눈 값을 새로운 컬럼으로 추가하시오
df["new"]=df["views"]/df["f1"]
print(df)
#문제8. 새로운 컬럼 값중 가장 큰 값을 가진 행의 age를 정수값으로 구하시오.
df=df.sort_values("new",ascending=False)
print(int(df.iloc[0,1]))


#1. 뷰의 컬럼의 결측 데이터를 0으로 대체하시오
df["views"].fillna(0,inplace=True) #결측치 0으로 채우기
df=df.sort_values("views",ascending=False) #views 컬럼을 내림차순으로 정렬
#print(df.head(10))
#2.뷰 칼럼에서 상위 10번째 값을 구하시오
top_10=df.iloc[9]["views"]
print(top_10)
#3. 뷰 칼럼에서 상위 10개의 값을 상위 10번째 값으로 대체하시오
df.iloc[0:10,-1]=top_10

#4. 뷰 칼럼의 전체 합을 정수로 구하시오.
print(int(df["views"].sum()))


#문제1. f4컬럼 데이터에 fj가 포함된 데이터를 찾으시오
df["new"]=df["f4"].str[2:]
print(df)
#문제2. 찾은 데이터 중에서 f2 컬럼의 평균 값을 구하시오(반올림 후 소수 2자리까지)
cond=df["new"]=="FJ"
df=df[cond]
print(round(df["f2"].mean(),2))


#문제1. f3컬럼이 골드 이면서 f2가 2인 데이터를 찾으시오
#문제2. 찾은 데이터에서 f1 컬럼의 분산을 구하시오. 반올림 후 소수 둘째
cond1 = df["f3"]=="gold" 
cond2 = df["f2"]==2
df=df[cond1 & cond2]
print(df)
result=df["f1"].var()
print(round(result,2))
#문제3. 모든 나이에 1을 더하시오
#문제4. 20대의 뷰 평균과 30대의 퓨 평균 차이의 절댓값을 구하시오. 
df["age"]=df["age"]+1 #answer1

cond3= (df["age"]>=20) & (df["age"]<30)
cond4= (df["age"]>=30) & (df["age"]<40)

result=abs(df[cond3]["views"].mean()-df[cond4]["views"].mean())
print(result)


#시계열데이터
#1. 섭스크라이브 컬럼이 2024년 2월인 데이터를 찾으시오
#2. 위에서 찾은 데이터중 f3컬럼이 gold인 데이터의 개수를 구하시오.

#자료형을 날짜형으로 변환
print(df["subscribed"].head(3))
df['subscribed']=pd.to_datetime(df["subscribed"])

#파생변수만들기
df["year"]=df["subscribed"].dt.year
df["month"]=df["subscribed"].dt.month

cond1=df["year"]==2024
cond2=df["month"]==2
cond3=df["f3"]=="gold"
df=df[cond1&cond2&cond3]

print(len(df))


#필터링, 카테고리, 최빈값
#1. 뷰 칼럼 값이 1000이하인 데이터를 찾으시오
#2.앞에서 구한 데이터 중 f4 컬럼의 최빈값을 구하시오

cond=df["views"]<=1000
df=df[cond]
print(df)
df=df["f4"].value_counts()
print(df)
print(df.index[0])


#그룹핑, 최댓값, 정렬
#1.결측치가 있는 행을 삭제하시오
#2.결측치가 삭제된 데이터를 사용하여 지역별 평균을 구하시오
#3. 앞서 계산한 평균데이터에서 f2칼럼이 가장 큰 지역을 구하시오.

#1
df.dropna(inplace=True)
print(df)
#2
df=df.groupby(["city"]).mean(numeric_only=True)
print(df)
#3 
print(df["f2"].idxmax())


#슬라이싱, 사분위수,결측치제거
#1.결측치 제거
#2.앞에서부터 70%데티어 구하기
#3. 뷰컬럼의 3분위수-1분위수

#1.
df.dropna(inplace=True)
#2
end=int(len(df)*0.7)
print(end)
#3
df=df.iloc[:end]
q1=df["views"].quantile(.25)
q3=df["views"].quantile(.75)

print(int(q3-q1))

#결측치 처리, 최빈값, 데이터 개수
print(df.isnull().sum())
df=df.dropna(subset=["f1"])
print(df)

freq=df["f3"].mode()[0]
df["f3"].fillna(freq,inplace=True)
print(df)

print(sum(df["f3"]=="gold"))


#결측 데이터 찾기, 필터링, 평균값
#1.f1 컬럼의 결측치가 있는 데이터만 선택
#2. 선택된 데이터에서 나이 컬럼의 평균값을 반올림 소수 첫째 자리

#1.
cond=df["f1"].isnull()
df=df[cond]

#2.
result=df["age"].mean()
print(round(result,1))
"""
'''
#중복데이터 제거, 값변경, 데이터 개수
#1. 중복된 데이터 제거
#2. f3 컬럼 결츨치는 0 실버는 1 골드는 2 브이아이피는 3으로 반환
#3. 반환된 총합을 정수형으로

#1
df.drop_duplicates(inplace=True)
#2.
df["f3"]=df["f3"].replace(np.nan,0).replace("silver",1).replace("gold",2).replace("vip",3)
print(int(df["f3"].sum()))
'''

#컬럼삭제, 행 단위 합계, 필터링
#1.주어진 데이터에서 문자 자료형 컬럼을 삭제하시오
#2. 숫자 자료형 컬럼의 결츠기를 0으로 대체
#3. 각행의 합이 3000보다 큰 값의 개수를 정수로 구하시오
'''
#1
cols=df.select_dtypes(exclude="object").columns
df=df[cols]
print(df)

#2
df=df.fillna(0)
print(df.head(3))

#3
df=df.T
print(sum(df.sum()>3000))
'''

'''
# 이상치 소수점 있는 데이터 찾기, 표준편차
#1. 뷰 컬럼의 표준편차
#2. 나이 컬럼의 이상치 제거 뷰 컬럼의 표준편차
#3. 이상치 제거 전후의 뷰 컬럼이 표준편차를 더하여 반올림 후 소수 둘째 자리 까지 구하시오.

#1
r1=df["views"].std()
print(r1)

#2
#이상치 제거
cond1=df["age"]<=0
df=df[~cond1]

cond2=df["age"]==round(df["age"],0)
df=df[cond2]

r2=df["views"].std()

result=r1+r2

print(round(result,2))
'''

#데이터행 기준 평균값, 인덱싱
df2=pd.read_csv("type1_data2.csv",index_col="year",encoding="utf-8")
#print(df2.head(3))

#인덱스 2001데이터에서 평균보다 큰 값의 개수를 구하시오
#인덱스 2003 데이터에서 평균보다 작은 값의 개수를 구하시오
#두개를 더하시오
"""
m1=df2.loc[2001].mean()
print(m1)
cond1=df2.loc[2001]>m1
result=sum(cond1)
print(result)

m2=df2.loc[2003].mean()
cond2=df2.loc[2003]<m2
result1=sum(cond2)

print(result+result1)
"""

#결측치 대체, 그룹합
# 결측치를 바로 뒤 값으로 대체
#시티와 에프투 칼럼 기준 그룹합 계산
#뷰값이 세번째로 큰 시티 이름 구하기
"""
df=df.bfill() #최신버전에서는 그냥 .bfill(), 예전버전: df.fillna(method="bfill")
null_count=df.isnull().sum()
#print(null_count)

df=df.groupby(["city","f2"]).sum(numeric_only=True).reset_index()
#print(df)
df=df.sort_values("views",ascending=False)
print(df.iloc[2,0])
"""

#시계열데티어 월별집계 인덱스
#1. 연도 구분 없이 월별로 숫자형 칼럼의 합을 구하시오
#2. 합계중 뷰가 가장 작은 값을 가진 월을 정수로 구하시오
"""
df["subscribed"]=pd.to_datetime(df["subscribed"])
df["month"]=df["subscribed"].dt.month # 날자형 변수에서 월 만 추출하고 데이터 프레임에 추가
hap=df.groupby("month").sum(numeric_only=True)
print(hap.sort_values("views"))
print(hap.sort_values("views").index[0:3])
"""
df3=pd.read_csv("delivery_time.csv",encoding="utf-8")
#1. 예상도착시가노받 늦게 도착한 건수 구하기
#2. 이 중 거리가 7키로 이상인 데이터의 수를 정수로 구하기
"""
df3["예상도착시간"]=pd.to_datetime(df3["예상도착시간"])
df3["실제도착시간"]=pd.to_datetime(df3["실제도착시간"])

df3["latetime"]=(df3["실제도착시간"]-df3["예상도착시간"]).dt.total_seconds()/60
cond1=df3["latetime"]>0
cond2=df3["거리"]>=7
df3["result"]=cond1&cond2
print(df3["result"])
print(df3["result"].sum())
"""
#1 주문시간과 실제 도착시간의 차이를 분 단위로 ㄱ/ㅔ산
#2 앱 죵류별로 평균도착시간 구하시오
#3 평균적으로 가장 빠른 앱 찾고 해당 앱의 평균 도착시간을 분으로 반올림항 정수로 구하시오.
"""
#1
df3["주문시간"]=pd.to_datetime(df3["주문시간"])
df3["diff_time"]=(df3["실제도착시간"]-df3["주문시간"]).dt.total_seconds()/60
#2
df3=df3.groupby("앱종류")["diff_time"].mean()

df=df3.sort_values(ascending=True)
print(df)
print(round(df.iloc[0]))
"""
#시간 간의 차이 계산(분), 비율
#1. 각 결제 종류별로 실제 도착 시간이 예상 도착 시간보다 늦은 주문의 비율은?
#2. 비율 중 가장 큰 값을 반올림하여 소술 둘째자리 까지
"""
#1
df3["예상도착시간"]=pd.to_datetime(df3["예상도착시간"])
df3["실제도착시간"]=pd.to_datetime(df3["실제도착시간"])
df3["지연시간"]=(df3["실제도착시간"]-df3["예상도착시간"]).dt.total_seconds()/60
print(df3["지연시간"].head(3))
df3["지연여부"]=df3["지연시간"]>0
print(df3["지연여부"].head(3))

#2
result=df3.groupby("결제종류")["지연여부"].mean()
print(round(result.max(),2))
"""
#3.사용자별 주문 거리 합계가 50키로 이상인 사람들의 결제 방식을 구하시오
#4. 이 결제 방식 중 가장 빈도가 높은 수를 구하시오
"""
#주문거리 합계 50키로 이상 데이터 만드는법
df3_distance=df3.groupby("user")["거리"].sum()
cond=df3_distance>=50
df3_distance=df3_distance[cond]

#주문거리 합계 50이상인 사용자들 데이터 필터링
filtered_data=df3[df3["user"].isin(df3_distance.index)]

#해당 사용자들의 선호 결제 방식 중 큰 값
pay_method=filtered_data["결제종류"].value_counts()
print(pay_method.max())
"""
"""
#1. 배달료 계산 기준표에 따라 각 주문에 대한 배달료 계산
def delivery_fee(distance):
    if distance<5:
        return 2000
    elif distance<10:
        return 4000
    elif distance<15:
        return 6000
    elif distance <20:
        return 8000
#2. 월별 배달료 총합
df3["배달료"]=df3["거리"].apply(delivery_fee)
df3["주문시간"]=pd.to_datetime(df3["주문시간"])
df3["month"]=df3["주문시간"].dt.to_period("M")
month_fee=df3.groupby("month")["배달료"].sum()
print(month_fee)
#3. 배달료가 가장 많이 발생한 월 찾기, 배달료를 정수로 구하기
max_fee=month_fee.idxmax()
max_fee_value=month_fee[max_fee]
print(max_fee_value)
"""

#주말 평일 구분
"""
df3["주문시간"]=pd.to_datetime(df3["주문시간"])
df3["dayofweek"]=df3["주문시간"].dt.dayofweek #dayofweek를 사용하면 월:0 화:1 ~ 토:5 일:6 반환
print(df3["dayofweek"])
df3["주말"]=df3["dayofweek"]>=5
weekend=sum(df3["주말"])
weekday=sum(~df3["주말"])

print(abs(weekend-weekday))
"""

#시간 간의 차이 계산
#1. 사용자별로 첫 주문과 마지막 주문 사이의 시간 간격을 일 단위로 꼐산
#2. 시간차가 0일인 사용자를 제외, 나머지 사용자들의 평균 시간 간격(일)을 계산
#3. 평균 시간간격보다 긴 시간 간격을 가지 ㄴ사용자수 정수로 구하시오.
"""
df3["주문시간"]=pd.to_datetime(df3["주문시간"])
first=df3.groupby("user")["주문시간"].min()
last=df3.groupby("user")["주문시간"].max()
gap=(last-first).dt.days
#print(len(gap))
#2
cond=gap>0
gap_m=gap[cond].mean()
#print(len(cond))
#3
cond2=gap>gap_m
print(len(gap[cond2]))
"""

#문자열, 형변환
#1. 유저 컬럼에서 유저 뒤에 있는 숫자값만 추출
#2. 추출된 숫자 값을 모두 합한 정수값 구학

#1
#print(df3["user"].head())
user_num=df3["user"].str[5:]
#print(user_num)
#2
user_int=user_num.astype(int)
hap=sum(user_int)
#print(hap)

#합계(열방향), 상위 값 선택
df4=pd.read_csv("school_data.csv",encoding="utf-8")

#1. 수학 영어 국어 점수의 합을 구하시오
#2. 합이 가장 큰 상위 10명을 찾으시오
#3. 찾은 10명의 수학 평균 점수를 구하시오(반올림하여 정수로)

#1
df4["total_score"]=df4[["수학","영어","국어"]].sum(axis=1) #수평으로 더함
print(df4["total_score"])
#2
top10=df4.nlargest(10,"total_score")
print(top10)
#3
res=top10["수학"].mean()
print(round(res))