# memory_manager.py — FINAL STABLE MEMORY SYSTEM

import json
import os

MEMORY_FILE = "memory.json"


def load_memory():
    """Load memory from file safely"""
    try:
        if not os.path.exists(MEMORY_FILE):
            return {}

        with open(MEMORY_FILE, "r") as f:
            return json.load(f)

    except Exception:
        return {}  # fallback if file corrupt


def save_memory(data):
    """Save memory safely"""
    try:
        with open(MEMORY_FILE, "w") as f:
            json.dump(data, f, indent=4)
    except Exception as e:
        print("Memory save error:", e)


def remember(key, value):
    """Store a key-value pair"""
    data = load_memory()
    data[key] = value
    save_memory(data)


def recall(key):
    """Retrieve a value by key"""
    data = load_memory()
    return data.get(key)


def delete(key):
    """Remove a memory key"""
    data = load_memory()
    if key in data:
        del data[key]
        save_memory(data)


def clear_memory():
    """Clear all memory"""
    save_memory({})