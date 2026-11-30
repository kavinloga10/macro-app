"""Replays a recorded event list by synthesizing keyboard/mouse input."""

import time

from pynput import keyboard, mouse
from pynput.keyboard import Key
from pynput.mouse import Button

_kb = keyboard.Controller()
_ms = mouse.Controller()


def _str_to_key(s):
    if s.startswith("Key."):
        return getattr(Key, s.split(".", 1)[1])
    return s


def _str_to_button(s):
    return getattr(Button, s)


def _dispatch(ev):
    t = ev["type"]
    if t == "key_press":
        _kb.press(_str_to_key(ev["key"]))
    elif t == "key_release":
        _kb.release(_str_to_key(ev["key"]))
    elif t == "click":
        _ms.position = (ev["x"], ev["y"])
        btn = _str_to_button(ev["button"])
        if ev["pressed"]:
            _ms.press(btn)
        else:
            _ms.release(btn)
    elif t == "scroll":
        _ms.position = (ev["x"], ev["y"])
        _ms.scroll(ev["dx"], ev["dy"])
    elif t == "move":
        _ms.position = (ev["x"], ev["y"])


def play(events, speed=1.0, repeat=1):
    for _ in range(repeat):
        start = time.time()
        for ev in events:
            target = start + ev["t"] / speed
            delay = target - time.time()
            if delay > 0:
                time.sleep(delay)
            _dispatch(ev)
