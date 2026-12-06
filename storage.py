"""
storage.py - JSON data management for Taskagotchi.

loading of game state using JSON files,
ensuring application state survives between sessions.
"""
from datetime import datetime
import json
from pathlib import Path

# Path to the persistent JSON game state
SAVE_FILE = Path("data/save.json")


def save_game_data(data: dict):
    """Save the current game state to data/save.json."""
    # Ensure the 'data/' directory exists before writing
    SAVE_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(SAVE_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2)


def validate_save(data):
    """Return True if the loaded save has valid data, False otherwise."""
    # "username" and "name" are optional: main.py reads them with .get()
    for key in ["tasks", "taskagotchi"]:
        if key not in data:
            return False
    for key in ["level", "experience_points", "caffeine", "last_seen"]:
        if key not in data["taskagotchi"]:
            return False
    try:
        datetime.fromisoformat(data["taskagotchi"]["last_seen"])
    except (ValueError, TypeError):
        return False

    return True


def load_game_data():
    """Load state from data/save.json.

    Return a fresh template if missing or corrupt."""

    default_state = {
        "username": "Team D",
        "tasks": [],
        "taskagotchi": {
            "level": 1,
            "experience_points": 0,
            "caffeine": 50,
            "last_seen": datetime.now().isoformat()
        }
    }

    # On first run the file does not exist yet, so initialize
    # and save the default state
    if not SAVE_FILE.exists():
        save_game_data(default_state)
        return default_state

    # Read existing file with error handling
    try:
        with open(SAVE_FILE, "r", encoding="utf-8") as f:
            data = json.load(f)
    except (json.JSONDecodeError, OSError):
        print("Notice: Corrupt or unreadable save file. "
              "Initializing fresh state.")
        save_game_data(default_state)
        return default_state
    if not validate_save(data):
        print("Notice: Your buddy looks strange in the save file. "
              "Initializing fresh state.")
        save_game_data(default_state)
        return default_state

    return data


def get_default_state():

    """Return a fresh default game state as a new dictionary.

    Used to create the initial save file and to reset the game. A new
    dictionary is built on every call.
    """
    return {
        "username": "Team D",
        "tasks": [],
        "taskagotchi": {
            "level": 1,
            "experience_points": 0,
            "caffeine": 50,
            "last_seen": datetime.now().isoformat(),
        },
    }


def reset_game_data():
    """Write save.json with a fresh default state."""
    state = get_default_state()
    save_game_data(state)
    return state
