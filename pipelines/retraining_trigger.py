from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from backend.app.services.retraining import decide_retraining
import json

if __name__ == "__main__":
    print(json.dumps(decide_retraining(), indent=2))
