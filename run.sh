#!/bin/sh
# Start the Tacit desktop app.
cd "$(dirname "$0")" || exit 1
exec python3 run.py
