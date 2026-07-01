import os
import pandas as pd

INPUT_FILE = "data/raw/02_nav_history.csv"
OUTPUT_FILE = "data/processed/nav_history_clean.csv"


def clean_nav():
    df = pd.read_csv(INPUT_FILE)

    original_rows = len(df)

    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    df = df.sort_values(["amfi_code", "date"])

    df = df.drop_duplicates()

    df["nav"] = df.groupby("amfi_code")["nav"].ffill()

    df = df[df["nav"] > 0]

    os.makedirs("data/processed", exist_ok=True)

    df.to_csv(OUTPUT_FILE, index=False)

    print(f"Original rows : {original_rows}")
    print(f"Final rows    : {len(df)}")
    print(f"Saved to      : {OUTPUT_FILE}")


if __name__ == "__main__":
    clean_nav()