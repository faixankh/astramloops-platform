from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from backend.app.services.batch import run_batch
import json

if __name__ == "__main__":
    result = run_batch("data/processed/current_scoring.csv", "storage/artifacts/batch_predictions.csv")
    print(json.dumps(result, indent=2))
