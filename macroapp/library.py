"""Browse and install macros from the community library hosted on GitHub.

Anyone can contribute a macro by opening a pull request that adds a JSON
file under library/macros/ and an entry in library/index.json (see
CONTRIBUTING.md). This module fetches that index straight from GitHub, so
installing a community macro doesn't require cloning the repo.
"""

import json
import urllib.request
from urllib.error import URLError

from . import storage

REPO = "kavinloga10/macro-app"
BRANCH = "main"
RAW_BASE = f"https://raw.githubusercontent.com/{REPO}/{BRANCH}/library"


def _fetch_json(path):
    url = f"{RAW_BASE}/{path}"
    with urllib.request.urlopen(url, timeout=10) as resp:
        return json.loads(resp.read().decode("utf-8"))


def fetch_index():
    """Return the community library's macro entries: [{name, file, description, author}, ...]."""
    try:
        data = _fetch_json("index.json")
    except (URLError, OSError, ValueError) as e:
        raise RuntimeError(f"Could not reach the macro library: {e}") from e
    return data.get("macros", [])


def install(entry, local_name=None):
    """Download one library entry's events and save it as a local macro. Returns (name, path)."""
    events = _fetch_json(entry["file"])
    name = local_name or entry["name"]
    path = storage.save_macro(name, events)
    return name, path
