"""Persistence for saved macros, stored as JSON files under ~/.macroapp/macros."""

import json
from pathlib import Path

MACRO_DIR = Path.home() / ".macroapp" / "macros"


def ensure_dir():
    MACRO_DIR.mkdir(parents=True, exist_ok=True)


def save_macro(name, events):
    ensure_dir()
    path = MACRO_DIR / f"{name}.json"
    with open(path, "w") as f:
        json.dump(events, f, indent=2)
    return path


def load_macro(name):
    path = MACRO_DIR / f"{name}.json"
    with open(path) as f:
        return json.load(f)


def list_macros():
    ensure_dir()
    return sorted(p.stem for p in MACRO_DIR.glob("*.json"))


def delete_macro(name):
    path = MACRO_DIR / f"{name}.json"
    path.unlink(missing_ok=True)
