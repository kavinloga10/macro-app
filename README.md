# Macro App

Record keyboard and mouse actions on macOS, save them as macros, and replay
them on demand — via the CLI, the GUI, or a global hotkey.

Free and open source (MIT licensed). Macros can also be shared: anyone can
contribute one to the built-in community library, and anyone can download
and install macros from it for free — no account needed. See
[Library](#library) below and [CONTRIBUTING.md](CONTRIBUTING.md) to add
your own.

## Setup

```bash
cd macro-app
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### macOS permissions

Recording and replaying input requires Accessibility and Input Monitoring
access for whatever process runs Python (Terminal, iTerm, or your IDE):

**System Settings → Privacy & Security → Accessibility** and
**Input Monitoring** → enable your terminal app.

You'll be prompted automatically the first time you record or play a macro
if access hasn't been granted yet.

## Usage

### GUI

```bash
python3 -m macroapp.cli gui
```

Record a macro, give it a name, then perform the actions and click "Stop
Recording". Select a saved macro to play it back, delete it, or bind it to
a global hotkey (e.g. `<ctrl>+<alt>+p`) that triggers playback from anywhere.

### CLI

```bash
# Record a macro named "login" (Ctrl+C to stop)
python3 -m macroapp.cli record login

# Play it back
python3 -m macroapp.cli play login

# Play it back twice, at half speed
python3 -m macroapp.cli play login --repeat 2 --speed 0.5

# List saved macros
python3 -m macroapp.cli list

# Delete one
python3 -m macroapp.cli delete login
```

If installed with `pip install -e .`, the `macroapp` command is also
available directly (e.g. `macroapp play login`).

Macros are stored as JSON under `~/.macroapp/macros/`.

## Library

Browse and install macros shared by the community, straight from this
GitHub repo — free, no account required:

```bash
# See what's available
python3 -m macroapp.cli library list

# Download and install one
python3 -m macroapp.cli library install select_all_copy

# ...and use it like any other saved macro
python3 -m macroapp.cli play select_all_copy
```

The GUI has a "Library" tab with the same Refresh / Install flow.

Want to share one of your own? See [CONTRIBUTING.md](CONTRIBUTING.md) — it's
a pull request adding a JSON file, no code required.

## How it works

- **Recording** (`macroapp/recorder.py`) uses `pynput` listeners to capture
  key presses/releases and mouse clicks/scrolls (and optionally movement),
  each tagged with a timestamp relative to recording start.
- **Playback** (`macroapp/player.py`) replays events through `pynput`
  controllers, sleeping between events to reproduce the original timing,
  scaled by `--speed` and repeated by `--repeat`.
- **Hotkeys** (`macroapp/hotkeys.py`) uses `pynput.keyboard.GlobalHotKeys`
  to trigger playback of a bound macro from anywhere, while the GUI is
  running.
- **Library** (`macroapp/library.py`) fetches `library/index.json` and the
  macro files it references directly from this repo's `main` branch on
  GitHub (via `raw.githubusercontent.com`), so the shared library updates
  the moment a contribution is merged — no release or republish needed.

## License

MIT — see [LICENSE](LICENSE). Free to use, modify, and redistribute.
