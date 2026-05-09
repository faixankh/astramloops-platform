from __future__ import annotations
import pandas as pd

NUMERIC_FEATURES = ["customer_tenure", "monthly_spend", "support_tickets"]
CATEGORICAL_FEATURES = ["contract_type", "region"]
ALL_FEATURES = NUMERIC_FEATURES + CATEGORICAL_FEATURES


def normalize_contract(value: str) -> str:
    if pd.isna(value):
        value = "monthly"
    value = str(value or "monthly").strip().lower()
    return value if value in {"monthly", "annual", "enterprise"} else "monthly"


def normalize_region(value: str) -> str:
    if pd.isna(value):
        value = "NA"
    value = str(value or "NA").strip().upper()
    return value if value in {"NA", "EU", "APAC", "MEA"} else "NA"


def coerce_frame(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["customer_tenure"] = pd.to_numeric(out["customer_tenure"], errors="coerce").fillna(0).clip(0, 120)
    out["monthly_spend"] = pd.to_numeric(out["monthly_spend"], errors="coerce").fillna(0).clip(0, 1000)
    out["support_tickets"] = pd.to_numeric(out["support_tickets"], errors="coerce").fillna(0).clip(0, 50).astype(int)
    out["contract_type"] = out["contract_type"].map(normalize_contract)
    out["region"] = out["region"].map(normalize_region)
    return out[ALL_FEATURES]
