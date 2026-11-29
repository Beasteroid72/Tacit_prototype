"""Start the Tacit desktop app.

Run this file from the repository root:

    python run.py

It adds desktop/ to the import path and starts the PyQt interface.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "desktop"))

try:
    from app_qt import main
except ImportError as exc:  # PyQt6 or another dependency is missing
    raise SystemExit(
        "Tacit could not start: " + str(exc) + "\n"
        "Install the dependencies first:\n"
        "    pip install -r requirements.txt"
    )

if __name__ == "__main__":
    main()
