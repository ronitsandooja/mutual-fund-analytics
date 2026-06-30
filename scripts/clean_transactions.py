import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv("data/raw/08_investor_transactions.csv")

print("Original Shape:", df.shape)

# Standardize transaction types
df["transaction_type"] = (
    df["transaction_type"]
    .str.strip()
    .str.lower()
)

mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "redemption": "Redemption"
}

df["transaction_type"] = df["transaction_type"].replace(mapping)

# Keep positive amounts only
df = df[df["amount_inr"] > 0]

# Convert date
df["transaction_date"] = pd.to_datetime(
    df["transaction_date"],
    errors="coerce"
)

# Show KYC values
print("\nUnique KYC Status:")
print(df["kyc_status"].unique())

print("\nCleaned Shape:", df.shape)

# Save
df.to_csv(
    "data/processed/investor_transactions_clean.csv",
    index=False
)

print("✅ investor_transactions_clean.csv saved successfully.")