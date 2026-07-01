import os
import pandas as pd

INPUT_FILE = "data/raw/07_scheme_performance.csv"
OUTPUT_FILE = "data/processed/scheme_performance_clean.csv"


def clean_performance():
    df = pd.read_csv(INPUT_FILE)

    original_rows = len(df)

    return_columns = [
        "return_1yr_pct",
        "return_3yr_pct",
        "return_5yr_pct"
    ]

    for column in return_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    invalid_returns = df[df[return_columns].isnull().any(axis=1)]

    expense_anomalies = df[
        (df["expense_ratio_pct"] < 0.1)
        | (df["expense_ratio_pct"] > 2.5)
    ]

    print(f"Invalid return records : {len(invalid_returns)}")
    print(f"Expense anomalies      : {len(expense_anomalies)}")

    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Rows processed : {original_rows}")
    print(f"Saved to       : {OUTPUT_FILE}")


if __name__ == "__main__":
    clean_performance()