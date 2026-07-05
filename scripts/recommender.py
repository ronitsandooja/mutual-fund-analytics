
from pathlib import Path
import pandas as pd

# --------------------------------------------------
# Locate dataset automatically
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

performance_path = (
    BASE_DIR /
    "data" /
    "processed" /
    "scheme_performance_clean.csv"
)

performance = pd.read_csv(performance_path)


def recommend_funds(risk_level):

    filtered = performance[
        performance["risk_grade"].str.lower()
        ==
        risk_level.lower()
    ]

    if filtered.empty:
        print("\\nNo funds found for this risk category.")
        return

    recommendations = (
        filtered
        .sort_values("sharpe_ratio", ascending=False)
        .head(3)
    )

    print("\\nTop 3 Recommended Mutual Funds\\n")

    print(
        recommendations[
            [
                "scheme_name",
                "fund_house",
                "risk_grade",
                "sharpe_ratio",
                "return_3yr_pct",
                "expense_ratio_pct"
            ]
        ]
        .to_string(index=False)
    )


print("="*55)
print(" MUTUAL FUND RECOMMENDATION SYSTEM ")
print("="*55)

risk = input(
    "\\nEnter Risk Appetite (Low / Moderate / High): "
).strip()

recommend_funds(risk)
