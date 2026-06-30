import os
import pandas as pd
from sqlalchemy import create_engine

DATABASE = "bluestock_mf.db"

engine = create_engine(f"sqlite:///{DATABASE}")

FILES = {
    "fund_master": "data/processed/01_fund_master.csv",
    "nav_history": "data/processed/nav_history_clean.csv",
    "aum_by_fund_house": "data/processed/03_aum_by_fund_house.csv",
    "monthly_sip_inflows": "data/processed/04_monthly_sip_inflows.csv",
    "category_inflows": "data/processed/05_category_inflows.csv",
    "industry_folio_count": "data/processed/06_industry_folio_count.csv",
    "scheme_performance": "data/processed/scheme_performance_clean.csv",
    "investor_transactions": "data/processed/investor_transactions_clean.csv",
    "portfolio_holdings": "data/processed/09_portfolio_holdings.csv",
    "benchmark_indices": "data/processed/10_benchmark_indices.csv"
}

print("\nLoading datasets into SQLite...\n")

for table_name, file_path in FILES.items():

    df = pd.read_csv(file_path)

    df.to_sql(
        table_name,
        engine,
        if_exists="replace",
        index=False
    )

    print(f"{table_name:<30} {len(df)} rows")

print(f"\nDatabase created: {DATABASE}")