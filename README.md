# Macro App

Record keyboard and mouse actions on macOS, save them as macros, and replay
them on demand — via the CLI, the GUI, or a global hotkey.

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
