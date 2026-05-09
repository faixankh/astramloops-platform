from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from backend.app.ml.drift import run_drift_report
import json

if __name__ == "__main__":
    report = run_drift_report("data/processed/reference.csv", "data/processed/current.csv")
    print(json.dumps(report, indent=2))
