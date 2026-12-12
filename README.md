# expense-report-automation

A Python script that reads a monthly expense Excel file and automatically creates a summary report and a pie chart.

**Note: the data in this project is made-up sample data for practice, not from a real business.**

## What It Does

- Reads `shop_expenses.xlsx` with pandas
- Converts Excel date numbers back to real dates
- Totals spending by category (like SUMIF in Excel)
- Calculates each category's share of total spending
- Adds a Total row
- Saves the summary to a new Excel file: `expense_report.xlsx`
- Draws a pie chart and saves it as `expense_pie.png`

## Result

| Category | Amount | Share (%) |
|---|---|---|
| Rent | 2500 | 50.7 |
| Food | 1980 | 40.2 |
| Utilities | 295 | 6.0 |
| Supplies | 155 | 3.1 |
| **Total** | **4930** | **100.0** |

![November expenses pie chart](expense_pie.png)

Each month, replace the input file and run the script again. The report and chart are created in seconds, with no manual work in Excel.

## How to Run

1. Install pandas, openpyxl and matplotlib.
2. Put `shop_expenses.xlsx` in the same folder as the scripts.
3. Run `Lesson_23_summary_report.py`.

## Files

- `Lesson_22_read_excel.py`: reads the Excel file, fixes dates, and totals spending by category
- `Lesson_23_summary_report.py`: creates the full report (shares, Total row, Excel file and pie chart)
- `shop_expenses.xlsx`: input file (sample data)
- `expense_report.xlsx`: report created by the script
- `expense_pie.png`: pie chart created by the script
- `Lesson_24_make_months.py`: creates three monthly sample files (October to December)
- `Lesson_25_compare_months.py`: finds all monthly files, combines them, and compares months
- `expenses_2026_10.csv`, `expenses_2026_11.csv`, `expenses_2026_12.csv`: monthly input files (sample data)
- `monthly_comparison.xlsx`: comparison table created by the script
- `monthly_comparison.png`: bar chart created by the script

## Monthly Comparison (Lessons 24-25)

The script finds every file named `expenses_2026_*.csv`, combines them, and builds a pivot table by category and month. New months are picked up automatically, with no code changes.

| Category | Oct | Nov | Dec |
|---|---|---|---|
| Food | 1850 | 1980 | 2210 |
| Rent | 2500 | 2500 | 2500 |
| Supplies | 140 | 155 | 180 |
| Utilities | 260 | 295 | 340 |
| **Total** | **4750** | **4930** | **5230** |

Total spending rose about 10% from October to December. Rent stayed the same; Food grew the most (+360).

![Monthly expenses bar chart](monthly_comparison.png)
  
