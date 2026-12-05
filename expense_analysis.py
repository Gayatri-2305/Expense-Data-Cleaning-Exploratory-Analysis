import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os
import json
os.makedirs("outputs", exist_ok=True)
EXPECTED_CATEGORIES = [
    "Food", "Transport", "Stationery", "Equipment"
]
def clean_expenses(df):
    if df.empty:
        raise ValueError("The expense dataset is empty.")
    required_columns = [
        "transaction_id", "date", "category",
        "description", "amount", "payment_method"
    ]
    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Missing required column: {column}")
    df = df.copy()
    original_rows = len(df)
    print("Original number of rows:", original_rows)
    print("\nMissing values:")
    print(df.isnull().sum())
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
    missing_amounts = int(df["amount"].isna().sum())
    duplicate_count = int(
        df.duplicated(subset="transaction_id").sum()
    )
    print("\nDuplicate records found:", duplicate_count)
    df = df.drop_duplicates(
        subset="transaction_id", keep="first"
    )
    unexpected = (
        set(df["category"].dropna()) - set(EXPECTED_CATEGORIES)
    )
    if unexpected:
        raise ValueError(
            f"Unexpected categories found: {sorted(unexpected)}"
        )
    if df["amount"].isna().all():
        raise ValueError("All expense amounts are missing.")
    median_amount = df["amount"].median()
    df["amount"] = df["amount"].fillna(median_amount)
    df = df.dropna(
        subset=["transaction_id", "date", "category"]
    )
    if not np.isfinite(df["amount"]).all():
        raise ValueError("Invalid or non-finite expense amounts found.")
    report = {
        "original_rows": original_rows,
        "cleaned_rows": len(df),
        "missing_amounts_before": missing_amounts,
        "duplicates_removed": duplicate_count,
        "median_used": float(median_amount)
    }
    return df, report
def run_analysis():
    df = pd.read_csv(
        "expenses.csv", dtype={"amount": "string"}
    )
    print("ORIGINAL DATASET")
    print(df)
    cleaned_df, report = clean_expenses(df)
    print("\nCLEANING REPORT")
    print(report)
    cleaned_df.to_csv("outputs/clean.csv", index=False)
    print("\nCLEANED DATASET")
    print(cleaned_df)
    print("\nSTATISTICAL SUMMARY")
    print(cleaned_df["amount"].describe())
    category_totals = (
        cleaned_df.groupby("category")["amount"].sum()
    )
    print("\nCATEGORY-WISE EXPENSE TOTALS")
    print(category_totals)
    category_totals.to_csv(
        "outputs/category_totals.csv"
    )
    total_expense = cleaned_df["amount"].sum()
    print("\nTOTAL EXPENSE:", total_expense)
    plt.figure(figsize=(8, 5))
    category_totals.plot(
        kind="bar", edgecolor="black"
    )
    plt.title("Category-wise Expense Analysis")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Expense")
    plt.xticks(rotation=45)
    plt.grid(axis="y", linestyle="--", alpha=0.5)
    plt.tight_layout()
    plt.savefig(
        "outputs/category_totals.png", dpi=300
    )
    plt.show()
    summary = {
        "total_transactions": int(len(cleaned_df)),
        "total_expense": float(total_expense),
        "average_expense": float(cleaned_df["amount"].mean()),
        "highest_expense": float(cleaned_df["amount"].max()),
        "lowest_expense": float(cleaned_df["amount"].min()),
        **report
    }
    with open(
        "outputs/analysis_summary.json", "w"
    ) as file:
        json.dump(summary, file, indent=4)
    print("\nAnalysis completed successfully!")
    print("Check the outputs folder for results.")
if __name__ == "__main__":
    run_analysis()
