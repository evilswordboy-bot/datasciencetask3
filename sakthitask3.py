import pandas as pd
df=pd.read_csv(r"C:\Users\Sakthibalan\downloads\Telco_Customer_Churn.csv")
print(df.head(13))
print(df.columns.tolist())
print(df.info())
print(df.describe())
high_value=df[(df["MonthlyCharges"]>df["MonthlyCharges"].mean())&(df["tenure"]>df["tenure"].mean())]
print("\n High Value Customers")
print(high_value)
print("\n Total High Value Customers:",len(high_value))
low_value=df[(df["MonthlyCharges"]<=df["MonthlyCharges"].mean())&(df["tenure"]<=df["tenure"].mean())]
print("\n Low Value Customers")
print(low_value)
print("\n Total Low Value Customers:",len(low_value))

