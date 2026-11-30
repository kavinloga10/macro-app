"""Minimal Tkinter GUI for recording, playing, and hotkey-binding macros."""

import threading
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

from . import storage
from .hotkeys import HotkeyManager
from .player import play
from .recorder import MacroRecorder


class MacroAppGUI:
    def __init__(self, root):
        self.root = root
        root.title("Macro App")
        root.geometry("420x440")

        self.recorder = None
        self.recording = False
        self._recording_name = None
        self.hotkeys = HotkeyManager()
        self.hotkey_bindings = {}  # macro_name -> hotkey string

        self._build_ui()
        self._refresh_list()

        root.protocol("WM_DELETE_WINDOW", self._on_close)

    def _build_ui(self):
        frame = ttk.Frame(self.root, padding=10)
        frame.pack(fill="both", expand=True)

        self.listbox = tk.Listbox(frame)
        self.listbox.pack(fill="both", expand=True, pady=(0, 10))

        btns = ttk.Frame(frame)
        btns.pack(fill="x")

        self.record_btn = ttk.Button(btns, text="Record New", command=self.toggle_record)
        self.record_btn.grid(row=0, column=0, padx=2, pady=2, sticky="ew")

        ttk.Button(btns, text="Play", command=self.play_selected).grid(row=0, column=1, padx=2, pady=2, sticky="ew")
        ttk.Button(btns, text="Delete", command=self.delete_selected).grid(row=0, column=2, padx=2, pady=2, sticky="ew")
        ttk.Button(btns, text="Set Hotkey", command=self.set_hotkey_selected).grid(
            row=1, column=0, columnspan=3, padx=2, pady=2, sticky="ew"
        )

        for i in range(3):
            btns.columnconfigure(i, weight=1)

        opts = ttk.Frame(frame)
        opts.pack(fill="x", pady=(10, 0))
        ttk.Label(opts, text="Speed").grid(row=0, column=0)
        self.speed_var = tk.DoubleVar(value=1.0)
        ttk.Entry(opts, textvariable=self.speed_var, width=6).grid(row=0, column=1)
        ttk.Label(opts, text="Repeat").grid(row=0, column=2)
        self.repeat_var = tk.IntVar(value=1)
        ttk.Entry(opts, textvariable=self.repeat_var, width=6).grid(row=0, column=3)

        self.status_var = tk.StringVar(value="Ready")
        ttk.Label(frame, textvariable=self.status_var).pack(fill="x", pady=(10, 0))

    def _refresh_list(self):
        self.listbox.delete(0, tk.END)
        for name in storage.list_macros():
            label = name
            if name in self.hotkey_bindings:
                label += f"   [{self.hotkey_bindings[name]}]"
            self.listbox.insert(tk.END, label)

    def _selected_name(self):
        sel = self.listbox.curselection()
        if not sel:
            return None
        return self.listbox.get(sel[0]).split("   [")[0]

    def toggle_record(self):
        if not self.recording:
            name = simpledialog.askstring("Record Macro", "Name for this macro:")
            if not name:
                return
            self._recording_name = name
            self.recorder = MacroRecorder()
            self.recorder.start()
            self.recording = True
            self.record_btn.config(text="Stop Recording")
            self.status_var.set(f"Recording '{name}'... (perform the actions, then click Stop Recording)")
        else:
            events = self.recorder.stop()
            storage.save_macro(self._recording_name, events)
            self.recording = False
            self.record_btn.config(text="Record New")
            self.status_var.set(f"Saved '{self._recording_name}' ({len(events)} events)")
            self._refresh_list()

    def play_selected(self):
        name = self._selected_name()
        if name:
            self._play_macro(name)

    def _play_macro(self, name):
        try:
            events = storage.load_macro(name)
        except FileNotFoundError:
            messagebox.showerror("Macro App", f"Macro '{name}' not found.")
            return
        speed = self.speed_var.get() or 1.0
        repeat = self.repeat_var.get() or 1
        self.status_var.set(f"Playing '{name}'...")

        def run():
            play(events, speed=speed, repeat=repeat)
            self.status_var.set("Ready")

        threading.Thread(target=run, daemon=True).start()

    def delete_selected(self):
        name = self._selected_name()
        if not name:
            return
        if messagebox.askyesno("Delete Macro", f"Delete '{name}'?"):
            storage.delete_macro(name)
            self.hotkey_bindings.pop(name, None)
            self._refresh_list()
            self._apply_hotkeys()

    def set_hotkey_selected(self):
        name = self._selected_name()
        if not name:
            return
        hotkey = simpledialog.askstring(
            "Set Hotkey",
            "Hotkey (pynput format, e.g. <ctrl>+<alt>+p). Leave blank to clear:",
            initialvalue=self.hotkey_bindings.get(name, ""),
        )
        if hotkey is None:
            return
        if hotkey == "":
            self.hotkey_bindings.pop(name, None)
        else:
            self.hotkey_bindings[name] = hotkey
        self._refresh_list()
        self._apply_hotkeys()

    def _apply_hotkeys(self):
        bindings = {hotkey: (lambda n=name: self._play_macro(n)) for name, hotkey in self.hotkey_bindings.items()}
        self.hotkeys.start(bindings)

    def _on_close(self):
        self.hotkeys.stop()
        self.root.destroy()


def run_gui():
    root = tk.Tk()
    MacroAppGUI(root)
    root.mainloop()
