# QWEN OS: LLM BASED LINUX SYSTEM FOR INTEGRATED DEVELOPMENT ASSISTANCE AND REDEFINING AI WORKFLOWS

> **AI Operating System Skin** - Transform your Linux desktop into an AI-enhanced computing environment with intelligent OCR, natural language terminal, and context-aware assistance.

[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![PyQt5](https://img.shields.io/badge/GUI-PyQt5-green.svg)](https://pypi.org/project/PyQt5/)
[![Ollama](https://img.shields.io/badge/AI-Ollama-red.svg)](https://ollama.ai/)

---

##  Features at a Glance

 **AI-Powered Terminal**  
Convert natural language to bash commands. Create projects, setup environments, manage git - all with plain English.

 **Intelligent OCR**  
Extract text from anywhere on your screen. Dual-engine (Keras + Tesseract) with adaptive preprocessing for maximum accuracy.

 **Circle to Search**  
Select screen text and ask AI questions about it. Perfect for learning, research, and documentation.

 **Instant Translation**  
Translate clipboard text to 100+ languages. Completely offline with neural translation.

 **Smart Debugging**  
AI analyzes command failures with chain-of-thought reasoning and generates multiple fix approaches.

 **System Operations**  
Natural language system control. "shutdown in 5 minutes", "check disk space", "open firefox" - it just works.

---

##  Quick Start

### 1. Install Dependencies

```bash
# Ubuntu/Debian
sudo apt update
sudo apt install -y python3 python3-pip python3-venv tesseract-ocr

# Install Ollama
curl https://ollama.ai/install.sh | sh

# Pull AI model
ollama pull qwen2:0.5b
```

### 2. Setup AIOS-Skin

```bash
# Clone repository
git clone https://github.com/your-repo/aios-skin
cd aios-skin

# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install Python dependencies
pip install -r requirements.txt
```

### 3. Start Services

```bash
# Terminal 1: Start AI assistant service
./bin/run_assistant.sh

# Terminal 2: Launch main application
./bin/run_terminal.sh
```

### 4. Try It Out!

**Example 1: Create a Flutter Project**
```
1. Open AIOS Terminal
2. Set project path: ~/Projects
3. Type: "Create Flutter YouTube clone app"
4. Click "Create Project"
5. Review generated commands
6. Click "Execute Selected"
```

**Example 2: Extract Text from Screen**
```
1. Right-click system tray icon
2. Select "OCR Selection"
3. Draw rectangle around text
4. Text automatically copied to clipboard!
```

**Example 3: Translate Clipboard**
```
1. Copy any text
2. Right-click tray icon
3. Select "Translate Clipboard"
4. Translation copied back to clipboard!
```

---

##  Documentation

- **[Complete Documentation](DOCUMENTATION.md)** - Detailed technical documentation
- **[Project Description](PROJECT_DESCRIPTION.md)** - Architecture and design philosophy
- **[Installation Guide](docs/INSTALLATION.md)** - Step-by-step setup (coming soon)
- **[User Guide](docs/USER_GUIDE.md)** - Feature tutorials (coming soon)
- **[API Reference](docs/API.md)** - Developer API docs (coming soon)

---

##  Screenshots

### AI Terminal - Natural Language Commands
```
┌─────────────────────────────────────────────────────────┐
│ Project Path: ~/Projects                [Browse]        │
├─────────────────────────────────────────────────────────┤
│  Task Description:                                      │
│ ┌─────────────────────────────────────────────────────┐ │
│ │ Create a React e-commerce website with:             │ │
│ │ - Product catalog                                   │ │
│ │ - Shopping cart                                     │ │
│ │ - Payment integration                               │ │
│ └─────────────────────────────────────────────────────┘ │
├─────────────────────────────────────────────────────────┤
│ [ Create] [ Setup] [ Git]                               │
│ [ System] [ Execute] [ Debug]                           │
├─────────────────────────────────────────────────────────┤
│ Generated Commands:                        [🗑️ Clear]  │
│ [✓] [01]  REACT | mkdir -p ~/Projects                  │
│ [✓] [02]  REACT | cd ~/Projects                        │
│ [✓] [03]  REACT | npx create-react-app ecommerce       │
│ [✓] [04]  REACT | cd ecommerce                         │
│ [✓] [05]  REACT | npm install react-router-dom...      │
└─────────────────────────────────────────────────────────┘
```

### Debug Assistant - Chain-of-Thought Analysis
```
┌─────────────────────────────────────────────────────────┐
│ 🤖 AI Debug Assistant - Chain of Thought               │
├─────────────────────────────────────────────────────────┤
│ [ Error Analysis] [ AI Solutions] [ AI Reasoning]       │
├─────────────────────────────────────────────────────────┤
│  Command Failed (Exit Code: 127)                        │
│ Command: flutter create my_app                          │
│                                                         │
│  AI CHAIN-OF-THOUGHT ANALYSIS:                          │
│                                                         │
│ Step 1: Understanding the command                       │
│ • User wants to create Flutter mobile app               │
│ • Flutter CLI tool is required                          │
│                                                         │
│ Step 2: Analyzing error pattern                         │
│ • Exit code 127 = command not found                     │
│ • Flutter SDK is not installed or not in PATH           │
│                                                         │
│ Step 3: Identifying root causes                         │
│ • Primary: Flutter SDK not installed                    │
│ • Secondary: PATH environment not configured            │
│                                                         │
│ Step 4: Generating solutions                            │
│  Generated 3 fix approaches:                            │
│                                                         │
│ [Selected] 🔧 SOLUTION 1: Install via Snap              │
│ Commands:                                               │
│   1. sudo apt update                                    │
│   2. sudo snap install flutter --classic                │
│   3. flutter doctor                                     │
│                                                         │
│ [ Apply Selected Solution]                              │
└─────────────────────────────────────────────────────────┘
```


##  Components

### 1. **LLM Terminal** (`llm_terminal.py`)
The main application - AI-powered terminal for development workflows.

**Features**:
- Natural language to bash command translation
- Project creation (Flutter, React, Node.js, Python, etc.)
- Environment setup automation
- Git operations with natural language
- System operations (power, files, network)
- AI debug assistant with chain-of-thought reasoning

### 2. **AI Overlay** (`ai_overlay_complete.py`)
System tray application for screen-based AI interactions.

**Features**:
- Smart OCR with enhanced preprocessing
- Circle to Search (extract text + ask AI)
- Clipboard translation (100+ languages)
- Always-available via system tray

### 3. **Enhanced OCR** (`enhanced_ocr_tray.py`)
Advanced OCR with multiple engines and adaptive preprocessing.

**Features**:
- Dual-engine OCR (Keras + Tesseract)
- Adaptive image preprocessing
- Multi-strategy extraction
- Consistency checking
- Text editing and beautification
- AI summarization

### 4. **Assistant Service** (`assistant_service.py`)
Flask microservice bridging GUI and Ollama LLM.

**Endpoints**:
- `POST /nl2bash` - Natural language to bash commands
- `POST /ask` - Context-aware question answering

### 5. **Float Tools** (`float_tools_complete.py`)
Floating toolbar for quick access to AI features.

---

##  Configuration

Edit `config/config.yaml` to customize:

```yaml
# AI Model Settings
ollama:
  model: "qwen2:0.5b"           # Change to other Ollama models
  host: "http://localhost:11434"
  mode: "generate"               # or "chat"

# Terminal Settings
terminal:
  temperature: 0.1               # Lower = more deterministic

# Overlay Hotkeys
overlay:
  hotkeys:
    ocr: "ctrl+alt+o"            # Customize shortcuts
    ask: "ctrl+alt+s"
    translate: "ctrl+alt+t"
  always_on_top: true
  opacity: 0.2

# Translation Languages
translate:
  from: "en"                     # Source language
  to: "hi"                       # Target language

# Security
security:
  require_confirm: true          # Confirm before executing commands
```

---

##  Troubleshooting

### Common Issues

**1. "AI service unavailable"**
```bash
# Check if assistant service is running
ps aux | grep assistant_service

# Restart service
pkill -f assistant_service
./bin/run_assistant.sh &
```

**2. "Ollama connection refused"**
```bash
# Check Ollama status
ollama list

# Start Ollama
systemctl start ollama  # If using systemd
# OR
ollama serve  # Manual start
```

**3. "OCR not finding text"**
```bash
# Verify Tesseract installation
tesseract --version

# Install if missing
sudo apt install tesseract-ocr tesseract-ocr-eng
```

**4. "System tray icon not showing"**
```bash
# Check desktop environment supports system tray
# Install tray support for your DE:

# GNOME
sudo apt install gnome-shell-extension-appindicator

# KDE - usually built-in

# XFCE
# System tray should be in panel by default
```

**5. "Commands not executing"**
```bash
# Check execution logs
tail -f logs/terminal.log
tail -f logs/execution.log

# Verify bash is available
which bash

# Check permissions
chmod +x bin/*.sh
```

---

## 🤝 Contributing

We welcome contributions! Here's how:

### Development Setup

```bash
# Clone and setup
git clone https://github.com/your-repo/aios-skin
cd aios-skin
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt

# Install pre-commit hooks
pre-commit install

# Run tests
pytest tests/

# Format code
black src/
isort src/
```

### Contribution Areas

-  **Bug Fixes**: Fix issues, improve stability
-  **Features**: Add new capabilities
-  **Documentation**: Improve docs, write tutorials
-  **Localization**: Translate UI to other languages
-  **Testing**: Add unit tests, integration tests
-  **UI/UX**: Design improvements, accessibility

### Guidelines

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open Pull Request

---

##  Project Stats

- **Lines of Code**: 8,000+
- **Python Files**: 15+
- **Shell Scripts**: 10+
- **Components**: 5 major modules
- **Supported Languages**: 100+ (OCR & Translation)
- **AI Models**: 2 (Keras-OCR, Qwen2)
- **Features**: 20+


---

##  Acknowledgments

- **Ollama** - Excellent local LLM runtime
- **Keras-OCR** - Powerful deep learning OCR
- **Tesseract** - Reliable OCR engine
- **Argos Translate** - Offline neural translation
- **PyQt5** - Cross-platform GUI framework
- **Open Source Community** - For countless tools and libraries

---

##  Contact & Support

- **GitHub Issues**: [Report bugs](https://github.com/your-repo/aios-skin/issues)
- **Discussions**: [Community forum](https://github.com/your-repo/aios-skin/discussions)
- **Email**: support@aios-skin.local
- **Documentation**: [Full docs](DOCUMENTATION.md)

---

##  Star History

If you find AIOS-Skin useful, please consider giving it a star ⭐ on GitHub!

---

**Made with ❤️ by Abhishek Singh**

**Last Updated**: October 22, 2025 | **Status**: Active Development
