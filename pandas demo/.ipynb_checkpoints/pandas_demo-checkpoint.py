import pandas as pd
x={"id":[1,2,3,4,5,6,7,8,9,10],"name":["Abc","Xyz","Pqr","a","B","C","d","E","G","K"],"salary":[2000,2000,2000,2000,2000,2000,2000,2000,2000,2000]}
d=pd.DataFrame(x)
print(d)

print(d.describe(),"\n")
print(d.head(),"\n") # by default 5 or 6 records
print(d.tail(),"\n")

df=pd.read_csv("../numpy  demo/demo_csv.csv")
print(df)
print(df.describe(),"\n")
print(df.head(),"\n") # by default 5 or 6 records
print(df.tail(),"\n")
print(df.isna(),"\n")
cnt=df.isna().sum()
print(cnt)

df.drop(['Suppressed','Series_title_4','Series_title_5'],axis=1,inplace=True)
print(df)
print(df.head(),"\n") # by default 5 or 6 records
print(df.tail(),"\n")