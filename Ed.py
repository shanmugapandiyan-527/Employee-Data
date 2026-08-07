import pandas as pd

df = pd.read_csv(r"./employees(1).csv")
print(df)

print(df.info()) 
average_salary = df["Salary"].mean()
print(average_salary)

df["Salary"]=df["Salary"].fillna(df["Salary"].mean())
df["Age"] = df["Age"].fillna(df["Age"].mean())

it_employee=df[df["Department"]=="IT"]
print(it_employee)

highest=df.loc[df["Salary"].idxmax()]
print(highest)

Department_salary = df.groupby("Department")["Salary"].mean()
print(Department_salary)

sorted_data = df.sort_values(by="Salary", ascending=False)
sorted_data = sorted_data.reset_index(drop=True)

print(sorted_data)