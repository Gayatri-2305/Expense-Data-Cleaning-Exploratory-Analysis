# Expense Data Cleaning – Test Report
## 1. Testing Overview
The expense data cleaning and analysis program was tested using seven test cases.
## 2. Test Results
| Test Case ID | Test Case | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| TC01 | Normal data | Process valid records successfully | 3 records processed | PASS |
| TC02 | Duplicate removal | Remove duplicate transaction ID | 1 duplicate removed | PASS |
| TC03 | Missing amount | Replace missing amount using median | Missing amount filled successfully | PASS |
| TC04 | Same amount with different IDs | Retain both transactions | Both transactions retained | PASS |
| TC05 | Empty dataset | Display an error message | Empty dataset error raised | PASS |
| TC06 | All amounts missing | Display an error message | All amounts missing error raised | PASS |
| TC07 | Unexpected category | Display an error message | Unexpected category error raised | PASS |
## 3. Test Execution
Command used:
```bash
python -m unittest -v test_expense_analysis.py
```
## 4. Actual Test Summary
- Total test cases: 7
- Passed: 7
- Failed: 0
- Overall result: All tests passed successfully.
## 5. Conclusion
The testing results confirm that the expense cleaning function handles normal data, duplicate transactions, missing amounts, empty datasets, and unexpected categories as expected.
