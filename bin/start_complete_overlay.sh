#!/usr/bin/env bash

echo "🚀 Starting Complete AI Overlay with all features..."

# Kill any existing instances
pkill -f "ai_overlay_full.py"

# Create logs directory
mkdir -p "$HOME/aios-skin/logs"

# Start with nohup (survives terminal closure)
nohup "$HOME/aios310/bin/python" "$HOME/aios-skin/src/ai_overlay_full.py" \
  > "$HOME/aios-skin/logs/overlay_$(date +%Y%m%d_%H%M%S).log" 2>&1 &

echo "✅ Complete AI Overlay started (PID: $!)"
echo "📋 Features: OCR Selection, Circle to Search, Translation"
echo "📝 Logs: ~/aios-skin/logs/"
echo "🔍 Check: ps aux | grep ai_overlay_full.py"

sleep 2
if ps aux | grep -q "[a]i_overlay_full.py"; then
    echo "✅ AI Overlay is running - look for tray icon!"
else
    echo "❌ AI Overlay failed to start - check logs"
fi
