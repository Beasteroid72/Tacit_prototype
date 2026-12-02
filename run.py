"""Start the Tacit desktop app.

    python run.py

Everything else lives in app/ -- this file only points at it.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

try:
    from app.ui import main
except ImportError as exc:      # PyQt6 or another dependency is missing
    raise SystemExit(
        "Tacit could not start: " + str(exc) + "\n"
        "Install the dependencies first:\n"
        "    pip install -r requirements.txt"
    )

if __name__ == "__main__":
    main()
