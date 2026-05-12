import pandas as pd

df=pd.DataFrame({
    "menu":["아메리카노","카페라떼","에스프레소","카페모카","바닐라라떼"],
    "price":[4500,5000,4000,5900,5300],
    "calorie":[10,100,None,210,None],
    "원두" : ["과테말라","브라질","과테말라",None,None]
})
print(df)   

#none값이 있는 행 대체
min_cal