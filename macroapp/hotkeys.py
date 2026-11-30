"""Manages a global hotkey listener that triggers macro playback."""

from pynput import keyboard


class HotkeyManager:
    def __init__(self):
        self._listener = None

    def start(self, bindings):
        """bindings: dict mapping a pynput hotkey string (e.g. '<ctrl>+<alt>+p') to a callback."""
        self.stop()
        if not bindings:
            return
        self._listener = keyboard.GlobalHotKeys(bindings)
        self._listener.start()

    def stop(self):
        if self._listener:
            self._listener.stop()
            self._listener = None
