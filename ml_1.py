import pandas as pd
train=pd.read_csv("train.csv",encoding="utf-8")
test=pd.read_csv("test.csv",encoding="utf-8")

#print(test.head(3),train.head(3))

#test의 workclass는 최빈값/native.contry too/ occupation =X
dftest=test
dftest["workclass"]=dftest["workclass"].mode()[0]
dftest["native.country"]=test["native.country"].mode()[0]
dftest["occupation"]=dftest["occupation"].fillna("X")

#value= age mean/ age 결측치 채우기/ hours.per.week는 중앙값으로 채우기
cond=dftest["age"].mean()
dftest["age"]=dftest["age"].fillna(cond)
cond2=test["hours.per.week"].median()
dftest["hours.per.week"]=dftest["hours.per.week"].fillna(cond2)

df=train
df["workclass"]=df["workclass"].mode()[0]
df["native.country"]=df["native.country"].mode()[0]
df["occupation"]=df["occupation"].fillna("X")

cond3=train["age"].mean()
df["age"]=df["age"].fillna(cond3)
cond4=train["hours.per.week"].median()
df["hours.per.week"]=df["hours.per.week"].fillna(cond2)

#이상치 제거
#print(train[train["age"]<0]) #train에는 3개의 행이 있음
#print(test[test["age"]<0]) #test에는 이상치 없음

#print(train.shape)
train=train[train["age"]>0]
y_train=train.pop("income")

#print(train.shape)

#원-핫인코딩
cols=train.select_dtypes(include="str").columns
#print(cols)
import sklearn

from sklearn.preprocessing import LabelEncoder

for col in cols:
    le=LabelEncoder()
    train[col]=le.fit_transform(train[col])
    test[col]=le.transform(test[col]) #fit:매핑 사전 만들기 / transform: 매핑 사전에 따라 데이터 변환
#print(train["sex"])                  #fit_transform: 위 작업 한번에

cols2=["age","fnlwgt","education.num","capital.gain","capital.loss","hours.per.week"]
#print(cols2)
def get_data():
    train_copy=train.copy()
    test_copy=test.copy()
    return train_copy,test_copy

train_copy,test_copy=get_data()#효율적 언패킹
#print(train_copy[cols2])

from sklearn.preprocessing import MinMaxScaler as MMS #최댓값이 1이고 최솟값이 0인 스케일링 기법
scaler=MMS()
#print(train_copy[cols2].head(2))
train_copy[cols2]=scaler.fit_transform(train_copy[cols2])
#print(train_copy[cols2].head(2))
test_copy[cols2]=scaler.fit_transform(test_copy[cols2])
#print(test_copy[cols2].head(3))

from sklearn.preprocessing import StandardScaler as SDS #평균이 0이고 표준편차가 1인 정규분포로 스케일링
scaler=SDS()
#print(train_copy[cols2].head(2))
train_copy[cols2]=scaler.fit_transform(train_copy[cols2])
#print(train_copy[cols2].head(3))

#print(test_copy.shape)

#로버스트 스케일러. 각 값의 중앙값읠 뻬거 1사분위수-3사분위수의 차이로 나누는 방법
#이상치에 덜 민감하다.
from sklearn.preprocessing import RobustScaler
scaler=RobustScaler()
print(test_copy[cols2])
test_copy[cols2]=scaler.fit_transform(test_copy[cols2])
print(test_copy[cols2]["capital.loss"])

