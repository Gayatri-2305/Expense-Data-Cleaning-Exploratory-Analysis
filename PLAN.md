
# Project Plan – Expense Data Analysis
## 1. Input
The input is a fictional expense dataset stored in expenses.csv.
It contains:
- Transaction ID
- Date
- Category
- Description
- Amount
- Payment method
## 2. Expected Output
- Cleaned expense dataset (clean.csv)
- Category-wise expense totals
- Labelled bar chart
- Summary report
## 3. Order of Operations
1. Load the CSV dataset.
2. Record the original row count.
3. Identify missing amounts.
4. Convert amounts to numeric format.
5. Identify duplicate transaction IDs.
6. Remove accidental duplicate transactions.
7. Replace missing amounts using the median.
8. Calculate category-wise totals.
9. Save the cleaned data and chart.
10. Test normal and boundary cases.
## 4. Missing Value Policy
The median amount is used to replace missing amounts because it is less sensitive to unusually high or low expenses than the mean.
Imputed amounts are estimates, not verified accounting values.
## 5. Duplicate Identification
Transaction ID is used to identify duplicate imports.
Only repeated transaction IDs are removed. Different transaction IDs with the same amount are retained.
## 6. Dependencies
- Python
- NumPy
- Pandas
- Matplotlib
