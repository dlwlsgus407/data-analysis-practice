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
print(train[train["age"]<0]) #train에는 3개의 행이 있음
print(test[test["age"]<0]) #test에는 이상치 없음

#print(train.shape)
train=train[train["age"]>0]
y_train=train.pop("income")

print(train.shape)

#원-핫인코딩