from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from backend.app.ml.trainer import train_and_register
from pathlib import Path
import json

if __name__ == "__main__":
    runs = [
        train_and_register("data/processed/training.csv", "logistic_regression", "v1"),
        train_and_register("data/processed/training.csv", "random_forest", "v2"),
        train_and_register("data/processed/training.csv", "hist_gradient_boosting", "v3"),
    ]
    Path("results/benchmarks").mkdir(parents=True, exist_ok=True)
    Path("results/benchmarks/training_runs.json").write_text(json.dumps(runs, indent=2), encoding="utf-8")
    Path("results/benchmarks/latest_model_metrics.json").write_text(json.dumps(runs[-1]["metrics"], indent=2), encoding="utf-8")
    print(json.dumps(runs[-1], indent=2))
