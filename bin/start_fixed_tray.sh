#!/usr/bin/env bash

# Fixed Tray Launcher
echo "🔧 Starting Fixed Tray Icon..."

# Activate venv
source "$HOME/aios310/bin/activate"

# Set GUI environment
export QT_QPA_PLATFORM=xcb
export DISPLAY=${DISPLAY:-:0}

# Run fixed tray in background
nohup python "$HOME/aios-skin/src/fixed_tray.py" > /dev/null 2>&1 &

echo "✅ Fixed tray icon started in background"
echo "Look for computer icon in your system tray"
