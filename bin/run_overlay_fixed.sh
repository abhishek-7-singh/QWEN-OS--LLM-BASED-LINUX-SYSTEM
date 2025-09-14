#!/usr/bin/env bash
set -u

# Activate the Python 3.10 venv
. "$HOME/aios310/bin/activate" 2>/dev/null || true

# Use a log location that works with sudo
LOG_FILE="/tmp/aios_overlay.log"

# Run the overlay tools
exec python "$HOME/aios-skin/src/float_tools.py" >> "$LOG_FILE" 2>&1
