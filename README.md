# Expense Data Cleaning and Exploratory Analysis
## 1. Project Description
This project performs expense data cleaning and exploratory data analysis using Python.
The dataset contains fictional expense transactions with missing values and duplicate transaction IDs.
The project identifies and removes duplicate transactions, handles missing expense amounts using median imputation, calculates category-wise expenses, and generates a bar chart.
## 2. Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
## 3. Project Structure
- expenses.csv - Original expense dataset
- expense_analysis.py - Main Python program
- test_expense_analysis.py - Test cases
- requirements.txt - Required Python libraries
- PLAN.md - Project plan
- outputs/ - Generated results
## 4. Installation
Install the required libraries using:
```bash
python -m pip install -r requirements.txt
```
## 5. Execution Instructions
Run the main program:
```bash
python expense_analysis.py
```
Run the test program:
```bash
python -m unittest -v test_expense_analysis.py
```
## 6. Generated Outputs
The outputs folder contains:
- clean.csv - Cleaned expense dataset
- category_totals.csv - Category-wise expense totals
- category_totals.png - Expense bar chart
## 7. Observations
- Original dataset contains 15 rows.
- One duplicate transaction ID was identified and removed.
- One missing expense amount was identified.
- The missing amount was replaced using the median value of 200.
- Final cleaned dataset contains 14 rows.
- Equipment has the highest total expense of 1950.
- Transport has the lowest total expense of 400.
- Total expense after cleaning is 4290.
## 8. Testing
1. Normal data
2. Duplicate removal
3. Missing amount
4. Same amount with different IDs
5. Empty dataset
6. All amounts missing
7. Unexpected category
## 9. Limitations
- The dataset contains fictional expense records.
- Median imputation estimates missing amounts and may not represent actual expenses.
- Only the predefined expense categories are accepted.
- Duplicate transactions are identified using transaction IDs.