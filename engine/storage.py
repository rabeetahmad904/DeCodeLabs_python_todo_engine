import json
import os

DB_FILE = "tasks.json"

def load_tasks():
    """Reads data from permanent disk storage into RAM."""
    if not os.path.exists(DB_FILE):
        return []
        
    try:
        with open(DB_FILE, "r") as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError):
        print("\n[!] Warning: Database file corrupted. Initializing empty system.")
        return []

def save_tasks(tasks):
    """Writes data from RAM to permanent disk storage."""
    try:
        with open(DB_FILE, "w") as file:
            json.dump(tasks, file, indent=4)
    except IOError as e:
        print(f"\n[!] Database Error: Failed to save data. {e}")