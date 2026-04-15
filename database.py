import json
import os

DB_FILE = "oceanix_db.json"

DEFAULT_STATE = {
    "sim": {"river": 0.2, "fishing": 0.3, "temp": 28.5, "spill": False, "yolo_detections": 0.0},
    "portfolio": {
        "credits": 47.5,
        "earnings": 712.5,
        "surveys": 18,
        "pending_credits": 0.0,
        "current_rhs": 0,
        "logs": [
            {"reef": "Bangaram Atoll East", "rhs": 91, "delta": "+6", "credits": "12.0", "status": "Minted"},
            {"reef": "Netrani North Wall", "rhs": 72, "delta": "+11", "credits": "22.0", "status": "Minted"}
        ]
    }
}

def load_db():
    if not os.path.exists(DB_FILE):
        save_db(DEFAULT_STATE)
        return DEFAULT_STATE
    try:
        with open(DB_FILE, "r") as f:
            return json.load(f)
    except json.JSONDecodeError:
        return DEFAULT_STATE

def save_db(data):
    with open(DB_FILE, "w") as f:
        json.dump(data, f, indent=4)