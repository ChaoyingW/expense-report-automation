import pandas as pd

df = pd.read_excel("shop_expenses.xlsx", sheet_name="Sheet1", usecols="A:E", nrows=10)
df["date"] = pd.to_datetime(df["date"], unit="D", origin="1899-12-30")
print(df)

summary = df.groupby("category")["amount"].sum()
print(summary)

print("Total:", df["amount"].sum())
summary.to_excel("expense_summary.xlsx", sheet_name="Summary")
print("Saved: expense_summary.xlsx")
