import pandas as pd

categories = ["Food", "Rent", "Utilities", "Supplies"]

oct_data = {"category": categories, "amount": [1850, 2500, 260, 140]}
nov_data = {"category": categories, "amount": [1980, 2500, 295, 155]}
dec_data = {"category": categories, "amount": [2210, 2500, 340, 180]}

pd.DataFrame(oct_data).to_csv("expenses_2026_10.csv", index=False)
pd.DataFrame(nov_data).to_csv("expenses_2026_11.csv", index=False)
pd.DataFrame(dec_data).to_csv("expenses_2026_12.csv", index=False)

print("Saved 3 monthly files")
