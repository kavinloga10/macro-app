"""Captures global keyboard and mouse events into a timestamped event list."""

import time

from pynput import keyboard, mouse


def _key_to_str(key):
    try:
        return key.char if key.char is not None else str(key)
    except AttributeError:
        return str(key)


class MacroRecorder:
    def __init__(self, record_mouse_moves=False):
        self.record_mouse_moves = record_mouse_moves
        self.events = []
        self._start_time = None
        self._kb_listener = None
        self._mouse_listener = None

    def _now(self):
        return time.time() - self._start_time

    def _on_key_press(self, key):
        self.events.append({"type": "key_press", "key": _key_to_str(key), "t": self._now()})

    def _on_key_release(self, key):
        self.events.append({"type": "key_release", "key": _key_to_str(key), "t": self._now()})

    def _on_click(self, x, y, button, pressed):
        self.events.append(
            {"type": "click", "x": x, "y": y, "button": button.name, "pressed": pressed, "t": self._now()}
        )

    def _on_scroll(self, x, y, dx, dy):
        self.events.append({"type": "scroll", "x": x, "y": y, "dx": dx, "dy": dy, "t": self._now()})

    def _on_move(self, x, y):
        if self.record_mouse_moves:
            self.events.append({"type": "move", "x": x, "y": y, "t": self._now()})

    def start(self):
        self.events = []
        self._start_time = time.time()
        self._kb_listener = keyboard.Listener(on_press=self._on_key_press, on_release=self._on_key_release)
        self._mouse_listener = mouse.Listener(
            on_click=self._on_click, on_scroll=self._on_scroll, on_move=self._on_move
        )
        self._kb_listener.start()
        self._mouse_listener.start()

    def stop(self):
        if self._kb_listener:
            self._kb_listener.stop()
        if self._mouse_listener:
            self._mouse_listener.stop()
        return self.events
