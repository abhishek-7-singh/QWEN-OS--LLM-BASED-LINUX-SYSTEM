# AIOS-Skin Installation Guide

## 📋 Table of Contents
1. [System Requirements](#system-requirements)
2. [Pre-Installation](#pre-installation)
3. [Installation Methods](#installation-methods)
4. [Post-Installation Setup](#post-installation-setup)
5. [Verification](#verification)
6. [Troubleshooting](#troubleshooting)

---

## 🖥️ System Requirements

### Minimum Requirements
- **OS**: Linux (Ubuntu 20.04+, Debian 11+, Fedora 35+, Arch Linux)
- **CPU**: 2+ cores, x86_64 architecture
- **RAM**: 4GB (8GB recommended)
- **Disk**: 3GB free space (10GB recommended)
- **Desktop**: Any Linux desktop environment with system tray support
  - GNOME 3.38+
  - KDE Plasma 5.20+
  - XFCE 4.16+
  - Cinnamon 5.0+
  - MATE 1.24+

### Recommended Configuration
- **OS**: Ubuntu 22.04 LTS or Ubuntu 24.04 LTS
- **CPU**: 4+ cores, x86_64
- **RAM**: 8GB+ (16GB for heavy AI workloads)
- **Disk**: 20GB+ free space (for models, logs, projects)
- **GPU**: Optional (NVIDIA with CUDA for faster inference)
- **Internet**: Required for initial setup (offline afterwards)

### Software Dependencies
- Python 3.7 or higher (3.10+ recommended)
- pip (Python package manager)
- Tesseract OCR engine
- Qt5 libraries
- Ollama (local LLM runtime)
- System tray support in desktop environment

---

## 🔧 Pre-Installation

### Step 1: Update System Packages

```bash
# Ubuntu/Debian
sudo apt update && sudo apt upgrade -y

# Fedora
sudo dnf update -y

# Arch Linux
sudo pacman -Syu
```

### Step 2: Install System Dependencies

#### Ubuntu/Debian
```bash
sudo apt install -y \
    python3 \
    python3-pip \
    python3-venv \
    python3-dev \
    tesseract-ocr \
    tesseract-ocr-eng \
    libtesseract-dev \
    libqt5widgets5 \
    libqt5gui5 \
    libqt5core5a \
    libgl1-mesa-glx \
    libglib2.0-0 \
    git \
    curl \
    wget \
    build-essential
```

#### Fedora
```bash
sudo dnf install -y \
    python3 \
    python3-pip \
    python3-devel \
    tesseract \
    tesseract-langpack-eng \
    qt5-qtbase \
    qt5-qtbase-gui \
    mesa-libGL \
    glibc \
    git \
    curl \
    wget \
    gcc \
    gcc-c++ \
    make
```

#### Arch Linux
```bash
sudo pacman -S --needed \
    python \
    python-pip \
    tesseract \
    tesseract-data-eng \
    qt5-base \
    mesa \
    glibc \
    git \
    curl \
    wget \
    base-devel
```

### Step 3: Install Ollama

#### Option A: Automatic Installation (Recommended)
```bash
curl https://ollama.ai/install.sh | sh
```

#### Option B: Manual Installation
```bash
# Download Ollama binary
curl -L https://ollama.ai/download/ollama-linux-amd64 -o ollama

# Make executable
chmod +x ollama

# Move to system path
sudo mv ollama /usr/local/bin/

# Verify installation
ollama --version
```

#### Option C: Docker Installation
```bash
# Run Ollama in Docker
docker run -d -v ollama:/root/.ollama -p 11434:11434 --name ollama ollama/ollama
```

### Step 4: Pull AI Model

```bash
# Pull the recommended model (fast, efficient)
ollama pull qwen2:0.5b

# Optional: Pull larger, more capable models
ollama pull qwen2:1.5b
ollama pull llama2:7b
ollama pull mistral:7b

# Verify models
ollama list
```

---

## 📦 Installation Methods

### Method 1: Standard Installation (Recommended)

#### 1. Clone Repository
```bash
# Navigate to desired location
cd ~/Desktop

# Clone repository
git clone https://github.com/your-repo/aios-skin.git
cd aios-skin
```

#### 2. Create Virtual Environment
```bash
# Create virtual environment
python3 -m venv .venv

# Activate virtual environment
source .venv/bin/activate

# Verify Python version
python --version  # Should be 3.7+
```

#### 3. Install Python Dependencies
```bash
# Upgrade pip
pip install --upgrade pip setuptools wheel

# Install requirements
pip install -r requirements.txt

# This will install:
# - PyQt5 (GUI framework)
# - Pillow (Image processing)
# - pytesseract (OCR wrapper)
# - opencv-python (Advanced image processing)
# - keras-ocr (Deep learning OCR)
# - Flask (Web framework for service)
# - requests (HTTP client)
# - argostranslate (Translation)
# - PyYAML (Configuration)
# - pyperclip (Clipboard operations)
# - And more...
```

#### 4. Download OCR Model Weights (Optional but Recommended)
```bash
# The trained Keras-OCR weights should be included
# If not present, the system will use pretrained models
ls -lh keras_ocr_trained_weights.h5

# If missing, download from your source
# wget https://your-server.com/keras_ocr_trained_weights.h5
```

#### 5. Make Scripts Executable
```bash
chmod +x bin/*.sh
chmod +x install_enhanced_ocr.sh
```

---

### Method 2: System-Wide Installation

#### 1. Install as System Package
```bash
# Install to system Python (requires sudo)
sudo pip3 install -r requirements.txt

# Copy files to system location
sudo mkdir -p /opt/aios-skin
sudo cp -r * /opt/aios-skin/

# Create symlinks
sudo ln -s /opt/aios-skin/bin/run_terminal.sh /usr/local/bin/aios-terminal
sudo ln -s /opt/aios-skin/bin/run_overlay.sh /usr/local/bin/aios-overlay
```

#### 2. Install Desktop Entries
```bash
# Copy desktop files
cp desktop/*.desktop ~/.local/share/applications/

# Update desktop database
update-desktop-database ~/.local/share/applications/
```

---

### Method 3: Development Installation

```bash
# Clone with development branch
git clone -b develop https://github.com/your-repo/aios-skin.git
cd aios-skin

# Create dev environment
python3 -m venv .venv-dev
source .venv-dev/bin/activate

# Install with development dependencies
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install

# Run tests
pytest tests/
```

---

## 🔐 Post-Installation Setup

### 1. Configure AIOS-Skin

#### Edit Configuration File
```bash
# Edit config/config.yaml
nano config/config.yaml
```

```yaml
# Recommended settings for first-time users
ollama:
  model: "qwen2:0.5b"           # Change if you pulled different model
  host: "http://localhost:11434"
  mode: "generate"               # Use "chat" for conversational mode

terminal:
  temperature: 0.1               # Low for deterministic commands

overlay:
  hotkeys:
    ocr: "ctrl+alt+o"
    ask: "ctrl+alt+s"
    translate: "ctrl+alt+t"
  always_on_top: true
  opacity: 0.2

translate:
  from: "en"                     # Your primary language
  to: "es"                       # Translation target (change as needed)

security:
  require_confirm: true          # Always confirm before executing commands
```

### 2. Install Translation Models (Optional)

```bash
# Activate virtual environment if not already
source .venv/bin/activate

# Install common language pairs
python3 << 'EOF'
import argostranslate.package
argostranslate.package.update_package_index()
available = argostranslate.package.get_available_packages()

# Install English <-> Spanish
for pkg in available:
    if (pkg.from_code == "en" and pkg.to_code == "es") or \
       (pkg.from_code == "es" and pkg.to_code == "en"):
        path = pkg.download()
        argostranslate.package.install_from_path(path)
        print(f"Installed: {pkg.from_name} -> {pkg.to_name}")
EOF
```

### 3. Setup Systemd Service (Optional)

#### Install as User Service
```bash
# Create systemd user directory
mkdir -p ~/.config/systemd/user

# Copy service file
cp systemd/aios-assistant.service ~/.config/systemd/user/

# Edit service to match your installation path
sed -i "s|%h/aios-skin|$(pwd)|g" ~/.config/systemd/user/aios-assistant.service

# Reload systemd
systemctl --user daemon-reload

# Enable service (start on login)
systemctl --user enable aios-assistant.service

# Start service now
systemctl --user start aios-assistant.service

# Check status
systemctl --user status aios-assistant.service
```

### 4. Setup Desktop Launchers

```bash
# Copy desktop files
mkdir -p ~/.local/share/applications
cp desktop/*.desktop ~/.local/share/applications/

# Update desktop paths
sed -i "s|/bin/bash -lc \"\$HOME/aios-skin|$(pwd)|g" ~/.local/share/applications/aios-*.desktop

# Update desktop database
update-desktop-database ~/.local/share/applications/

# Launchers now available in application menu!
```

### 5. Setup Keyboard Shortcuts (Optional)

#### GNOME
```bash
# Open Settings -> Keyboard -> Shortcuts
# Add custom shortcuts:

# OCR: Ctrl+Alt+O
Command: /home/YOUR_USER/aios-skin/bin/run_overlay.sh --ocr

# Terminal: Ctrl+Alt+T
Command: /home/YOUR_USER/aios-skin/bin/run_terminal.sh

# Circle to Search: Ctrl+Alt+S
Command: /home/YOUR_USER/aios-skin/bin/run_overlay.sh --search
```

#### KDE Plasma
```bash
# System Settings -> Shortcuts -> Custom Shortcuts
# Add new shortcuts with same commands as above
```

---

## ✅ Verification

### 1. Test Ollama Connection
```bash
# Test if Ollama is running
curl http://localhost:11434/api/version

# Expected output:
# {"version":"0.1.x"}

# Test model
ollama run qwen2:0.5b "Hello, are you working?"

# Expected: AI response text
```

### 2. Test Python Dependencies
```bash
source .venv/bin/activate

python3 << 'EOF'
# Test imports
try:
    import PyQt5
    print("✓ PyQt5")
except:
    print("✗ PyQt5 FAILED")

try:
    import PIL
    print("✓ Pillow")
except:
    print("✗ Pillow FAILED")

try:
    import pytesseract
    print("✓ pytesseract")
except:
    print("✗ pytesseract FAILED")

try:
    import flask
    print("✓ Flask")
except:
    print("✗ Flask FAILED")

try:
    import argostranslate
    print("✓ Argos Translate")
except:
    print("✗ Argos Translate FAILED")

print("\nAll critical dependencies imported successfully!")
EOF
```

### 3. Test Tesseract OCR
```bash
# Create test image
echo "Hello World" | convert -pointsize 48 text:- test.png

# Run OCR
tesseract test.png stdout

# Expected output: "Hello World"

# Clean up
rm test.png
```

### 4. Start Services

#### Terminal 1: Assistant Service
```bash
cd ~/Desktop/aios-skin
source .venv/bin/activate
./bin/run_assistant.sh

# Expected output:
# * Serving Flask app 'assistant_service'
# * Running on http://127.0.0.1:8755
```

#### Terminal 2: Test Assistant API
```bash
# Test nl2bash endpoint
curl -X POST http://127.0.0.1:8755/nl2bash \
  -H "Content-Type: application/json" \
  -d '{"task":"list files in current directory"}'

# Expected: JSON with "commands" array

# Test ask endpoint
curl -X POST http://127.0.0.1:8755/ask \
  -H "Content-Type: application/json" \
  -d '{"question":"What is 2+2?","context":""}'

# Expected: JSON with "answer" field
```

#### Terminal 3: Launch Main Application
```bash
cd ~/Desktop/aios-skin
source .venv/bin/activate
./bin/run_terminal.sh

# Expected: GUI window opens
```

### 5. Test Features

#### Test 1: Command Generation
1. Type in terminal: "check disk space"
2. Click "Create Project"
3. Verify commands appear
4. Check execution log

#### Test 2: OCR
1. Right-click system tray icon
2. Select "OCR Selection"
3. Draw rectangle around some text
4. Verify text extracted

#### Test 3: Translation
1. Copy some English text
2. Right-click tray icon
3. Select "Translate Clipboard"
4. Verify translation appears

---

## 🐛 Troubleshooting

### Issue 1: "Ollama connection refused"

**Solution**:
```bash
# Check if Ollama is running
systemctl status ollama  # System service
# OR
ps aux | grep ollama  # Manual process

# Start Ollama if not running
ollama serve &

# Test connection
curl http://localhost:11434/api/version
```

### Issue 2: "PyQt5 import error"

**Solution**:
```bash
# System PyQt5 might conflict with pip version
# Uninstall system version
sudo apt remove python3-pyqt5  # Ubuntu/Debian

# Reinstall in virtual environment
source .venv/bin/activate
pip uninstall PyQt5 PyQt5-sip
pip install PyQt5 PyQt5-sip

# Or use system PyQt5
# Deactivate venv and use system Python
```

### Issue 3: "Tesseract not found"

**Solution**:
```bash
# Install Tesseract
sudo apt install tesseract-ocr tesseract-ocr-eng

# Verify installation
which tesseract
tesseract --version

# If still not found, specify path in code
# Edit enhanced_ocr_tray.py:
# pytesseract.pytesseract.tesseract_cmd = '/usr/bin/tesseract'
```

### Issue 4: "System tray icon not showing"

**Solution**:
```bash
# GNOME: Install AppIndicator extension
sudo apt install gnome-shell-extension-appindicator
gnome-extensions enable ubuntu-appindicators@ubuntu.com

# Restart GNOME Shell: Alt+F2, type 'r', press Enter

# KDE: System tray should work by default
# Add System Tray widget if missing

# XFCE: Add Notification Area to panel
# Right-click panel -> Panel -> Add New Items -> Notification Area
```

### Issue 5: "Module 'keras_ocr' not found"

**Solution**:
```bash
# Keras-OCR has many dependencies
source .venv/bin/activate

# Install with specific versions
pip install tensorflow==2.8.0
pip install keras-ocr==0.9.0

# Or skip Keras-OCR (will fallback to Tesseract)
# Comment out keras_ocr imports in enhanced_ocr_tray.py
```

### Issue 6: "Flask service won't start"

**Solution**:
```bash
# Check if port 8755 is in use
sudo netstat -tuln | grep 8755

# Kill process using port
sudo fuser -k 8755/tcp

# Restart service
./bin/run_assistant.sh

# Or change port in config.yaml and assistant_service.py
```

### Issue 7: "Argos Translate model download fails"

**Solution**:
```bash
# Check internet connection
ping -c 3 google.com

# Manual model installation
source .venv/bin/activate
python3 << 'EOF'
import argostranslate.package
argostranslate.package.update_package_index()
available = argostranslate.package.get_available_packages()
print(f"Available packages: {len(available)}")

# Download specific package
for pkg in available:
    if pkg.from_code == "en" and pkg.to_code == "es":
        print(f"Downloading {pkg.from_name} -> {pkg.to_name}...")
        path = pkg.download()
        argostranslate.package.install_from_path(path)
        print("Done!")
        break
EOF
```

---

## 🎯 Next Steps

After successful installation:

1. **Read User Guide**: Check `docs/USER_GUIDE.md` for detailed feature tutorials
2. **Explore Examples**: Try the example workflows in `examples/` directory
3. **Customize**: Edit `config/config.yaml` to match your preferences
4. **Join Community**: Visit GitHub Discussions for help and ideas
5. **Report Issues**: Found a bug? Open an issue on GitHub

---

## 📚 Additional Resources

- **Documentation**: [DOCUMENTATION.md](DOCUMENTATION.md)
- **Project Description**: [PROJECT_DESCRIPTION.md](PROJECT_DESCRIPTION.md)
- **API Reference**: Coming soon
- **Video Tutorials**: Coming soon
- **Community Forum**: GitHub Discussions

---

## 🆘 Getting Help

If you encounter issues not covered here:

1. Check existing GitHub Issues
2. Search GitHub Discussions
3. Read complete documentation
4. Ask in community forum
5. Open new issue with:
   - System info (OS, Python version)
   - Error messages (full traceback)
   - Steps to reproduce
   - Expected vs actual behavior

---

**Installation Guide Version**: 1.0  
**Last Updated**: October 22, 2025  
**Compatible with**: AIOS-Skin 2.0.0+
