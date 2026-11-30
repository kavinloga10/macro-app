"""Command-line entry point: record, play, list, delete, and gui subcommands."""

import argparse
import time

from . import storage
from .player import play
from .recorder import MacroRecorder


def cmd_record(args):
    print(f"Recording macro '{args.name}'. Perform your actions, then press Ctrl+C to stop.")
    recorder = MacroRecorder(record_mouse_moves=args.moves)
    recorder.start()
    try:
        while True:
            time.sleep(0.1)
    except KeyboardInterrupt:
        pass
    events = recorder.stop()
    path = storage.save_macro(args.name, events)
    print(f"\nSaved {len(events)} events to {path}")


def cmd_play(args):
    events = storage.load_macro(args.name)
    print(f"Playing '{args.name}' ({len(events)} events, speed={args.speed}, repeat={args.repeat})...")
    play(events, speed=args.speed, repeat=args.repeat)
    print("Done.")


def cmd_list(args):
    macros = storage.list_macros()
    if not macros:
        print("No macros saved yet.")
        return
    for name in macros:
        print(name)


def cmd_delete(args):
    storage.delete_macro(args.name)
    print(f"Deleted '{args.name}'.")


def cmd_gui(args):
    from .gui import run_gui

    run_gui()


def cmd_library_list(args):
    from . import library

    try:
        entries = library.fetch_index()
    except RuntimeError as e:
        print(e)
        return
    if not entries:
        print("Library is empty.")
        return
    for e in entries:
        print(f"{e['name']:<20} {e.get('description', '')}  (by {e.get('author', 'unknown')})")


def cmd_library_install(args):
    from . import library

    try:
        entries = library.fetch_index()
    except RuntimeError as e:
        print(e)
        return
    match = next((e for e in entries if e["name"] == args.name), None)
    if not match:
        print(f"'{args.name}' not found in the library. Run 'macroapp library list' to see what's available.")
        return
    name, path = library.install(match, local_name=args.as_name)
    print(f"Installed '{name}' to {path}")


def main():
    parser = argparse.ArgumentParser(prog="macroapp", description="Record and replay keyboard/mouse macros.")
    sub = parser.add_subparsers(dest="command", required=True)

    p_record = sub.add_parser("record", help="Record a new macro")
    p_record.add_argument("name", help="Name to save the macro under")
    p_record.add_argument("--moves", action="store_true", help="Also record mouse movement (larger files)")
    p_record.set_defaults(func=cmd_record)

    p_play = sub.add_parser("play", help="Play back a saved macro")
    p_play.add_argument("name", help="Macro name to play")
    p_play.add_argument("--speed", type=float, default=1.0, help="Playback speed multiplier")
    p_play.add_argument("--repeat", type=int, default=1, help="Number of times to repeat")
    p_play.set_defaults(func=cmd_play)

    p_list = sub.add_parser("list", help="List saved macros")
    p_list.set_defaults(func=cmd_list)

    p_delete = sub.add_parser("delete", help="Delete a saved macro")
    p_delete.add_argument("name")
    p_delete.set_defaults(func=cmd_delete)

    p_gui = sub.add_parser("gui", help="Launch the graphical interface")
    p_gui.set_defaults(func=cmd_gui)

    p_library = sub.add_parser("library", help="Browse and install macros from the community library")
    lib_sub = p_library.add_subparsers(dest="library_command", required=True)

    p_lib_list = lib_sub.add_parser("list", help="List macros available in the community library")
    p_lib_list.set_defaults(func=cmd_library_list)

    p_lib_install = lib_sub.add_parser("install", help="Download a macro from the community library")
    p_lib_install.add_argument("name", help="Name of the library macro to install")
    p_lib_install.add_argument("--as", dest="as_name", default=None, help="Save under a different local name")
    p_lib_install.set_defaults(func=cmd_library_install)

    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()
