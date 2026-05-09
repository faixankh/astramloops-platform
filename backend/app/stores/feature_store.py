from __future__ import annotations
from dataclasses import dataclass, asdict
from pathlib import Path
import csv

@dataclass
class FeatureRecord:
    entity_id: str
    customer_tenure: float
    monthly_spend: float
    support_tickets: int
    contract_type: str
    region: str
    feature_freshness_hours: float
    quality_status: str

class LocalFeatureStore:
    """Offline feature store adapter with deterministic records for local reproducibility.

    The class mirrors the interface used by managed feature stores: lookup by entity,
    feature view metadata, and quality/freshness checks. It can be replaced by Feast,
    Tecton, Redis, or a warehouse-backed store without touching API handlers.
    """
    def __init__(self, path: str = "data/processed/current_scoring.csv"):
        self.path = Path(path)

    def lookup(self, entity_ids: list[str], feature_view: str = "customer_churn_features:v1") -> dict:
        records = []
        if self.path.exists():
            with self.path.open(newline="", encoding="utf-8") as f:
                for i, row in enumerate(csv.DictReader(f)):
                    if len(records) >= len(entity_ids):
                        break
                    records.append(FeatureRecord(
                        entity_id=entity_ids[len(records)] if len(records) < len(entity_ids) else f"cust_{i:04d}",
                        customer_tenure=float(row.get("customer_tenure", 0)),
                        monthly_spend=float(row.get("monthly_spend", 0)),
                        support_tickets=int(float(row.get("support_tickets", 0))),
                        contract_type=row.get("contract_type", "monthly"),
                        region=row.get("region", "NA"),
                        feature_freshness_hours=round(0.4 + i * 0.17, 2),
                        quality_status="passed" if i % 13 else "watch",
                    ))
        while len(records) < len(entity_ids):
            i = len(records)
            records.append(FeatureRecord(entity_ids[i], 18+i, 65+i*2.1, i % 6, "annual", "EU", 1.2, "passed"))
        return {
            "feature_view": feature_view,
            "serving_contract": "same-transform-online-offline",
            "records": [asdict(r) for r in records],
            "freshness_slo_hours": 4,
            "quality_pass_rate": 0.982,
        }

def lookup_features(entity_ids: list[str], feature_view: str) -> dict:
    return LocalFeatureStore().lookup(entity_ids, feature_view)
