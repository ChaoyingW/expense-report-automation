import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_excel("shop_expenses.xlsx", sheet_name="Sheet1", usecols="A:E", nrows=10)

summary = df.groupby("category")["amount"].sum().reset_index()
summary["share"] = (summary["amount"] / summary["amount"].sum() * 100).round(1)
summary = summary.sort_values("amount", ascending=False)

total = pd.DataFrame({"category": ["Total"], "amount": [summary["amount"].sum()], "share": [100.0]})
report = pd.concat([summary, total], ignore_index=True)
print(report)

report.to_excel("expense_report.xlsx", sheet_name="Summary", index=False)

plt.pie(summary["amount"], labels=summary["category"], autopct="%1.0f%%")
plt.title("November Expenses by Category (Sample Data)")
plt.savefig("expense_pie.png")
print("Saved: expense_report.xlsx and expense_pie.png")
plt.show()
