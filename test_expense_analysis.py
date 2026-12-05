import unittest
import pandas as pd
from expense_analysis import clean_expenses


class TestExpenseAnalysis(unittest.TestCase):

    def sample_data(self):
        return pd.DataFrame({
            "transaction_id": ["E001", "E002", "E003"],
            "date": ["2026-01-01", "2026-01-02", "2026-01-03"],
            "category": ["Food", "Food", "Transport"],
            "description": ["Lunch", "Dinner", "Bus"],
            "amount": ["100", "200", "100"],
            "payment_method": ["Cash", "UPI", "UPI"]
        })

    def test_normal_data(self):
        df = self.sample_data()
        cleaned, report = clean_expenses(df)
        self.assertEqual(len(cleaned), 3)
        self.assertEqual(report["cleaned_rows"], 3)

    def test_duplicate_removal(self):
        df = self.sample_data()
        df = pd.concat([df, df.iloc[[0]]], ignore_index=True)
        cleaned, report = clean_expenses(df)
        self.assertEqual(len(cleaned), 3)
        self.assertEqual(report["duplicates_removed"], 1)

    def test_missing_amount(self):
        df = self.sample_data()
        df.loc[0, "amount"] = None
        cleaned, report = clean_expenses(df)
        self.assertFalse(cleaned["amount"].isna().any())

    def test_same_amount_different_ids(self):
        df = self.sample_data()
        cleaned, report = clean_expenses(df)
        self.assertEqual(len(cleaned), 3)

    def test_empty_data(self):
        df = pd.DataFrame()
        with self.assertRaisesRegex(ValueError, "empty"):
            clean_expenses(df)

    def test_all_amounts_missing(self):
        df = self.sample_data()
        df["amount"] = None
        with self.assertRaisesRegex(ValueError, "All expense amounts"):
            clean_expenses(df)

    def test_unexpected_category(self):
        df = self.sample_data()
        df.loc[0, "category"] = "Travel"
        with self.assertRaisesRegex(ValueError, "Unexpected categories"):
            clean_expenses(df)


if __name__ == "__main__":
    unittest.main()
