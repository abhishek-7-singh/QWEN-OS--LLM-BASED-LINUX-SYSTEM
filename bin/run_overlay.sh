#!/usr/bin/env bash
set -u
. "$HOME/aios310/bin/activate" 2>/dev/null || true
exec sudo -E python "$HOME/aios-skin/src/float_tools.py" >> "$HOME/aios-skin/logs/overlay.log" 2>&1
