import os
from pathlib import Path

DATA_DIR = Path(
    os.environ.get("OORTFALL_DATA_DIR", "data")
)

GALAXY_FILE = DATA_DIR / "galaxy.json"
GAME_STATE_FILE = DATA_DIR / "game_state.json"
ORDERS_FILE = DATA_DIR / "orders.json"

def ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)