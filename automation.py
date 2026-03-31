import pandas as pd
df=pd.read_csv(r"C:\Users\Lavanya\OneDrive\Desktop\Data-Cleaning-Automation\data.csv")
print("original")
print(df)

df.drop_duplicates()

df["Age"].fillna(df["Age"].mean(), inplace =True)
df["Salary"].fillna(df["Salary"].mean(), inplace=True)

df.to_csv("cleaned data.csv", index =False)
print("\ncleaned data")
print(df)