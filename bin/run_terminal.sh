#!/usr/bin/env bash
set -u
. "$HOME/aios310/bin/activate" 2>/dev/null || true
exec python "$HOME/aios-skin/src/llm_terminal.py" >> "$HOME/aios-skin/logs/terminal.log" 2>&1
