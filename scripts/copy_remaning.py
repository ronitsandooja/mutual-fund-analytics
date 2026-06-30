import os
import shutil

SOURCE = "data/raw"
DESTINATION = "data/processed"

FILES = [
    "01_fund_master.csv",
    "03_aum_by_fund_house.csv",
    "04_monthly_sip_inflows.csv",
    "05_category_inflows.csv",
    "06_industry_folio_count.csv",
    "09_portfolio_holdings.csv",
    "10_benchmark_indices.csv"
]


def copy_files():
    os.makedirs(DESTINATION, exist_ok=True)

    for file in FILES:
        shutil.copy2(
            os.path.join(SOURCE, file),
            os.path.join(DESTINATION, file)
        )

        print(f"Copied {file}")


if __name__ == "__main__":
    copy_files()