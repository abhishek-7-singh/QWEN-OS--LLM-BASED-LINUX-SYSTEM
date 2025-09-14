#!/usr/bin/env bash
set -e

# AI Overlay Launcher Script
echo "🚀 Starting AI Overlay Tools..."

# Check if virtual environment exists
if [ ! -d "$HOME/aios310" ]; then
    echo "❌ Virtual environment not found at ~/aios310"
    echo "Please run the installer first."
    exit 1
fi

# Activate virtual environment
source "$HOME/aios310/bin/activate"

# Set environment variables for GUI
export QT_QPA_PLATFORM=${QT_QPA_PLATFORM:-xcb}
export DISPLAY=${DISPLAY:-:0}

# Create logs directory
mkdir -p "$HOME/aios-skin/logs"

# Check if AI assistant service is running
if ! systemctl --user is-active --quiet aios-assistant.service; then
    echo "⚠️  AI assistant service is not running. Starting it..."
    systemctl --user start aios-assistant.service
    sleep 2
fi

# Run the complete AI overlay application
echo "✨ Launching AI Overlay with full features..."
python "$HOME/aios-skin/src/ai_overlay_complete.py" 2>&1 | tee "$HOME/aios-skin/logs/overlay_$(date +%Y%m%d_%H%M%S).log"
