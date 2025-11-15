# AIOS-Skin - Complete Technical Documentation

## 📋 Table of Contents
1. [Overview](#overview)
2. [Getting Started](#getting-started)
3. [Architecture](#architecture)
4. [Core Features](#core-features)
5. [Installation](#installation)
6. [Usage Guide](#usage-guide)
7. [Components Deep Dive](#components-deep-dive)
8. [API Reference](#api-reference)
9. [Configuration](#configuration)
10. [Troubleshooting](#troubleshooting)
11. [Development](#development)
12. [Advanced Topics](#advanced-topics)

---

## 🌟 Overview

**AIOS-Skin (AI Operating System Skin)** is a comprehensive Linux desktop overlay system that transforms your desktop into an AI-enhanced computing environment. It combines intelligent OCR, natural language command translation, context-aware AI assistance, and real-time translation into a seamless, privacy-focused, local-first application suite.

### What Makes AIOS-Skin Unique?

1. **Complete Local Processing**: All AI happens on your machine via Ollama - no cloud dependencies
2. **Multi-Modal Intelligence**: Screen OCR + Natural Language + Context Understanding
3. **Developer-Centric**: Built by developers, for developers, with workflow acceleration in mind
4. **Privacy First**: Your screen content, commands, and data never leave your computer
5. **Modular Design**: Use individual components or the complete suite
6. **Smart Debugging**: AI-powered error analysis with chain-of-thought reasoning

### Key Capabilities

#### � AI-Powered Features
- **Natural Language to Bash**: Convert plain English to executable commands
- **Context-Aware Assistance**: AI understands your project type and workflow
- **Chain-of-Thought Debugging**: See how AI reasons about errors and solutions
- **Smart Command Generation**: Project-specific command sequences
- **Error Pattern Recognition**: Learn from common failures

#### 🖥️ System Operations
- **Power Management**: Shutdown, restart, suspend with natural language
- **File Operations**: Find, clean, organize with AI assistance
- **Network Tools**: Connectivity tests, IP info, WiFi management
- **Application Launchers**: Quick access to common apps
- **System Monitoring**: Disk, memory, CPU, processes

#### � Intelligent OCR
- **Dual-Engine OCR**: Keras-OCR (trained) + Tesseract (fallback)
- **Adaptive Preprocessing**: Automatic image optimization
- **Multi-Strategy Extraction**: Try multiple approaches, choose best result
- **Consistency Checking**: Compare results across engines
- **Circle to Search**: Select, extract, ask AI about the text

#### 🌐 Translation & Localization
- **100+ Languages**: Offline neural translation with Argos
- **Clipboard Integration**: Instant translation of copied text
- **Bidirectional**: Translate between any supported language pair
- **Context-Aware**: Maintains meaning and technical terms

#### � Developer Workflow
- **Project Scaffolding**: Flutter, React, Node.js, Python, etc.
- **Environment Setup**: One-command tool installation
- **Git Integration**: Natural language git operations
- **Package Management**: AI-assisted dependency management
- **Test Generation**: Coming soon

---

## � Getting Started

### Quick Start (5 Minutes)

```bash
# 1. Clone repository
cd ~/Desktop
git clone https://github.com/your-repo/aios-skin
cd aios-skin

# 2. Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Install Ollama (if not already installed)
curl https://ollama.ai/install.sh | sh

# 5. Pull LLM model
ollama pull qwen2:0.5b

# 6. Start assistant service (in background)
./bin/run_assistant.sh &

# 7. Launch main application
./bin/run_terminal.sh
```

### System Requirements

**Minimum**:
- OS: Linux (Ubuntu 20.04+, Debian 11+, or equivalent)
- CPU: 2+ cores, x86_64
- RAM: 4GB
- Disk: 3GB free space
- Desktop Environment: Any with system tray support (GNOME, KDE, XFCE, etc.)

**Recommended**:
- OS: Ubuntu 22.04 LTS or newer
- CPU: 4+ cores, x86_64
- RAM: 8GB+
- Disk: 10GB+ free space (for models and logs)
- GPU: Optional, for faster AI inference

**Software Dependencies**:
- Python 3.7 or higher
- PyQt5
- Tesseract OCR
- Ollama
- System tray support

---

## 🏗️ Architecture

### System Components

```
┌─────────────────────────────────────────────────┐
│         QwenOS Developer Terminal               │
├─────────────────────────────────────────────────┤
│  ┌───────────────┐  ┌──────────────────────┐   │
│  │  Main Window  │  │  System Operations   │   │
│  │   Terminal    │  │      Window          │   │
│  └───────┬───────┘  └─────────┬────────────┘   │
│          │                    │                 │
│  ┌───────┴───────────────────┴────────────┐    │
│  │        Debug Window                     │    │
│  │  (AI Chain-of-Thought Analysis)         │    │
│  └──────────────────────────────────────────┘   │
├─────────────────────────────────────────────────┤
│              LLM Service Layer                  │
│         (http://127.0.0.1:8755/nl2bash)         │
└─────────────────────────────────────────────────┘
```

### Technology Stack
- **Frontend**: PyQt5 (Qt 5.x)
- **Backend**: Python 3.x
- **AI Service**: HTTP-based LLM service (port 8755)
- **Configuration**: YAML
- **System Interface**: subprocess, os modules

---

## ✨ Features

### 1. AI Command Generation
- Natural language to bash command translation
- Context-aware command sequences
- Project type detection (Flutter, React, Node.js, etc.)
- Multi-step workflow generation

### 2. System Operations
Organized into five categories:

#### 📊 System Info
- Disk space checking
- Memory usage monitoring
- CPU information
- Process management
- Battery status
- Temperature monitoring
- System uptime
- Display information

#### ⚡ Power Management
- Shutdown/restart controls
- Suspend/hibernate
- Screen lock
- Display power management
- Scheduled shutdowns

#### 🚀 Applications
- Quick launch common applications
- File managers
- Text editors
- Media players
- System tools

#### 📁 File Operations
- Directory listing
- Large file finder
- Trash management
- Permission viewing
- File search utilities

#### 🌐 Network Operations
- Internet connectivity testing
- Network interface management
- WiFi operations
- IP address discovery
- Network usage monitoring

### 3. AI Debug Assistant

#### Chain-of-Thought Analysis
The debug window provides multi-stage error analysis:

**Step 1**: Command understanding
- Parses failed command
- Identifies command intent
- Extracts context

**Step 2**: Error pattern analysis
- Categorizes error type
- Identifies root causes
- Maps to known patterns

**Step 3**: Root cause identification
- Deep analysis of failure reasons
- Environment checking
- Dependency validation

**Step 4**: Solution generation
- Multiple fix approaches
- Prioritized solutions
- Executable command sequences

**Step 5**: Validation
- Solution feasibility check
- Risk assessment
- Alternative approaches

#### Tabs
1. **🔍 Error Analysis**: Detailed error breakdown
2. **🔧 AI Solutions**: Generated fix commands
3. **🧠 AI Reasoning**: Chain-of-thought process

---

## 📦 Installation

### Prerequisites
```bash
# Python 3.7 or higher
python3 --version

# PyQt5
pip install PyQt5

# YAML support
pip install PyYAML

# Requests library
pip install requests
```

### System Requirements
- **OS**: Linux (Debian/Ubuntu/Kali preferred)
- **Python**: 3.7+
- **RAM**: 2GB minimum
- **Disk**: 100MB for application

### Setup Steps

1. **Clone/Download the repository**
```bash
cd ~/Desktop
git clone <repository-url> aios-skin
cd aios-skin
```

2. **Install dependencies**
```bash
pip install -r requirements.txt
```

3. **Configure the application**
Create `config/config.yaml`:
```yaml
service:
  host: 127.0.0.1
  port: 8755
  endpoint: /nl2bash

paths:
  default_project_path: ~/Projects
  log_directory: ./logs

ui:
  theme: Fusion
  window_size:
    width: 1400
    height: 900
```

4. **Start the LLM service** (if not running)
```bash
# Your LLM service should be accessible at http://127.0.0.1:8755
# Ensure it's running before launching the terminal
```

5. **Run the application**
```bash
python src/llm_terminal.py
```

---

## 📖 Usage Guide

### Basic Workflow

#### 1. Launch Application
```bash
cd ~/Desktop/aios-skin
python src/llm_terminal.py
```

#### 2. Set Project Path
- Use the "Browse" button or manually enter the path
- Default: `~/Projects`

#### 3. Enter Task Description
Example prompts:

**Project Creation:**
```
Create a Flutter YouTube clone app
Build a React e-commerce website
Make a Node.js REST API server
```

**Environment Setup:**
```
Install Flutter SDK
Setup Python development environment
Install Docker and Docker Compose
```

**Git Operations:**
```
Initialize git repository
Push to GitHub remote origin
Create new branch feature-login
```

**System Operations:**
```
Check disk space and memory
Shutdown system in 5 minutes
Open Firefox browser
```

#### 4. Generate Commands
Click the appropriate button:
- 📱 **Create Project**: Generates project scaffolding commands
- 🔧 **Setup Environment**: Generates installation/setup commands
- 📁 **Git Operations**: Generates git workflow commands
- 🖥️ **System Operations**: Opens system operations window

#### 5. Review Generated Commands
- Commands appear in the left panel
- Each command is checkable (enabled by default)
- Color-coded by category
- Numbered sequentially

#### 6. Execute Commands
- Click ⚡ **Execute Selected**
- Monitor progress in the execution log
- Real-time status updates

#### 7. Handle Errors (if any)
- Failed commands automatically trigger the Debug Assistant
- Review AI analysis in the debug window
- Apply suggested fixes
- Re-execute commands

---

## 🔧 Components

### 1. Terminal (Main Window)

#### Class: `Terminal`

**Purpose**: Main application window providing command generation and execution interface.

**Key Methods**:

```python
def generate_commands(self, task_type: str)
    """Generate commands based on task type"""
    # Calls LLM service to generate command sequences
    # Updates UI with generated commands

def call_llm_for_commands(self, user_task: str, task_type: str, project_path: str) -> dict
    """Send request to LLM service"""
    # Constructs prompt
    # Calls HTTP API
    # Returns structured JSON response

def process_llm_response(self, llm_response: dict)
    """Process and display LLM-generated commands"""
    # Extracts commands from response
    # Updates command list
    # Logs reasoning

def execute_regular_command(self, cmd: str) -> Tuple[int, str]
    """Execute single bash command"""
    # Handles special commands (cd, etc.)
    # Captures output/errors
    # Returns exit code and error message

def run_selected(self)
    """Execute all checked commands sequentially"""
    # Iterates through command list
    # Executes each command
    # Handles errors and updates UI
```

**UI Layout**:
```
┌─────────────────────────────────────────────┐
│ Project Path: [_______________] [Browse]    │
├─────────────────────────────────────────────┤
│ Task Description                            │
│ ┌─────────────────────────────────────────┐ │
│ │ Multi-line text input for natural       │ │
│ │ language task description               │ │
│ └─────────────────────────────────────────┘ │
├─────────────────────────────────────────────┤
│ [📱 Create] [🔧 Setup] [📁 Git]            │
│ [🖥️ System] [⚡ Execute] [🐛 Debug]         │
├─────────────────────────────────────────────┤
│ Generated Commands:           [🗑️ Clear]   │
│ ┌─────────────────────────────────────────┐ │
│ │ [✓] [01] 📱 FLUTTER | flutter create... │ │
│ │ [✓] [02] 📱 FLUTTER | cd project...     │ │
│ │ [✓] [03] 📱 FLUTTER | flutter pub add...│ │
│ └─────────────────────────────────────────┘ │
└─────────────────────────────────────────────┘
```

### 2. System Operations Window

#### Class: `SystemOperationsWindow`

**Purpose**: Provides pre-defined system commands organized by category.

**Features**:
- Tabbed interface for different operation types
- Grid layout of command buttons
- Quick command input with natural language parsing
- Add to main terminal functionality

**Tabs**:
1. **📊 System Info**: Monitoring commands
2. **⚡ Power**: Power management
3. **🚀 Applications**: Quick launchers
4. **📁 Files**: File operations
5. **🌐 Network**: Network utilities

**Key Methods**:

```python
def create_command_grid(self, layout, commands, category)
    """Create button grid for commands"""
    # Generates buttons for each command
    # Applies styling
    # Connects click handlers

def parse_natural_language_command(self, text: str) -> str
    """Parse natural language to system command"""
    # Pattern matching for common phrases
    # Returns executable command or None

def add_system_command(self, command, category, description)
    """Add command to parent terminal"""
    # Sends command to main window
    # Shows confirmation
```

### 3. Debug Window

#### Class: `DebugWindow`

**Purpose**: AI-powered error analysis and solution generation.

**Features**:
- Chain-of-thought reasoning display
- Multiple solution generation
- One-click fix application
- Error context tracking

**Key Methods**:

```python
def add_failed_command(self, command, error_output, exit_code, context=None)
    """Add failed command for analysis"""
    # Stores error context
    # Formats error details
    # Triggers auto-analysis

def analyze_current_error(self)
    """Perform AI analysis of current error"""
    # Generates immediate fallback solutions
    # Launches background LLM analysis
    # Updates UI with results

def _generate_fallback_solutions(self) -> List[dict]
    """Generate pattern-based solutions"""
    # Error pattern matching
    # Returns structured solution list

def _analyze_error_background(self)
    """Background thread for AI analysis"""
    # Constructs analysis prompt
    # Calls LLM service
    # Processes and displays results

def create_enhanced_analysis_prompt(self) -> str
    """Create comprehensive analysis prompt"""
    # Includes full context
    # Structured format for LLM
    # Requests specific output format
```

**Analysis Prompt Structure**:
```
You are an expert Linux system administrator and developer.
Analyze this command failure and provide EXACTLY 3 solutions.

FAILED COMMAND: <command>
ERROR DETAILS: <error_output>
SYSTEM CONTEXT: <pwd, project_type, recent_commands>

REQUIRED OUTPUT FORMAT:
SOLUTION_1: Quick Fix
COMMANDS:
command1
command2

SOLUTION_2: Comprehensive Fix
COMMANDS:
command1
command2
command3

SOLUTION_3: Alternative Approach
COMMANDS:
command1

ANALYSIS: Brief explanation
```

---

## 🔌 API Reference

### LLM Service API

**Endpoint**: `http://127.0.0.1:8755/nl2bash`

**Method**: POST

**Request Body**:
```json
{
  "task": "Natural language task description with context"
}
```

**Response Body**:
```json
{
  "reasoning": "Brief explanation of the plan",
  "commands": [
    {
      "command": "bash command string",
      "description": "Human-readable description"
    }
  ],
  "project_type": "flutter|react|node|python|generic",
  "raw": "Full LLM response text (optional)",
  "explain": "Additional explanation (optional)"
}
```

**Error Responses**:
- `500`: Internal server error
- `400`: Bad request (invalid JSON)
- `timeout`: Service unavailable

### Configuration File Schema

**File**: `config/config.yaml`

```yaml
service:
  host: string           # LLM service host
  port: integer          # LLM service port
  endpoint: string       # API endpoint path
  timeout: integer       # Request timeout (seconds)

paths:
  default_project_path: string  # Default project directory
  log_directory: string         # Log file location

ui:
  theme: string          # Qt theme name
  window_size:
    width: integer       # Main window width
    height: integer      # Main window height
  font:
    family: string       # Font family
    size: integer        # Font size

execution:
  max_output_lines: integer     # Max log output lines
  auto_scroll: boolean          # Auto-scroll log
  confirm_before_execute: boolean

debug:
  auto_analyze: boolean         # Auto-trigger debug on error
  max_solutions: integer        # Max solutions to generate
  show_reasoning: boolean       # Display chain-of-thought
```

---

## ⚙️ Configuration

### Environment Variables

```bash
# LLM Service Configuration
export AIOS_SERVICE_HOST="127.0.0.1"
export AIOS_SERVICE_PORT="8755"

# Default Paths
export AIOS_PROJECT_PATH="$HOME/Projects"
export AIOS_CONFIG_PATH="$HOME/.config/aios-terminal"

# Logging
export AIOS_LOG_LEVEL="INFO"  # DEBUG, INFO, WARNING, ERROR
export AIOS_LOG_FILE="$HOME/.config/aios-terminal/terminal.log"
```

### User Preferences

Create `~/.config/aios-terminal/preferences.yaml`:

```yaml
recent_projects:
  - /home/user/Projects/flutter-app
  - /home/user/Projects/react-website

command_history:
  max_entries: 100
  save_on_exit: true

shortcuts:
  execute: "Ctrl+E"
  clear: "Ctrl+K"
  debug: "Ctrl+D"

appearance:
  dark_mode: true
  command_colors:
    flutter: "#C8FFFF"
    react: "#C8F0FF"
    git: "#C8FFC8"
    setup: "#FFE6C8"
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. LLM Service Connection Failed

**Symptom**: "❌ LLM communication error"

**Solutions**:
```bash
# Check if service is running
curl http://127.0.0.1:8755/health

# Restart the service
systemctl restart aios-llm-service

# Check firewall
sudo ufw status
sudo ufw allow 8755
```

#### 2. Commands Not Executing

**Symptom**: Commands stay in "Pending" state

**Solutions**:
- Check terminal permissions
- Verify bash is installed: `which bash`
- Check command syntax in the list
- Review execution log for errors

#### 3. Flutter Commands Failing

**Symptom**: "flutter: command not found"

**Solutions**:
```bash
# Install Flutter
sudo snap install flutter --classic

# Add to PATH
echo 'export PATH="$PATH:/snap/bin"' >> ~/.bashrc
source ~/.bashrc

# Verify installation
flutter doctor
```

#### 4. Debug Window Not Showing Solutions

**Symptom**: Empty solutions list

**Solutions**:
- Check LLM service connection
- Verify error output is captured
- Review error analysis tab for details
- Check system logs: `tail -f logs/debug.log`

#### 5. UI Freezing

**Symptom**: Application becomes unresponsive

**Solutions**:
- LLM requests run in background threads
- Check terminal for blocking subprocess calls
- Increase timeout values in config
- Restart application

### Debug Mode

Enable debug logging:

```bash
# Set environment variable
export AIOS_DEBUG=1

# Run with debug output
python src/llm_terminal.py --debug
```

### Log Files

Check logs for detailed error information:
```bash
# Application log
tail -f logs/terminal.log

# Execution log
tail -f logs/execution.log

# Debug window log
tail -f logs/debug.log
```

---

## 👨‍💻 Development

### Project Structure

```
aios-skin/
├── src/
│   ├── llm_terminal.py          # Main application
│   ├── ai_overlay_complete.py   # Overlay features
│   ├── assistant_service.py     # Assistant backend
│   └── float_tools*.py          # Floating tool windows
├── config/
│   └── config.yaml              # Application configuration
├── bin/
│   ├── run_ai_overlay.sh        # Launch scripts
│   └── run_terminal.sh
├── systemd/
│   └── aios-assistant.service   # Systemd service
├── desktop/
│   ├── aios-overlay.desktop     # Desktop entry
│   └── aios-terminal.desktop
├── logs/                         # Log directory
├── requirements.txt              # Python dependencies
└── README.md
```

### Adding New Features

#### 1. Add New Command Category

**Step 1**: Define commands in `SystemOperationsWindow`

```python
def create_my_category_tab(self):
    tab = QtWidgets.QWidget()
    layout = QtWidgets.QVBoxLayout(tab)
    
    commands = [
        ("Display Name", "bash_command"),
        # ... more commands
    ]
    
    self.create_command_grid(layout, commands, "🔥 CATEGORY")
    self.tab_widget.addTab(tab, "🔥 My Category")
```

**Step 2**: Add color coding in `add_single_command`

```python
colors = {
    # ... existing colors
    "🔥 CATEGORY": QtGui.QColor(255, 200, 150),
}
```

#### 2. Extend LLM Prompts

Edit `create_enhanced_analysis_prompt` method:

```python
prompt = f"""
Enhanced context:
- New field: {new_context_data}

{existing_prompt_content}
"""
```

#### 3. Add New Project Type Detection

In `detect_project_type` method:

```python
def detect_project_type(self, task):
    task_lower = task.lower()
    
    # Add new detection
    if any(word in task_lower for word in ['django', 'flask']):
        return 'python_web'
    
    # ... existing detections
```

### Testing

#### Unit Tests
```bash
# Install pytest
pip install pytest pytest-qt

# Run tests
pytest tests/
```

#### Manual Testing Checklist
- [ ] Command generation for each project type
- [ ] Error handling and debug window
- [ ] System operations execution
- [ ] UI responsiveness
- [ ] LLM service integration
- [ ] Configuration loading

### Contributing Guidelines

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/new-feature`
3. **Make changes** with clear commit messages
4. **Test thoroughly**
5. **Submit pull request** with description

### Code Style

Follow PEP 8 guidelines:
```bash
# Install formatters
pip install black isort

# Format code
black src/
isort src/
```

---

## 📝 Examples

### Example 1: Create Flutter App

**Input**:
```
Create a Flutter music player app with playlist support
```

**Generated Commands**:
```bash
mkdir -p ~/Projects
cd ~/Projects
flutter create music_player_app
cd music_player_app
flutter pub add audioplayers provider
mkdir -p lib/screens lib/widgets lib/models lib/services
flutter pub get
code .
```

### Example 2: Setup React Development

**Input**:
```
Setup React development environment with TypeScript
```

**Generated Commands**:
```bash
sudo apt update
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs
npm install -g typescript
npm install -g create-react-app
node -v
npm -v
tsc -v
```

### Example 3: Debug Command Failure

**Failed Command**:
```bash
flutter create my_app
```

**Error**: "bash: flutter: command not found"

**AI Generated Solutions**:

**SOLUTION_1: Install Flutter via Snap**
```bash
sudo apt update
sudo snap install flutter --classic
flutter doctor
```

**SOLUTION_2: Manual Flutter Installation**
```bash
cd ~/
git clone https://github.com/flutter/flutter.git -b stable
echo 'export PATH="$PATH:$HOME/flutter/bin"' >> ~/.bashrc
source ~/.bashrc
flutter doctor
```

**SOLUTION_3: Check PATH**
```bash
echo $PATH
which flutter
export PATH="$PATH:/snap/bin"
```

---

## 🔐 Security Considerations

### Command Execution Safety

1. **Review before execution**: Always review generated commands
2. **Avoid sudo in automation**: Be cautious with privileged commands
3. **Validate user input**: Sanitize paths and command arguments
4. **Sandboxing**: Consider running in isolated environment

### Network Security

```python
# Use HTTPS for production
SERVICE = "https://secure-llm-service.example.com"

# Add authentication
headers = {
    "Authorization": f"Bearer {os.getenv('LLM_API_KEY')}"
}
```

### Data Privacy

- Commands and errors are sent to LLM service
- Ensure LLM service is trusted or self-hosted
- Review privacy policy of external LLM providers
- Consider local LLM for sensitive projects

---

## 📄 License

This project is licensed under the MIT License.

## 🤝 Support

- **Issues**: Report bugs on GitHub Issues
- **Discussions**: Join our community forum
- **Email**: support@example.com
- **Documentation**: https://docs.example.com

## 🙏 Acknowledgments

- PyQt5 framework
- LLM service providers
- Open-source community

---

**Version**: 1.0.0  
**Last Updated**: October 22, 2025  
**Maintainer**: QwenOS Development Team
