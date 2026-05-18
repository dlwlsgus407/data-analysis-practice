import pandas as pd
train=pd.read_csv("ml_chapter4/train-2.csv",encoding="utf-8")
#print(train.head(3))
test=pd.read_csv("ml_chapter4/test-2.csv",encoding="utf-8")
#print(test.head(3))

#EDA
"""
print(train.info()) #자료형 확인 , 널값 갯수
print(train.shape) #컬럼의 갯수
print(train.describe(include="str")) #데이터의 기술통계값 / 평균,최소,최대,표준편차,4분위수
#include="str" 을 지정하면 문자열도 기술통계값을 볼 수 있다. nunique 값, 최빈값, 빈도 등.
"""
#결측치 확인
#print(train.isnull().sum(),test.isnull().sum())

#데이터 전처리
#인코딩 처리
cols=train.select_dtypes(include="str").columns
#print(cols)
#print(train[cols])
target=train.pop("Item_Outlet_Sales")
#print(target)
df=pd.concat([train,test])
#print(df.shape)

from sklearn.preprocessing import LabelEncoder
le=LabelEncoder()
for col in cols:
    df[col]=le.fit_transform(df[col])
#print(df[cols])

train=df.iloc[:len(train)].copy()
test=df.iloc[len(test):].copy()
#print(train,test)

#print("전처리 전:",train.shape,test.shape)
train["Item_Weight"]=train["Item_Weight"].fillna(train["Item_Weight"].min())
test["Item_Weight"]=test["Item_Weight"].fillna(test["Item_Weight"].min())

train["Outlet_Size"]=train["Outlet_Size"].fillna(train["Outlet_Size"].mode()[0])
test["Outlet_Size"]=test["Outlet_Size"].fillna(test["Outlet_Size"].mode()[0])

train.drop("Item_Identifier",axis=1,inplace=True)
test.drop("Item_Identifier",axis=1,inplace=True)
#print("전처리 후:",train.shape,test.shape)

# 검증데이터 나누기
from sklearn.model_selection import train_test_split
X_train,X_val,y_train,y_val=train_test_split(
    train,
    target,
    test_size=0.2,
    random_state=0
)
#print(X_train.shape,X_val.shape,y_train.shape,y_val.shape)

#머신러닝 학습 및 평가
from sklearn.metrics import mean_squared_error
from sklearn.metrics import mean_absolute_error
from sklearn.metrics import r2_score
from sklearn.metrics import root_mean_squared_error

#선형회귀
from sklearn.linear_model import LinearRegression
lr=LinearRegression()
lr.fit(X_train,y_train)
y_pred=lr.predict(X_val)

result=mean_squared_error(y_val,y_pred)
#print("MSE:",result)

result=mean_absolute_error(y_val,y_pred)
#print("MAE:",result)

result=r2_score(y_val,y_pred)
#print("r2:",result)

result=root_mean_squared_error(y_val,y_pred)
#print("RMSE:",result)

##랜덤포레스트
from sklearn.ensemble import RandomForestRegressor
rf=RandomForestRegressor()
rf.fit(X_train,y_train)
y_pred=rf.predict(X_val)

result=mean_squared_error(y_val,y_pred)
#print("MSE:",result)

###LightGBM
import lightgbm as lgb
model=lgb.LGBMRegressor(random_state=0,verbose=-1)
model.fit(X_train,y_train)
y_pred=model.predict(X_val)

result=mean_squared_error(y_val,y_pred)
#print("MSE:",result)

#예측 및 결과 파일 생성
pred=model.predict(test)
print(pred)

submit=pd.DataFrame({"pred":pred})
submit.to_csv("result.csv",index=False)