from pathlib import Path
import sys
PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))
from backend.app.services.canary import simulate_canary
import json

if __name__ == "__main__":
    payloads = []
    for pct in [5, 10, 25, 50, 100]:
        payloads.append(simulate_canary("v2", "v3", pct, 1000))
    print(json.dumps(payloads[-1], indent=2))
