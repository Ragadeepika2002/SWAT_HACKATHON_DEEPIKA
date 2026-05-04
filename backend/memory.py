# memory.py
import json
import os
import threading

FILE = "memory_store.json"
lock = threading.Lock() # Ensures thread-safe writes

def save_campaign(data):
    with lock: # Prevents file corruption during concurrent saves
        if not os.path.exists(FILE):
            existing = []
        else:
            with open(FILE, "r") as f:
                try:
                    existing = json.load(f)
                except json.JSONDecodeError:
                    existing = []

        existing.append(data)

        with open(FILE, "w") as f:
            json.dump(existing, f, indent=2)