import json
import os
from datetime import datetime

HISTORY_FILE = "history.json"

def save_history(results):
    history = []

    if os.path.exists(HISTORY_FILE):
        try:
            with open(HISTORY_FILE, "r") as file:
                history = json.load(file)
        except (json.JSONDecodeError, OSError):
            history = []

    record = {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "results": results
    }

    history.append(record)
    history = history[-50:]

    with open(HISTORY_FILE, "w") as file:
        json.dump(history, file, indent=4)


def load_history():
    if not os.path.exists(HISTORY_FILE):
        return []

    try:
        with open(HISTORY_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, OSError):
        return []