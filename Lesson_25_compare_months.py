import pandas as pd
import glob
import matplotlib.pyplot as plt

files = sorted(glob.glob("expenses_2026_*.csv"))
print(files)

all_months = []
for f in files:
    df = pd.read_csv(f)
    df["month"] = f.split("_")[2][:2]
    all_months.append(df)

combined = pd.concat(all_months, ignore_index=True)

table = combined.pivot_table(index="category", columns="month", values="amount", aggfunc="sum")
print(table)
print(table.sum())

table.to_excel("monthly_comparison.xlsx")

table.T.plot(kind="bar")
plt.title("Monthly Expenses by Category (Sample Data)")
plt.legend(loc="upper left", bbox_to_anchor=(1, 1))
plt.xlabel("Month")
plt.ylabel("Amount")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("monthly_comparison.png")
print("Saved: monthly_comparison.xlsx and monthly_comparison.png")
plt.show()
