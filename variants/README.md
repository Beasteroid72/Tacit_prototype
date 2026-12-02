# Variants

Older branches, kept here so their work stays in `main` without cluttering
the app. Each folder is self-contained and is **not** imported by the app.

| Folder | Came from | What it holds |
|---|---|---|
| `edit-learning/` | `edit-learning` | engine that learns from corrections typed by hand |
| `phone-demo/` | `phone-demo` | browser phone-keyboard demo (open `index.html`) |
| `readme/` | `readme` | earlier long-form README |
| `ui-redesign-pyqt/` | `ui-redesign-pyqt` | first PyQt rewrite, before it became `app/ui.py` |

The Tkinter version that used to live in `desktop/app_tkinter.py` (and the
`dist/tacit_demo.exe` built from it) was removed; the app is PyQt only.
