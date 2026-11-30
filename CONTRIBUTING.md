# Contributing a macro to the library

Anyone can add a macro to the shared library — no code changes required.
Once merged, it's instantly installable by anyone via `macroapp library
install <name>` or the GUI's Library tab, pulled straight from this repo on
GitHub.

## Steps

1. Fork the repo and create a branch.
2. Record your macro (`python3 -m macroapp.cli record my_macro`, or via the
   GUI), then find the JSON file it saved under `~/.macroapp/macros/`.
3. Copy that file into `library/macros/<name>.json` in your fork.
4. Add an entry for it in `library/index.json`:

   ```json
   {
     "name": "my_macro",
     "file": "macros/my_macro.json",
     "description": "One sentence describing what it does and on what app/OS.",
     "author": "your-github-username"
   }
   ```

5. Open a pull request.

## Guidelines for portable macros

Macros are recorded as raw keyboard/mouse events, so they don't automatically
work for everyone:

- **Prefer keyboard shortcuts over mouse clicks/movement.** A mouse click at
  pixel `(840, 512)` only lands in the right place on your exact screen
  resolution and window layout. Keyboard shortcuts (like `Cmd+A`, `Cmd+T`)
  work regardless of screen size.
- **Note the OS and app it's for** in the description (e.g. "macOS,
  keyboard-only" or "Chrome on macOS").
- **Keep it short.** A macro is meant to be a small, reusable action, not a
  multi-minute recorded session.
- **Don't include anything personal.** Review your recorded JSON file before
  submitting — it contains every key and click you made in that session,
  including anything you typed into the window that was focused (passwords,
  personal notes, etc.) if you forgot to stop recording.

## Reviewing

PRs are reviewed for the above — valid JSON, a clear description, and no
captured mouse coordinates where a keyboard shortcut would do.
