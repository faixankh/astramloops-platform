from __future__ import annotations
from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from pathlib import Path
import json, random, math
import pandas as pd
from backend.app.db.sqlite import connect

random.seed(7)

def make_rows(n: int, drift: bool = False):
    rows = []
    regions = ["NA", "EU", "APAC", "MEA"]
    contracts = ["monthly", "annual", "enterprise"]
    for i in range(n):
        region = random.choices(regions, weights=[0.35, 0.28, 0.25, 0.12] if not drift else [0.18, 0.21, 0.47, 0.14])[0]
        contract = random.choices(contracts, weights=[0.55,0.35,0.10] if not drift else [0.68,0.25,0.07])[0]
        tenure = max(0, random.gauss(24 if not drift else 15, 13))
        spend = max(12, random.gauss(78 if not drift else 91, 28))
        tickets = max(0, int(random.expovariate(1/2.2 if not drift else 1/3.4)))
        logit = -1.05 + 0.52*tickets - 0.075*tenure + 0.024*(spend-70)
        if contract == "monthly": logit += 1.05
        if contract == "enterprise": logit -= 1.10
        if region == "APAC" and drift: logit += 0.18
        p = 1/(1+math.exp(-logit))
        label = int(random.random() < p)
        rows.append({
            "customer_id": f"cust_{i:05d}",
            "customer_tenure": round(tenure, 2),
            "monthly_spend": round(spend, 2),
            "support_tickets": tickets,
            "contract_type": contract,
            "region": region,
            "label_churn": label,
        })
    return rows

if __name__ == "__main__":
    for p in ["data/processed", "storage/artifacts", "models/registry", "results/logs", "results/benchmarks", "results/model_cards"]:
        Path(p).mkdir(parents=True, exist_ok=True)
    train = pd.DataFrame(make_rows(1200, drift=False))
    reference = pd.DataFrame(make_rows(500, drift=False))
    current = pd.DataFrame(make_rows(500, drift=True))
    scoring = current.drop(columns=["label_churn"]).head(150)
    train.to_csv("data/processed/training.csv", index=False)
    reference.to_csv("data/processed/reference.csv", index=False)
    current.to_csv("data/processed/current.csv", index=False)
    scoring.to_csv("data/processed/current_scoring.csv", index=False)
    connect().close()
    Path("results/logs/platform_seed.json").write_text(json.dumps({"training_rows": len(train), "reference_rows": len(reference), "current_rows": len(current)}, indent=2), encoding="utf-8")
    print("Seeded AstraMLOps demo data and database.")
