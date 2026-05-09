from __future__ import annotations
import pandas as pd

REQUIRED_COLUMNS = {
    "customer_tenure", "monthly_spend", "support_tickets", "contract_type", "region", "label_churn"
}


def validate_dataset(path: str) -> dict:
    df = pd.read_csv(path)
    missing = sorted(REQUIRED_COLUMNS - set(df.columns))
    duplicate_rows = int(df.duplicated().sum())
    null_rate = float(df.isna().mean().mean())
    checks = {
        "row_count": int(len(df)),
        "column_count": int(len(df.columns)),
        "missing_required_columns": missing,
        "duplicate_rows": duplicate_rows,
        "global_null_rate": round(null_rate, 5),
        "label_balance": df["label_churn"].value_counts(normalize=True).round(4).to_dict() if "label_churn" in df else {},
    }
    checks["status"] = "passed" if not missing and null_rate < 0.03 and duplicate_rows < len(df) * 0.02 else "review_required"
    return checks
