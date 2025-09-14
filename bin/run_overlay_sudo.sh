#!/usr/bin/env bash
# Run overlay tools with sudo and proper environment
exec sudo -E XDG_RUNTIME_DIR="$XDG_RUNTIME_DIR" DISPLAY="$DISPLAY" DBUS_SESSION_BUS_ADDRESS="$DBUS_SESSION_BUS_ADDRESS" ~/aios310/bin/python ~/aios-skin/src/float_tools.py
