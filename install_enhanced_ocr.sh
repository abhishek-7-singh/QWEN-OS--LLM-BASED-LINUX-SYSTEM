# #!/bin/bash

# echo "🤖 Installing AI-Enhanced OCR System Tray Application"

# # Update weights path
# WEIGHTS_PATH="/home/shawn/aios-skin/keras_ocr_trained_weights.h5"

# # 1. Install Python dependencies
# echo "📦 Installing Python dependencies..."
# pip3 install keras-ocr PyQt5 pillow pytesseract pyperclip requests numpy pyyaml tensorflow

# # 2. Install system dependencies
# echo "🔧 Installing system dependencies..."
# sudo apt update
# sudo apt install -y tesseract-ocr tesseract-ocr-eng python3-pyqt5 python3-pip

# # 3. Create directories
# echo "📁 Creating directories..."
# mkdir -p ~/.config/enhanced-ocr
# mkdir -p ~/.local/bin

# # 4. Check if weights file exists
# echo "⚖️ Checking trained model weights..."
# if [ -f "$WEIGHTS_PATH" ]; then
#     echo "✅ Found weights file: $WEIGHTS_PATH"
# else
#     echo "❌ Weights file not found: $WEIGHTS_PATH"
#     echo "Please ensure the weights file is in the correct location"
#     exit 1
# fi

# # 5. Copy main script
# echo "📜 Installing main script..."
# cp enhanced_ocr_tray.py ~/.local/bin/
# chmod +x ~/.local/bin/enhanced_ocr_tray.py

# # 6. Create config file
# echo "⚙️ Creating config file..."
# cat > ~/.config/enhanced-ocr/config.yaml << EOF
# ai_endpoint: "http://127.0.0.1:8755/ask"
# ocr_timeout: 30
# debug_mode: false
# model_path: "$WEIGHTS_PATH"
# EOF

# # 7. Create desktop entry
# echo "🖥️ Creating desktop entry..."
# cat > ~/.local/share/applications/enhanced-ocr-tray.desktop << EOF
# [Desktop Entry]
# Name=AI-Enhanced OCR Tray
# Comment=AI-powered OCR system tray application with trained model
# Exec=/usr/bin/python3 /home/$USER/.local/bin/enhanced_ocr_tray.py
# Icon=text-x-generic
# Type=Application
# Categories=Utility;Office;
# StartupNotify=false
# Terminal=false
# X-GNOME-Autostart-enabled=true
# EOF

# # 8. Create autostart entry
# echo "🚀 Setting up autostart..."
# mkdir -p ~/.config/autostart
# cp ~/.local/share/applications/enhanced-ocr-tray.desktop ~/.config/autostart/

# # 9. Create systemd service (optional)
# echo "⚙️ Creating systemd user service..."
# mkdir -p ~/.config/systemd/user
# cat > ~/.config/systemd/user/enhanced-ocr-tray.service << EOF
# [Unit]
# Description=AI-Enhanced OCR Tray Application
# After=graphical-session.target

# [Service]
# Type=simple
# ExecStart=/usr/bin/python3 /home/$USER/.local/bin/enhanced_ocr_tray.py
# Restart=on-failure
# Environment=DISPLAY=:0
# Environment=QT_QPA_PLATFORM=xcb
# WorkingDirectory=/home/$USER

# [Install]
# WantedBy=default.target
# EOF

# # Enable the service
# systemctl --user daemon-reload
# systemctl --user enable enhanced-ocr-tray.service

# echo "✅ Installation complete!"
# echo ""
# echo "🎯 Next steps:"
# echo "1. Reboot or run: systemctl --user start enhanced-ocr-tray.service"
# echo "2. Or directly run: python3 ~/.local/bin/enhanced_ocr_tray.py"
# echo "3. Right-click the system tray icon to access OCR features"
# echo "4. Use '🤖 AI-Enhanced OCR' for best results with your trained model"
# echo ""
# echo "📁 Installed files:"
# echo "  - Script: ~/.local/bin/enhanced_ocr_tray.py"
# echo "  - Weights: $WEIGHTS_PATH"
# echo "  - Config: ~/.config/enhanced-ocr/config.yaml"
# echo "  - Desktop: ~/.local/share/applications/enhanced-ocr-tray.desktop"
# echo ""
# echo "🔧 To test immediately:"
# echo "  python3 ~/.local/bin/enhanced_ocr_tray.py"



#!/bin/bash
echo "🤖 Installing AI-Enhanced OCR System Tray Application (FIXED VERSION)"

# Update weights path - YOUR ACTUAL PATH
WEIGHTS_PATH="/home/shawn/aios-skin/keras_ocr_trained_weights.h5"

# 1. Install system dependencies first
echo "🔧 Installing system dependencies..."
sudo apt update
sudo apt install -y python3 python3-venv python3-pip python3-dev libgl1-mesa-glx tesseract-ocr tesseract-ocr-eng

# 2. Create clean virtual environment (CRITICAL FOR COMPATIBILITY)
echo "🏗️ Creating clean virtual environment..."
python3 -m venv ~/ocr_env
source ~/ocr_env/bin/activate
echo "✅ Using isolated environment: ~/ocr_env"

# 3. Install COMPATIBLE Python dependencies (FIXED VERSIONS)
echo "📦 Installing compatible Python dependencies..."
pip install --upgrade pip
pip install numpy==1.24.3       # Compatible with TensorFlow 2.11
pip install tensorflow==2.11.0   # Stable version
pip install keras-ocr==0.8.9     # Works with above versions
pip install PyQt5==5.15.7 pillow pytesseract pyperclip requests pyyaml

# 4. Create directories
echo "📁 Creating directories..."
mkdir -p ~/.config/enhanced-ocr
mkdir -p ~/.local/bin

# 5. Check if weights file exists
echo "⚖️ Checking trained model weights..."
if [ -f "$WEIGHTS_PATH" ]; then
    echo "✅ Found weights file: $WEIGHTS_PATH"
else
    echo "❌ Weights file not found: $WEIGHTS_PATH"
    echo "Please ensure the weights file is in the correct location"
    exit 1
fi

# 6. Copy main script
echo "📜 Installing main script..."
cp enhanced_ocr_tray.py ~/.local/bin/
chmod +x ~/.local/bin/enhanced_ocr_tray.py

# 7. Create wrapper script that activates virtual environment
echo "🔄 Creating environment wrapper..."
cat > ~/.local/bin/enhanced_ocr_wrapper.sh << 'EOF'
#!/bin/bash
source ~/ocr_env/bin/activate
cd ~/.local/bin
python3 enhanced_ocr_tray.py
EOF
chmod +x ~/.local/bin/enhanced_ocr_wrapper.sh

# 8. Create config file
echo "⚙️ Creating config file..."
cat > ~/.config/enhanced-ocr/config.yaml << EOF
ai_endpoint: "http://127.0.0.1:8755/ask"
ocr_timeout: 30
debug_mode: false
model_path: "$WEIGHTS_PATH"
EOF

# 9. Create desktop entry (uses wrapper for proper environment)
echo "🖥️ Creating desktop entry..."
mkdir -p ~/.local/share/applications
cat > ~/.local/share/applications/enhanced-ocr-tray.desktop << EOF
[Desktop Entry]
Name=AI-Enhanced OCR Tray
Comment=AI-powered OCR system tray application with trained model
Exec=$HOME/.local/bin/enhanced_ocr_wrapper.sh
Icon=text-x-generic
Type=Application
Categories=Utility;Office;
StartupNotify=false
Terminal=false
X-GNOME-Autostart-enabled=true
EOF

# 10. Create autostart entry
echo "🚀 Setting up autostart..."
mkdir -p ~/.config/autostart
cp ~/.local/share/applications/enhanced-ocr-tray.desktop ~/.config/autostart/

# 11. Create systemd service
echo "⚙️ Creating systemd user service..."
mkdir -p ~/.config/systemd/user
cat > ~/.config/systemd/user/enhanced-ocr-tray.service << EOF
[Unit]
Description=AI-Enhanced OCR Tray Application
After=graphical-session.target

[Service]
Type=simple
ExecStart=$HOME/.local/bin/enhanced_ocr_wrapper.sh
Restart=on-failure
Environment=DISPLAY=:0
Environment=QT_QPA_PLATFORM=xcb
WorkingDirectory=$HOME

[Install]
WantedBy=default.target
EOF

# Enable the service
systemctl --user daemon-reload
systemctl --user enable enhanced-ocr-tray.service

# 12. Test installation
echo "🧪 Testing installation..."
source ~/ocr_env/bin/activate
python3 -c "
try:
    import keras_ocr
    pipeline = keras_ocr.pipeline.Pipeline()
    pipeline.recognizer.load_weights('$WEIGHTS_PATH')
    print('✅ Your trained model loads successfully!')
except Exception as e:
    print(f'❌ Error loading model: {e}')
"

echo ""
echo "✅ Installation complete!"
echo ""
echo "🎯 Usage Options:"
echo "1. Test immediately: ~/.local/bin/enhanced_ocr_wrapper.sh"
echo "2. Start service: systemctl --user start enhanced-ocr-tray.service"
echo "3. Check status: systemctl --user status enhanced-ocr-tray.service"
echo ""
echo "📁 Installed files:"
echo "  - Virtual env: ~/ocr_env/"
echo "  - Script: ~/.local/bin/enhanced_ocr_tray.py"
echo "  - Wrapper: ~/.local/bin/enhanced_ocr_wrapper.sh"
echo "  - Weights: $WEIGHTS_PATH"
echo "  - Config: ~/.config/enhanced-ocr/config.yaml"
echo ""
echo "🔧 Right-click the system tray icon to access OCR features!"
echo "💡 Uses your trained model at: $WEIGHTS_PATH"
