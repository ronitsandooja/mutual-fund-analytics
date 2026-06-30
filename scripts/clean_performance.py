import pandas as pd
import os

os.makedirs("data/processed", exist_ok=True)

df = pd.read_csv("data/raw/07_scheme_performance.csv")

print("Original Shape:", df.shape)

# Return columns
return_cols = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct"
]

# Convert returns to numeric
for col in return_cols:
    df[col] = pd.to_numeric(
        df[col],
        errors="coerce"
    )

# Find rows with missing return values
invalid_returns = df[df[return_cols].isnull().any(axis=1)]

print("\nInvalid Return Rows:")
print(invalid_returns)

# Expense ratio validation
anomalies = df[
    (df["expense_ratio_pct"] < 0.1) |
    (df["expense_ratio_pct"] > 2.5)
]

print("\nExpense Ratio Anomalies:")
print(anomalies)

print("\nCleaned Shape:", df.shape)

# Save
df.to_csv(
    "data/processed/scheme_performance_clean.csv",
    index=False
)

print("✅ scheme_performance_clean.csv saved successfully.")