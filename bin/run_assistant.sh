#!/usr/bin/env bash
set -u
. "$HOME/aios310/bin/activate" 2>/dev/null || true
exec python "$HOME/aios-skin/src/assistant_service.py" >> "$HOME/aios-skin/logs/assistant.log" 2>&1
