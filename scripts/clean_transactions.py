import os
import pandas as pd

INPUT_FILE = "data/raw/08_investor_transactions.csv"
OUTPUT_FILE = "data/processed/investor_transactions_clean.csv"


def clean_transactions():
    df = pd.read_csv(INPUT_FILE)

    original_rows = len(df)

    mapping = {
        "sip": "SIP",
        "lumpsum": "Lumpsum",
        "redemption": "Redemption"
    }

    df["transaction_type"] = (
        df["transaction_type"]
        .astype(str)
        .str.strip()
        .str.lower()
        .replace(mapping)
    )

    df = df[df["amount_inr"] > 0]

    df["transaction_date"] = pd.to_datetime(
        df["transaction_date"],
        errors="coerce"
    )

    print("\nKYC Status Values:")
    print(df["kyc_status"].value_counts())

    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"\nOriginal rows : {original_rows}")
    print(f"Final rows    : {len(df)}")
    print(f"Saved to      : {OUTPUT_FILE}")


if __name__ == "__main__":
    clean_transactions()