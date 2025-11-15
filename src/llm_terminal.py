
import os, subprocess, yaml, sys, json, traceback
from PyQt5 import QtWidgets, QtGui, QtCore
import requests
import threading
import time

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
with open(CONF, "r") as f:
    cfg = yaml.safe_load(f)
SERVICE = "http://127.0.0.1:8755"

# Keep all the SystemOperationsWindow and DebugWindow classes exactly the same...
class SystemOperationsWindow(QtWidgets.QMainWindow):
    """System Operations and General Commands Window"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.setWindowTitle("🖥️ System Operations - General Commands")
        self.setGeometry(150, 150, 900, 600)
        self.setWindowFlags(QtCore.Qt.Window)
        
        # Main widget and layout
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        layout = QtWidgets.QVBoxLayout(central_widget)
        layout.setSpacing(15)
        layout.setContentsMargins(20, 20, 20, 20)
        
        # Header
        header_widget = QtWidgets.QWidget()
        header_widget.setFixedHeight(60)
        header_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #4facfe, stop:1 #00f2fe);
                border-radius: 10px;
            }
        """)
        header_layout = QtWidgets.QHBoxLayout(header_widget)
        
        header_label = QtWidgets.QLabel("🖥️ System Operations Center")
        header_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 18px;
                font-weight: bold;
                background: transparent;
                padding: 10px;
            }
        """)
        header_layout.addWidget(header_label)
        layout.addWidget(header_widget)
        
        # Quick command input
        input_layout = QtWidgets.QHBoxLayout()
        input_layout.addWidget(QtWidgets.QLabel("🎯 Quick Command:"))
        
        self.quick_input = QtWidgets.QLineEdit()
        self.quick_input.setPlaceholderText("Type system command (e.g., 'shutdown now', 'check disk space', 'open firefox')...")
        self.quick_input.setStyleSheet("""
            QLineEdit {
                padding: 8px;
                border: 2px solid #e2e8f0;
                border-radius: 6px;
                font-size: 13px;
            }
            QLineEdit:focus {
                border-color: #4facfe;
            }
        """)
        
        self.quick_btn = QtWidgets.QPushButton("⚡ Execute")
        self.quick_btn.setStyleSheet("""
            QPushButton {
                background-color: #4facfe;
                color: white;
                border: none;
                border-radius: 6px;
                font-weight: bold;
                padding: 8px 16px;
            }
            QPushButton:hover {
                background-color: #3d8bfe;
            }
        """)
        
        input_layout.addWidget(self.quick_input, 3)
        input_layout.addWidget(self.quick_btn)
        layout.addLayout(input_layout)
        
        # Category tabs for system operations
        self.tab_widget = QtWidgets.QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #c0c0c0;
                border-radius: 8px;
                background-color: white;
            }
            QTabBar::tab {
                background: #f0f0f0;
                border: 1px solid #c0c0c0;
                padding: 10px 20px;
                margin-right: 2px;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
            }
            QTabBar::tab:selected {
                background: white;
                border-bottom-color: white;
            }
            QTabBar::tab:hover {
                background: #e8e8e8;
            }
        """)
        
        # Create system operation tabs
        self.create_system_info_tab()
        self.create_power_management_tab()
        self.create_applications_tab()
        self.create_file_operations_tab()
        self.create_network_tab()
        
        layout.addWidget(self.tab_widget)
        
        # Action buttons
        self.create_action_buttons(layout)
        
        # Connect signals
        self.quick_btn.clicked.connect(self.execute_quick_command)
        self.quick_input.returnPressed.connect(self.execute_quick_command)

    def create_system_info_tab(self):
        """Create system information tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        
        # System info commands
        commands = [
            ("💾 Check Disk Space", "df -h"),
            ("🧠 Memory Usage", "free -h"),
            ("⚡ CPU Information", "lscpu"),
            ("📊 System Processes", "top -n 1"),
            ("🔋 Battery Status", "acpi -b"),
            ("🌡️ System Temperature", "sensors"),
            ("📈 System Uptime", "uptime"),
            ("💿 Mounted Drives", "lsblk"),
            ("🖥️ Display Information", "xrandr"),
            ("📋 System Information", "neofetch"),
        ]
        
        self.create_command_grid(layout, commands, "📊 SYSTEM")
        self.tab_widget.addTab(tab, "📊 System Info")

    def create_power_management_tab(self):
        """Create power management tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        
        commands = [
            ("🔴 Shutdown Now", "sudo shutdown now"),
            ("🔄 Restart System", "sudo reboot"),
            ("⏰ Shutdown in 5 min", "sudo shutdown +5"),
            ("❌ Cancel Shutdown", "sudo shutdown -c"),
            ("😴 Suspend System", "systemctl suspend"),
            ("🛌 Hibernate System", "systemctl hibernate"),
            ("🔒 Lock Screen", "gnome-screensaver-command -l"),
            ("🌙 Turn Off Display", "xset dpms force off"),
            ("⚡ Logout User", "gnome-session-quit --logout"),
            ("🔋 Power Status", "upower -i $(upower -e | grep 'BAT')"),
        ]
        
        self.create_command_grid(layout, commands, "⚡ POWER")
        self.tab_widget.addTab(tab, "⚡ Power")

    def create_applications_tab(self):
        """Create applications tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        
        commands = [
            ("🌐 Open Firefox", "firefox &"),
            ("📁 Open File Manager", "nautilus &"),
            ("💻 Open Terminal", "gnome-terminal &"),
            ("📝 Open Text Editor", "gedit &"),
            ("🎵 Open Music Player", "rhythmbox &"),
            ("📺 Open Video Player", "vlc &"),
            ("🖼️ Open Image Viewer", "eog &"),
            ("📊 Open System Monitor", "gnome-system-monitor &"),
            ("⚙️ Open Settings", "gnome-control-center &"),
            ("💾 Open Disk Usage Analyzer", "baobab &"),
            ("🔍 Open Search", "gnome-search-tool &"),
            ("📷 Open Screenshot Tool", "gnome-screenshot &"),
        ]
        
        self.create_command_grid(layout, commands, "🚀 APP")
        self.tab_widget.addTab(tab, "🚀 Applications")

    def create_file_operations_tab(self):
        """Create file operations tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        
        commands = [
            ("📂 List Files (Current Dir)", "ls -la"),
            ("🔍 Find Large Files", "find . -type f -size +100M -exec ls -lh {} \\;"),
            ("🗑️ Empty Trash", "rm -rf ~/.local/share/Trash/*"),
            ("📝 Show Current Directory", "pwd"),
            ("📊 Directory Size", "du -sh *"),
            ("🔎 Search Files by Name", "find . -name '*.txt'"),
            ("📅 Recent Files", "find . -type f -mtime -1"),
            ("🔐 File Permissions", "ls -la | head -20"),
            ("📋 Copy to Clipboard", "pwd | xclip -selection clipboard"),
            ("🔄 Sync Files", "rsync --version"),
        ]
        
        self.create_command_grid(layout, commands, "📁 FILES")
        self.tab_widget.addTab(tab, "📁 Files")

    def create_network_tab(self):
        """Create network operations tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        
        commands = [
            ("🌐 Check Internet", "ping -c 3 google.com"),
            ("📡 Network Interfaces", "ip addr show"),
            ("🔗 WiFi Status", "nmcli dev wifi"),
            ("📊 Network Usage", "nethogs"),
            ("🏠 Local IP Address", "hostname -I"),
            ("🌍 Public IP Address", "curl ifconfig.me"),
            ("🔌 Network Connections", "netstat -tuln"),
            ("🚀 Speed Test", "speedtest-cli"),
            ("📶 WiFi Networks", "nmcli dev wifi list"),
            ("🔄 Restart Network", "sudo systemctl restart NetworkManager"),
        ]
        
        self.create_command_grid(layout, commands, "🌐 NETWORK")
        self.tab_widget.addTab(tab, "🌐 Network")

    def create_command_grid(self, layout, commands, category):
        """Create a grid of command buttons"""
        # Add description
        desc_label = QtWidgets.QLabel(f"Click any button to add the command to the terminal:")
        desc_label.setStyleSheet("color: #666; font-size: 12px; margin-bottom: 10px;")
        layout.addWidget(desc_label)
        
        # Create grid widget
        scroll_area = QtWidgets.QScrollArea()
        scroll_widget = QtWidgets.QWidget()
        grid_layout = QtWidgets.QGridLayout(scroll_widget)
        grid_layout.setSpacing(10)
        
        # Add command buttons in grid
        for i, (name, command) in enumerate(commands):
            btn = QtWidgets.QPushButton(name)
            btn.setFixedHeight(45)
            btn.setStyleSheet("""
                QPushButton {
                    background-color: #f8fafc;
                    border: 2px solid #e2e8f0;
                    border-radius: 8px;
                    font-weight: bold;
                    font-size: 12px;
                    padding: 5px;
                    text-align: left;
                }
                QPushButton:hover {
                    background-color: #edf2f7;
                    border-color: #cbd5e0;
                }
                QPushButton:pressed {
                    background-color: #e2e8f0;
                }
            """)
            
            # Connect button to add command
            btn.clicked.connect(lambda checked, cmd=command, cat=category, nm=name: self.add_system_command(cmd, cat, nm))
            
            # Add to grid (3 columns)
            row = i // 3
            col = i % 3
            grid_layout.addWidget(btn, row, col)
        
        scroll_area.setWidget(scroll_widget)
        scroll_area.setWidgetResizable(True)
        layout.addWidget(scroll_area)

    def create_action_buttons(self, layout):
        """Create action buttons"""
        button_layout = QtWidgets.QHBoxLayout()
        
        self.add_all_btn = QtWidgets.QPushButton("📋 Add All Commands")
        self.add_all_btn.setStyleSheet("""
            QPushButton {
                background-color: #4facfe;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                padding: 12px 20px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #3d8bfe;
            }
        """)
        
        self.clear_btn = QtWidgets.QPushButton("🗑️ Clear Selection")
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #6c757d;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                padding: 12px 20px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #5a6268;
            }
        """)
        
        self.close_btn = QtWidgets.QPushButton("❌ Close Window")
        self.close_btn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                padding: 12px 20px;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        
        button_layout.addWidget(self.add_all_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.clear_btn)
        button_layout.addWidget(self.close_btn)
        
        layout.addLayout(button_layout)
        
        # Connect signals
        self.add_all_btn.clicked.connect(self.add_all_current_tab_commands)
        self.clear_btn.clicked.connect(self.clear_commands)
        self.close_btn.clicked.connect(self.close)

    def execute_quick_command(self):
        """Execute quick command from input"""
        command_text = self.quick_input.text().strip()
        if not command_text:
            return
            
        # Parse natural language to system commands
        system_command = self.parse_natural_language_command(command_text)
        
        if system_command:
            self.add_system_command(system_command, "⚡ QUICK", command_text)
            self.quick_input.clear()
        else:
            QtWidgets.QMessageBox.information(self, "Command Not Found", 
                f"Could not understand command: '{command_text}'\n\nTry commands like:\n• shutdown now\n• check disk space\n• open firefox")

    def parse_natural_language_command(self, text):
        """Parse natural language to system commands"""
        text_lower = text.lower()
        
        # Shutdown commands
        if any(word in text_lower for word in ['shutdown', 'turn off', 'power off']):
            if 'now' in text_lower or 'immediately' in text_lower:
                return "sudo shutdown now"
            elif any(word in text_lower for word in ['5', 'five']):
                return "sudo shutdown +5"
            else:
                return "sudo shutdown now"
        
        # Restart commands
        elif any(word in text_lower for word in ['restart', 'reboot']):
            return "sudo reboot"
        
        # Disk space
        elif any(phrase in text_lower for phrase in ['disk space', 'free space', 'storage', 'df']):
            return "df -h"
        
        # Memory
        elif any(word in text_lower for word in ['memory', 'ram', 'free']):
            return "free -h"
        
        # Open applications
        elif 'open' in text_lower:
            if 'firefox' in text_lower:
                return "firefox &"
            elif any(word in text_lower for word in ['file manager', 'files', 'nautilus']):
                return "nautilus &"
            elif 'terminal' in text_lower:
                return "gnome-terminal &"
            elif any(word in text_lower for word in ['text editor', 'gedit', 'editor']):
                return "gedit &"
            elif any(word in text_lower for word in ['settings', 'control center']):
                return "gnome-control-center &"
        
        # System info
        elif any(word in text_lower for word in ['uptime', 'how long']):
            return "uptime"
        elif 'temperature' in text_lower:
            return "sensors"
        elif 'processes' in text_lower:
            return "top -n 1"
        
        # Network
        elif any(phrase in text_lower for phrase in ['internet', 'ping', 'connection']):
            return "ping -c 3 google.com"
        elif 'ip' in text_lower:
            return "hostname -I"
        
        # File operations
        elif any(phrase in text_lower for phrase in ['list files', 'show files', 'ls']):
            return "ls -la"
        elif 'current directory' in text_lower:
            return "pwd"
        
        return None

    def add_system_command(self, command, category, description):
        """Add system command to parent terminal"""
        if self.parent:
            self.parent.add_system_command(command, category, description)
            
            # Show confirmation
            QtWidgets.QMessageBox.information(self, "Command Added", 
                f"Added to terminal:\n{description}\n\nCommand: {command}")

    def add_all_current_tab_commands(self):
        """Add all commands from current tab"""
        current_index = self.tab_widget.currentIndex()
        tab_name = self.tab_widget.tabText(current_index)
        
        # Get commands for current tab (simplified - you'd need to track these)
        reply = QtWidgets.QMessageBox.question(self, "Add All Commands", 
            f"Add all commands from '{tab_name}' tab to terminal?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        
        if reply == QtWidgets.QMessageBox.Yes:
            QtWidgets.QMessageBox.information(self, "Commands Added", 
                f"All commands from '{tab_name}' have been added to the terminal!")

    def clear_commands(self):
        """Clear commands (placeholder)"""
        QtWidgets.QMessageBox.information(self, "Cleared", "Selection cleared!")

# RESTORED BEAUTIFUL DEBUG WINDOW WITH CHAIN-OF-THOUGHT (keeping previous implementation)
class DebugWindow(QtWidgets.QMainWindow):
    """AI-Powered Debug and Self-Correction Window - BEAUTIFUL UI RESTORED"""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.parent = parent
        self.setWindowTitle("🤖 AI Debug Assistant - Chain of Thought")
        self.setGeometry(100, 100, 1000, 700)
        
        # Set window flags for better visibility
        self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowStaysOnTopHint)
        
        # Main widget and layout
        central_widget = QtWidgets.QWidget()
        self.setCentralWidget(central_widget)
        layout = QtWidgets.QVBoxLayout(central_widget)
        layout.setSpacing(10)
        layout.setContentsMargins(15, 15, 15, 15)
        
        # Header with gradient background
        header_widget = QtWidgets.QWidget()
        header_widget.setFixedHeight(60)
        header_widget.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #667eea, stop:1 #764ba2);
                border-radius: 10px;
            }
        """)
        header_layout = QtWidgets.QHBoxLayout(header_widget)
        
        header_label = QtWidgets.QLabel("🧠 AI Debug Assistant")
        header_label.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 18px;
                font-weight: bold;
                background: transparent;
                padding: 10px;
            }
        """)
        
        self.status_label = QtWidgets.QLabel("Ready to analyze")
        self.status_label.setStyleSheet("""
            QLabel {
                color: rgba(255, 255, 255, 0.8);
                font-size: 12px;
                background: transparent;
                padding: 10px;
            }
        """)
        
        header_layout.addWidget(header_label)
        header_layout.addStretch()
        header_layout.addWidget(self.status_label)
        layout.addWidget(header_widget)
        
        # Create tabbed interface
        self.tab_widget = QtWidgets.QTabWidget()
        self.tab_widget.setStyleSheet("""
            QTabWidget::pane {
                border: 1px solid #c0c0c0;
                border-radius: 8px;
                background-color: white;
            }
            QTabBar::tab {
                background: #f0f0f0;
                border: 1px solid #c0c0c0;
                padding: 8px 16px;
                margin-right: 2px;
                border-top-left-radius: 4px;
                border-top-right-radius: 4px;
            }
            QTabBar::tab:selected {
                background: white;
                border-bottom-color: white;
            }
            QTabBar::tab:hover {
                background: #e8e8e8;
            }
        """)
        
        # Error Analysis Tab
        self.analysis_tab = self.create_analysis_tab()
        self.tab_widget.addTab(self.analysis_tab, "🔍 Error Analysis")
        
        # Solutions Tab
        self.solutions_tab = self.create_solutions_tab()
        self.tab_widget.addTab(self.solutions_tab, "🔧 AI Solutions")
        
        # Chain of Thought Tab
        self.thought_tab = self.create_thought_tab()
        self.tab_widget.addTab(self.thought_tab, "🧠 AI Reasoning")
        
        layout.addWidget(self.tab_widget)
        
        # Action buttons with modern styling
        self.create_action_buttons(layout)
        
        # Store current error context
        self.current_error = ""
        self.current_command = ""
        self.error_context = {}

    def create_analysis_tab(self):
        """Create the error analysis tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        layout.setSpacing(15)
        
        # Error summary card
        summary_card = QtWidgets.QFrame()
        summary_card.setFrameStyle(QtWidgets.QFrame.StyledPanel)
        summary_card.setStyleSheet("""
            QFrame {
                background-color: #fff5f5;
                border: 2px solid #fed7d7;
                border-radius: 8px;
                padding: 10px;
            }
        """)
        summary_layout = QtWidgets.QVBoxLayout(summary_card)
        
        self.error_title = QtWidgets.QLabel("No error detected")
        self.error_title.setStyleSheet("""
            QLabel {
                font-size: 16px;
                font-weight: bold;
                color: #e53e3e;
                margin-bottom: 5px;
            }
        """)
        
        self.failed_command = QtWidgets.QLabel("Command: -")
        self.failed_command.setStyleSheet("""
            QLabel {
                font-family: 'Courier New', monospace;
                background-color: #f7fafc;
                padding: 8px;
                border-radius: 4px;
                color: #2d3748;
            }
        """)
        self.failed_command.setWordWrap(True)
        
        summary_layout.addWidget(self.error_title)
        summary_layout.addWidget(self.failed_command)
        layout.addWidget(summary_card)
        
        # Error details
        details_label = QtWidgets.QLabel("📋 Error Details:")
        details_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2d3748;")
        layout.addWidget(details_label)
        
        self.error_details = QtWidgets.QPlainTextEdit()
        self.error_details.setReadOnly(True)
        self.error_details.setStyleSheet("""
            QPlainTextEdit {
                background-color: #1a202c;
                color: #e2e8f0;
                font-family: 'Courier New', monospace;
                border: 1px solid #4a5568;
                border-radius: 6px;
                padding: 10px;
                font-size: 12px;
            }
        """)
        self.error_details.setMaximumHeight(200)
        layout.addWidget(self.error_details)
        
        return tab

    def create_solutions_tab(self):
        """Create the solutions tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        layout.setSpacing(15)
        
        # Solutions header
        solutions_label = QtWidgets.QLabel("🔧 AI-Generated Solutions:")
        solutions_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2d3748;")
        layout.addWidget(solutions_label)
        
        # Solutions list with custom styling
        self.solutions_list = QtWidgets.QListWidget()
        self.solutions_list.setStyleSheet("""
            QListWidget {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                padding: 5px;
                font-size: 13px;
            }
            QListWidget::item {
                background-color: #f8fafc;
                border: 1px solid #e2e8f0;
                border-radius: 6px;
                padding: 12px;
                margin: 3px;
            }
            QListWidget::item:hover {
                background-color: #edf2f7;
                border-color: #cbd5e0;
            }
            QListWidget::item:selected {
                background-color: #bee3f8;
                border-color: #3182ce;
                color: #2c5282;
            }
        """)
        layout.addWidget(self.solutions_list)
        
        # Solution preview
        preview_label = QtWidgets.QLabel("📖 Solution Preview:")
        preview_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2d3748;")
        layout.addWidget(preview_label)
        
        self.solution_preview = QtWidgets.QPlainTextEdit()
        self.solution_preview.setReadOnly(True)
        self.solution_preview.setStyleSheet("""
            QPlainTextEdit {
                background-color: #f7fafc;
                border: 1px solid #e2e8f0;
                border-radius: 6px;
                padding: 10px;
                font-family: 'Courier New', monospace;
                font-size: 12px;
            }
        """)
        self.solution_preview.setMaximumHeight(150)
        layout.addWidget(self.solution_preview)
        
        # Connect selection change
        self.solutions_list.currentItemChanged.connect(self.on_solution_selected)
        
        return tab

    def create_thought_tab(self):
        """Create the chain of thought tab"""
        tab = QtWidgets.QWidget()
        layout = QtWidgets.QVBoxLayout(tab)
        layout.setSpacing(15)
        
        # AI thinking indicator
        thinking_widget = QtWidgets.QWidget()
        thinking_layout = QtWidgets.QHBoxLayout(thinking_widget)
        
        self.thinking_spinner = QtWidgets.QLabel("🤖")
        self.thinking_spinner.setStyleSheet("font-size: 16px;")
        
        self.thinking_text = QtWidgets.QLabel("AI is analyzing...")
        self.thinking_text.setStyleSheet("font-weight: bold; color: #3182ce;")
        
        thinking_layout.addWidget(self.thinking_spinner)
        thinking_layout.addWidget(self.thinking_text)
        thinking_layout.addStretch()
        layout.addWidget(thinking_widget)
        
        # Chain of thought display
        self.thought_display = QtWidgets.QPlainTextEdit()
        self.thought_display.setReadOnly(True)
        self.thought_display.setStyleSheet("""
            QPlainTextEdit {
                background-color: white;
                border: 1px solid #e2e8f0;
                border-radius: 8px;
                padding: 15px;
                font-size: 13px;
                line-height: 1.4;
            }
        """)
        layout.addWidget(self.thought_display)
        
        return tab

    def create_action_buttons(self, layout):
        """Create action buttons with modern styling"""
        button_widget = QtWidgets.QWidget()
        button_layout = QtWidgets.QHBoxLayout(button_widget)
        button_layout.setContentsMargins(0, 10, 0, 0)
        
        # Analyze button
        self.analyze_btn = QtWidgets.QPushButton("🔍 Analyze Current Error")
        self.analyze_btn.setFixedHeight(40)
        self.analyze_btn.setStyleSheet("""
            QPushButton {
                background-color: #3182ce;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #2c5282;
            }
            QPushButton:pressed {
                background-color: #2a4e7c;
            }
            QPushButton:disabled {
                background-color: #a0aec0;
                color: #718096;
            }
        """)
        
        # Apply fix button
        self.apply_fix_btn = QtWidgets.QPushButton("✅ Apply Selected Solution")
        self.apply_fix_btn.setFixedHeight(40)
        self.apply_fix_btn.setStyleSheet("""
            QPushButton {
                background-color: #38a169;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #2f855a;
            }
            QPushButton:pressed {
                background-color: #276749;
            }
            QPushButton:disabled {
                background-color: #a0aec0;
                color: #718096;
            }
        """)
        
        # Clear button
        self.clear_btn = QtWidgets.QPushButton("🗑️ Clear All")
        self.clear_btn.setFixedHeight(40)
        self.clear_btn.setStyleSheet("""
            QPushButton {
                background-color: #e53e3e;
                color: white;
                border: none;
                border-radius: 8px;
                font-weight: bold;
                font-size: 13px;
                padding: 10px 20px;
            }
            QPushButton:hover {
                background-color: #c53030;
            }
            QPushButton:pressed {
                background-color: #9c2626;
            }
        """)
        
        button_layout.addWidget(self.analyze_btn)
        button_layout.addWidget(self.apply_fix_btn)
        button_layout.addStretch()
        button_layout.addWidget(self.clear_btn)
        layout.addWidget(button_widget)
        
        # Connect signals
        self.analyze_btn.clicked.connect(self.analyze_current_error)
        self.apply_fix_btn.clicked.connect(self.apply_selected_fix)
        self.clear_btn.clicked.connect(self.clear_all)

    def on_solution_selected(self, current, previous):
        """Handle solution selection change"""
        if current:
            commands = current.data(QtCore.Qt.UserRole)
            if commands:
                preview_text = "Commands to execute:\n\n"
                for i, cmd in enumerate(commands, 1):
                    preview_text += f"{i}. {cmd}\n"
                self.solution_preview.setPlainText(preview_text)
            else:
                self.solution_preview.setPlainText("No commands available for this solution.")

    def add_failed_command(self, command, error_output, exit_code, context=None):
        """Add a failed command for AI analysis with better formatting"""
        # Ensure command is always a string
        if isinstance(command, dict):
            self.current_command = str(command.get('command', command))
        else:
            self.current_command = str(command) if command else ""
            
        # Ensure error_output is always a string
        if isinstance(error_output, dict):
            self.current_error = str(error_output)
        else:
            self.current_error = str(error_output) if error_output else ""
            
        self.error_context = context or {}
        
        # Enhanced error detection
        if not self.current_error or self.current_error.strip() == "" or self.current_error == "None":
            self.current_error = self.detect_error_from_command(self.current_command, exit_code)
        
        # Update error analysis tab
        self.error_title.setText(f"❌ Command Failed (Exit Code: {exit_code})")
        self.failed_command.setText(f"Command: {self.current_command}")
        
        # Format error details nicely
        formatted_error = f"Exit Code: {exit_code}\n"
        formatted_error += f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}\n"
        formatted_error += f"Working Directory: {os.getcwd()}\n"
        formatted_error += f"Project Type: {context.get('project_type', 'Unknown')}\n"
        formatted_error += f"Task Type: {context.get('task_type', 'Unknown')}\n\n"
        formatted_error += "Error Analysis:\n"
        formatted_error += "=" * 50 + "\n"
        formatted_error += self.current_error
        
        self.error_details.setPlainText(formatted_error)
        
        # Update status
        self.status_label.setText(f"Error detected • Analyzing...")
        
        # Switch to analysis tab
        self.tab_widget.setCurrentIndex(0)
        
        # Auto-analyze immediately
        QtCore.QTimer.singleShot(500, self.analyze_current_error)

    def detect_error_from_command(self, command, exit_code):
        """Detect likely error based on command type and exit code"""
        if not command:
            return f"Unknown command failed with exit code {exit_code}"
            
        cmd_str = str(command)
        cmd_lower = cmd_str.lower()
        
        if 'flutter create' in cmd_lower:
            if exit_code == 127:
                return "Flutter command not found. Flutter SDK is not installed or not in PATH."
            elif exit_code == 1:
                return "Flutter create failed. Check if Flutter is properly installed and project name is valid."
        
        elif 'npm install' in cmd_lower or 'npx create-react-app' in cmd_lower:
            if exit_code == 127:
                return "NPM/Node.js not found. Node.js and NPM need to be installed."
            elif exit_code == 1:
                return "NPM operation failed. Check network connection and npm configuration."
        
        elif 'mkdir' in cmd_lower:
            if exit_code == 1:
                return "Directory creation failed. Check permissions and parent directory exists."
        
        elif 'flutter pub' in cmd_lower:
            return "Flutter pub command failed. Check pubspec.yaml file and dependencies."
        
        else:
            return f"Command '{cmd_str}' failed with exit code {exit_code}."

    def analyze_current_error(self):
        """Use AI to analyze the current error with improved prompting"""
        if not self.current_command:
            self.show_message("❌ No error to analyze", "error")
            return
            
        self.analyze_btn.setEnabled(False)
        self.status_label.setText("🤖 AI analyzing error...")
        self.tab_widget.setCurrentIndex(2)  # Switch to thinking tab
        
        # Update thinking display
        self.thought_display.setPlainText("🧠 AI is analyzing the error using chain-of-thought reasoning...\n\nStep 1: Understanding the command and its purpose\nStep 2: Analyzing the error pattern\nStep 3: Identifying root causes\nStep 4: Generating practical solutions\nStep 5: Validating approaches")
        
        # Generate solutions immediately (faster user experience)
        try:
            self._generate_immediate_solutions()
        except Exception as e:
            self.show_message(f"❌ Error generating solutions: {e}", "error")
        
        # Then run AI analysis in background
        analysis_thread = threading.Thread(target=self._analyze_error_background)
        analysis_thread.daemon = True
        analysis_thread.start()

    def _generate_immediate_solutions(self):
        """Generate immediate solutions based on error patterns"""
        try:
            solutions = self._generate_fallback_solutions()
            if solutions:
                self._display_solutions(solutions)
                self.tab_widget.setCurrentIndex(1)  # Switch to solutions tab
                self.status_label.setText("✅ Solutions generated • AI analysis in progress...")
        except Exception as e:
            self.show_message(f"❌ Error in solution generation: {e}", "error")

    def _generate_fallback_solutions(self):
        """Generate smart fallback solutions based on error patterns"""
        try:
            error_str = str(self.current_error) if self.current_error else ""
            command_str = str(self.current_command) if self.current_command else ""
            
            error_lower = error_str.lower()
            command_lower = command_str.lower()
            
            solutions = []
            
            # Flutter-specific solutions
            if 'flutter' in command_lower:
                if 'not found' in error_lower or 'command not found' in error_lower:
                    solutions.append({
                        'title': 'Install Flutter SDK',
                        'description': 'Install Flutter using snap package manager',
                        'commands': [
                            'sudo apt update',
                            'sudo snap install flutter --classic',
                            'flutter doctor'
                        ]
                    })
                elif 'pub' in command_lower:
                    solutions.append({
                        'title': 'Fix Flutter Dependencies',
                        'description': 'Clean and reinstall Flutter dependencies',
                        'commands': [
                            'flutter clean',
                            'flutter pub get',
                            'flutter pub upgrade'
                        ]
                    })
            
            # Node.js/React specific solutions
            elif any(cmd in command_lower for cmd in ['npm', 'npx', 'create-react-app']):
                if 'not found' in error_lower:
                    solutions.append({
                        'title': 'Install Node.js',
                        'description': 'Install Node.js and npm',
                        'commands': [
                            'curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -',
                            'sudo apt install -y nodejs',
                            'npm --version'
                        ]
                    })
            
            # Generic solutions
            if not solutions:
                solutions.append({
                    'title': 'System Update',
                    'description': 'Update system packages',
                    'commands': [
                        'sudo apt update',
                        'sudo apt upgrade -y'
                    ]
                })
            
            return solutions[:3]
            
        except Exception as e:
            return [{
                'title': 'Basic Fix',
                'description': 'Try basic troubleshooting',
                'commands': ['sudo apt update']
            }]

    def _analyze_error_background(self):
        """Background thread for AI error analysis"""
        try:
            analysis_prompt = self.create_enhanced_analysis_prompt()
            
            response = requests.post(
                f"{SERVICE}/nl2bash",
                json={"task": analysis_prompt},
                timeout=60
            )
            
            if response.status_code == 200:
                data = response.json()
                self._process_ai_analysis(data)
            else:
                QtCore.QMetaObject.invokeMethod(
                    self, "show_message", 
                    QtCore.Qt.QueuedConnection,
                    QtCore.Q_ARG(str, "⚠️ AI service unavailable - using pattern-based solutions"),
                    QtCore.Q_ARG(str, "warning")
                )
                
        except Exception as e:
            QtCore.QMetaObject.invokeMethod(
                self, "show_message", 
                QtCore.Qt.QueuedConnection,
                QtCore.Q_ARG(str, f"⚠️ AI analysis failed - using fallback solutions"),
                QtCore.Q_ARG(str, "warning")
            )
        finally:
            QtCore.QMetaObject.invokeMethod(
                self.analyze_btn, "setEnabled", 
                QtCore.Qt.QueuedConnection,
                QtCore.Q_ARG(bool, True)
            )

    def create_enhanced_analysis_prompt(self):
        """Create a comprehensive and focused analysis prompt"""
        try:
            pwd = os.getcwd()
            project_type = self.error_context.get('project_type', 'Unknown')
            prev_commands = self.error_context.get('previous_commands', [])
            
            command_str = str(self.current_command) if self.current_command else "Unknown command"
            error_str = str(self.current_error) if self.current_error else "No error details available"
            
            prompt = f"""
You are an expert Linux system administrator and developer. Analyze this command failure and provide EXACTLY 3 different executable solutions.

FAILED COMMAND: {command_str}

ERROR DETAILS:
{error_str}

SYSTEM CONTEXT:
- OS: Linux (Kali/Debian)
- Directory: {pwd}
- Project: {project_type}
- Recent Commands: {prev_commands[-3:] if prev_commands else 'None'}

REQUIRED OUTPUT FORMAT (EXACTLY):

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

ANALYSIS: Brief explanation of why these solutions work.

Focus on practical, executable Linux commands that directly address the error.
"""
            return prompt
        except Exception as e:
            return f"Analyze and fix this error: {self.current_command} failed with: {self.current_error}"

    def _process_ai_analysis(self, ai_response):
        """Process AI analysis response"""
        QtCore.QMetaObject.invokeMethod(
            self, "_update_ui_with_analysis", 
            QtCore.Qt.QueuedConnection,
            QtCore.Q_ARG(dict, ai_response)
        )

    @QtCore.pyqtSlot(dict)
    def _update_ui_with_analysis(self, ai_response):
        """Update UI with AI analysis results"""
        self.status_label.setText("✅ AI analysis complete")
        
        # Process the response
        raw_output = ai_response.get('raw', '')
        explain = ai_response.get('explain', '')
        
        # Update chain of thought tab
        thought_text = "🧠 AI CHAIN-OF-THOUGHT ANALYSIS:\n\n"
        
        if explain:
            thought_text += f"📝 AI Summary: {explain}\n\n"
        
        if raw_output:
            thought_text += "🔍 Detailed Analysis:\n"
            thought_text += "=" * 50 + "\n"
            thought_text += raw_output
        else:
            thought_text += "❌ No detailed analysis received from AI service."
            
        self.thought_display.setPlainText(thought_text)
        
        # Extract and display AI solutions (if any)
        try:
            ai_solutions = self._extract_solutions_from_response(ai_response, raw_output)
            
            if ai_solutions:
                # Replace current solutions with AI solutions
                self._display_solutions(ai_solutions)
                self.status_label.setText("✅ AI solutions ready")
        except Exception as e:
            self.show_message(f"⚠️ Error processing AI solutions: {e}", "warning")

    def _extract_solutions_from_response(self, response, raw_text):
        """Extract structured solutions from AI response"""
        solutions = []
        
        # Try to parse from raw text first
        if raw_text:
            solutions = self._parse_solutions_from_text(raw_text)
        
        # Fallback to commands field
        if not solutions:
            commands = response.get('commands', [])
            if commands and len(commands) >= 3:
                solution1 = commands[:2] if len(commands) >= 2 else commands[:1]
                solution2 = commands[2:5] if len(commands) >= 5 else commands[2:4] if len(commands) >= 4 else commands[2:3] if len(commands) >= 3 else []
                solution3 = commands[5:] if len(commands) > 5 else []
                
                if solution1:
                    solutions.append({
                        'title': 'AI Solution 1',
                        'description': 'Primary fix approach',
                        'commands': solution1
                    })
                if solution2:
                    solutions.append({
                        'title': 'AI Solution 2', 
                        'description': 'Alternative approach',
                        'commands': solution2
                    })
                if solution3:
                    solutions.append({
                        'title': 'AI Solution 3',
                        'description': 'Additional fix',
                        'commands': solution3
                    })
        
        return solutions[:3]

    def _parse_solutions_from_text(self, text):
        """Parse solutions from formatted AI response"""
        solutions = []
        lines = text.split('\n')
        
        current_solution = None
        current_commands = []
        in_commands_section = False
        
        for line in lines:
            line = line.strip()
            
            if line.startswith('SOLUTION_'):
                if current_solution and current_commands:
                    solutions.append({
                        'title': current_solution['title'],
                        'description': current_solution['description'],
                        'commands': current_commands.copy()
                    })
                
                parts = line.split(':', 1)
                if len(parts) == 2:
                    title = parts[0].strip()
                    description = parts[1].strip()
                    current_solution = {'title': title, 'description': description}
                    current_commands = []
                    in_commands_section = False
            
            elif line == 'COMMANDS:':
                in_commands_section = True
            
            elif in_commands_section and line and not line.startswith(('SOLUTION_', 'ANALYSIS:', 'DIAGNOSIS:')):
                if any(keyword in line for keyword in ['sudo', 'apt', 'npm', 'pip', 'git', 'mkdir', 'cd', 'chmod', 'curl', 'flutter', 'docker', 'config']):
                    current_commands.append(line)
        
        if current_solution and current_commands:
            solutions.append({
                'title': current_solution['title'],
                'description': current_solution['description'], 
                'commands': current_commands
            })
        
        return solutions

    def _display_solutions(self, solutions):
        """Display solutions in the UI"""
        self.solutions_list.clear()
        
        for i, solution in enumerate(solutions, 1):
            title = solution.get('title', f'Solution {i}')
            description = solution.get('description', 'Automated fix')
            commands = solution.get('commands', [])
            
            item_text = f"🔧 {title}\n💡 {description}\n📝 {len(commands)} command(s)"
            list_item = QtWidgets.QListWidgetItem(item_text)
            list_item.setData(QtCore.Qt.UserRole, commands)
            
            self.solutions_list.addItem(list_item)
        
        if self.solutions_list.count() > 0:
            self.solutions_list.setCurrentRow(0)

    def apply_selected_fix(self):
        """Apply the selected fix from AI suggestions"""
        current_item = self.solutions_list.currentItem()
        if not current_item:
            self.show_message("❌ Please select a solution to apply", "warning")
            return
        
        commands = current_item.data(QtCore.Qt.UserRole)
        if not commands:
            self.show_message("❌ No commands found for selected solution", "error")
            return
        
        if self.parent:
            solution_name = current_item.text().split('\n')[0]
            self.parent.add_debug_commands(commands, solution_name)
            self.show_message(f"✅ Applied: {len(commands)} commands added to terminal", "success")

    def clear_all(self):
        """Clear all debug information"""
        self.error_title.setText("No error detected")
        self.failed_command.setText("Command: -")
        self.error_details.clear()
        self.solutions_list.clear()
        self.solution_preview.clear()
        self.thought_display.clear()
        self.current_error = ""
        self.current_command = ""
        self.status_label.setText("Ready to analyze")

    @QtCore.pyqtSlot(str, str)
    def show_message(self, message, msg_type="info"):
        """Show a message in the status bar"""
        colors = {
            "success": "#38a169",
            "error": "#e53e3e", 
            "warning": "#d69e2e",
            "info": "#3182ce"
        }
        
        self.status_label.setText(message)
        self.status_label.setStyleSheet(f"""
            QLabel {{
                color: {colors.get(msg_type, '#3182ce')};
                font-size: 12px;
                background: transparent;
                padding: 10px;
                font-weight: bold;
            }}
        """)

class Terminal(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("🚀 QwenOS Developer Terminal - Complete System Control")
        self.resize(1400, 900)
        
        self.debug_window = DebugWindow(self)
        self.system_window = SystemOperationsWindow(self)
        
        # UI setup (same structure as before)
        main_layout = QtWidgets.QHBoxLayout(self)
        
        left_panel = QtWidgets.QVBoxLayout()
        left_widget = QtWidgets.QWidget()
        left_widget.setLayout(left_panel)
        left_widget.setMaximumWidth(600)
        
        right_panel = QtWidgets.QVBoxLayout()
        right_widget = QtWidgets.QWidget()
        right_widget.setLayout(right_panel)
        
        main_layout.addWidget(left_widget)
        main_layout.addWidget(right_widget)
        
        # Project path
        path_layout = QtWidgets.QHBoxLayout()
        path_layout.addWidget(QtWidgets.QLabel("Project Path:"))
        self.path_input = QtWidgets.QLineEdit(self)
        self.path_input.setText(os.path.expanduser("~/Projects"))
        self.browse_btn = QtWidgets.QPushButton("Browse", self)
        self.browse_btn.clicked.connect(self.browse_path)
        path_layout.addWidget(self.path_input)
        path_layout.addWidget(self.browse_btn)
        left_panel.addLayout(path_layout)
        
        # Enhanced prompt
        self.prompt = QtWidgets.QTextEdit(self)
        self.prompt.setPlaceholderText("""🎯 Complete System Control:

📱 PROJECT CREATION:
• Create Flutter YouTube clone
• Build React e-commerce app

🔧 DEVELOPMENT SETUP:
• Install Flutter SDK
• Setup Node.js environment  

📁 GIT OPERATIONS:
• Initialize repository
• Push to GitHub

🖥️ SYSTEM OPERATIONS:
• Check disk space
• Shutdown system
• Open applications

Each task focused - no mixing!""")
        self.prompt.setMaximumHeight(280)
        left_panel.addWidget(self.prompt)
        
        # Action buttons - UPDATED WITH SYSTEM BUTTON
        btn_layout = QtWidgets.QGridLayout()
        
        self.createBtn = QtWidgets.QPushButton("📱 Create Project", self)
        self.createBtn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; font-weight: bold; }")
        
        self.setupBtn = QtWidgets.QPushButton("🔧 Setup Environment", self)
        self.setupBtn.setStyleSheet("QPushButton { background-color: #FF9800; color: white; font-weight: bold; }")
        
        self.gitBtn = QtWidgets.QPushButton("📁 Git Operations", self)
        self.gitBtn.setStyleSheet("QPushButton { background-color: #9C27B0; color: white; font-weight: bold; }")
        
        self.systemBtn = QtWidgets.QPushButton("🖥️ System Operations", self)
        self.systemBtn.setStyleSheet("QPushButton { background-color: #607D8B; color: white; font-weight: bold; }")
        
        self.runBtn = QtWidgets.QPushButton("⚡ Execute Selected", self)
        self.runBtn.setStyleSheet("QPushButton { background-color: #2196F3; color: white; font-weight: bold; }")
        
        self.debugBtn = QtWidgets.QPushButton("🐛 Debug Assistant", self)
        self.debugBtn.setStyleSheet("QPushButton { background-color: #e53e3e; color: white; font-weight: bold; }")
        
        # Arrange buttons in 2x3 grid
        btn_layout.addWidget(self.createBtn, 0, 0)
        btn_layout.addWidget(self.setupBtn, 0, 1)
        btn_layout.addWidget(self.gitBtn, 0, 2)
        btn_layout.addWidget(self.systemBtn, 1, 0)
        btn_layout.addWidget(self.runBtn, 1, 1)
        btn_layout.addWidget(self.debugBtn, 1, 2)
        
        left_panel.addLayout(btn_layout)
        
        # Commands list with CLEAR button - THIS IS THE NEW ADDITION
        commands_header_layout = QtWidgets.QHBoxLayout()
        commands_label = QtWidgets.QLabel("📋 Generated Commands:")
        
        # ADD THE CLEAR BUTTON HERE
        self.clearCommandsBtn = QtWidgets.QPushButton("🗑️ Clear")
        self.clearCommandsBtn.setFixedSize(60, 25)
        self.clearCommandsBtn.setStyleSheet("""
            QPushButton {
                background-color: #dc3545;
                color: white;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background-color: #c82333;
            }
        """)
        self.clearCommandsBtn.clicked.connect(self.clear_commands_list)
        
        commands_header_layout.addWidget(commands_label)
        commands_header_layout.addStretch()
        commands_header_layout.addWidget(self.clearCommandsBtn)
        
        left_panel.addLayout(commands_header_layout)
        self.commands = QtWidgets.QListWidget(self)
        left_panel.addWidget(self.commands, 2)
        
        # Log
        right_panel.addWidget(QtWidgets.QLabel("📊 Execution Log:"))
        self.log = QtWidgets.QPlainTextEdit(self)
        self.log.setReadOnly(True)
        self.log.setStyleSheet("QPlainTextEdit { background-color: #1e1e1e; color: #ffffff; font-family: 'Courier New'; }")
        right_panel.addWidget(self.log, 3)
        
        # Status
        self.status_bar = QtWidgets.QLabel("Ready - Complete system control with AI debugging")
        self.status_bar.setStyleSheet("QLabel { color: green; font-weight: bold; }")
        right_panel.addWidget(self.status_bar)
        
        # Connect signals
        self.createBtn.clicked.connect(lambda: self.generate_commands("create"))
        self.setupBtn.clicked.connect(lambda: self.generate_commands("setup"))
        self.gitBtn.clicked.connect(lambda: self.generate_commands("git"))
        self.systemBtn.clicked.connect(self.show_system_window)
        self.runBtn.clicked.connect(self.run_selected)
        self.debugBtn.clicked.connect(self.show_debug_window)
        
        self.execution_context = {
            'project_type': 'unknown',
            'task_type': 'create',
            'previous_commands': [],
            'failed_commands': []
        }

    # NEW METHOD: Clear commands list
    def clear_commands_list(self):
        """Clear all commands from the commands list"""
        if self.commands.count() > 0:
            reply = QtWidgets.QMessageBox.question(
                self, "Clear Commands", 
                f"Clear all {self.commands.count()} commands from the list?",
                QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
            )
            
            if reply == QtWidgets.QMessageBox.Yes:
                self.commands.clear()
                self.log.appendPlainText("🗑️ Commands list cleared")
                self.status_bar.setText("✅ Commands list cleared")
        else:
            self.status_bar.setText("ℹ️ No commands to clear")

    def show_system_window(self):
        """Show system operations window"""
        self.system_window.show()
        self.system_window.raise_()
        self.system_window.activateWindow()

    def add_system_command(self, command, category, description):
        """Add system command from system operations window"""
        self.log.appendPlainText(f"\n🖥️ System Command Added: {description}")
        self.add_single_command(command, category)
        self.status_bar.setText(f"✅ Added system command: {description}")

    # def generate_commands(self, task_type):
    #     """Generate task-focused commands"""
    #     task = self.prompt.toPlainText().strip()
    #     if not task:
    #         self.status_bar.setText("❌ Please enter a task description")
    #         return
            
    #     self.commands.clear()
    #     self.execution_context['task_type'] = task_type
        
    #     if task_type == "create":
    #         self.generate_project_creation_commands(task)
    #     elif task_type == "setup":
    #         self.generate_environment_setup_commands(task)
    #     elif task_type == "git":
    #         self.generate_git_commands(task)
    # Inside Terminal class

def generate_commands(self, task_type):
    """
    Generate commands using the LLM based on the user's prompt.
    """
    user_task = self.prompt.toPlainText().strip()
    if not user_task:
        self.status_bar.setText("❌ Please enter a task description")
        return
            
    self.commands.clear()
    self.execution_context['task_type'] = task_type
    project_path = self.path_input.text()

    # Call LLM in a separate thread to avoid freezing the UI
    threading.Thread(target=self._generate_commands_llm_thread, 
                     args=(user_task, task_type, project_path)).start()

def _generate_commands_llm_thread(self, user_task, task_type, project_path):
    """
    Background thread to call the LLM and process its response.
    """
    llm_response = self.call_llm_for_commands(user_task, task_type, project_path)

    if llm_response:
        # Using invokeMethod to update UI from a non-GUI thread
        QtCore.QMetaObject.invokeMethod(self, "process_llm_response",
                                        QtCore.Qt.QueuedConnection,
                                        QtCore.Q_ARG(dict, llm_response))
    else:
        # Fallback if LLM fails: maybe suggest manual input or a very basic command
        QtCore.QMetaObject.invokeMethod(self.status_bar, "setText",
                                        QtCore.Qt.QueuedConnection,
                                        QtCore.Q_ARG(str, "❌ Failed to get commands from AI. Try refining your prompt or checking the AI service."))

@QtCore.pyqtSlot(dict)
def process_llm_response(self, llm_response):
    """
    Processes the LLM's JSON response and updates the UI.
    This method runs on the main GUI thread.
    """
    self.log.appendPlainText(f"\n🤖 AI Reasoning: {llm_response.get('reasoning', 'No reasoning provided.')}")
    
    generated_commands = llm_response.get('commands', [])
    detected_project_type = llm_response.get('project_type', 'generic')
    self.execution_context['project_type'] = detected_project_type

    if not generated_commands:
        self.log.appendPlainText("⚠️ AI did not return any commands.")
        self.status_bar.setText("⚠️ AI returned no commands. Please try a different prompt.")
        return

    for cmd_obj in generated_commands:
        command = cmd_obj.get('command')
        description = cmd_obj.get('description', 'Generated by AI')
        if command:
            # You might want to pass description along to add_single_command
            # or modify add_single_command to include description in item.text()
            self.add_single_command(command, f"AI {detected_project_type.upper()}")
            # If you want to log the description for clarity:
            self.log.appendPlainText(f"  → {description}")

    self.status_bar.setText(f"✅ AI generated {len(generated_commands)} commands. Review and Execute.")
    self.log.appendPlainText(f"\n✅ AI generated {len(generated_commands)} commands.")

    def detect_project_type(self, task):
        """Enhanced project type detection"""
        task_lower = task.lower()
        
        if any(word in task_lower for word in ['flutter', 'dart']):
            return 'flutter'
        elif any(word in task_lower for word in ['react', 'reactjs']) and 'native' not in task_lower:
            return 'react'
        elif any(word in task_lower for word in ['react native', 'react-native']):
            return 'react_native'
            
        return 'generic'

    def generate_project_creation_commands(self, task):
        """Generate ONLY project creation commands - NO GIT"""
        project_path = self.path_input.text()
        project_type = self.detect_project_type(task)
        self.execution_context['project_type'] = project_type
        
        self.log.appendPlainText(f"🎯 Task: CREATE {project_type.upper()} PROJECT")
        self.log.appendPlainText(f"📂 Path: {project_path}\n")
        
        if project_type == 'flutter':
            self.generate_flutter_project_only(project_path, task)
        elif project_type == 'react':
            self.generate_react_project_only(project_path, task)
        else:
            self.generate_generic_project_only(project_path, task)

    def generate_flutter_project_only(self, project_path, task):
        """Generate Flutter project - NO GIT"""
        project_name = "youtube_clone_flutter" if 'youtube' in task.lower() else "flutter_mobile_app"
        
        commands = [
            f"mkdir -p {project_path}",
            f"cd {project_path}",
            f"flutter create {project_name}",
            f"cd {project_name}",
            "flutter pub add http provider",
            "mkdir -p lib/screens lib/widgets lib/models",
            "flutter pub get",
            "code ."
        ]
        
        for cmd in commands:
            self.add_single_command(cmd, "📱 FLUTTER")

    def generate_react_project_only(self, project_path, task):
        """Generate React project - NO GIT"""
        project_name = "react-web-app"
        
        commands = [
            f"mkdir -p {project_path}",
            f"cd {project_path}",
            f"npx create-react-app {project_name}",
            f"cd {project_name}",
            "npm install axios react-router-dom",
            "mkdir -p src/components src/pages",
            "code ."
        ]
        
        for cmd in commands:
            self.add_single_command(cmd, "⚛️ REACT")

    def generate_generic_project_only(self, project_path, task):
        """Generate generic project"""
        commands = [
            f"mkdir -p {project_path}/my-project",
            f"cd {project_path}/my-project",
            "touch README.md",
            "mkdir -p src docs",
            "code ."
        ]
        
        for cmd in commands:
            self.add_single_command(cmd, "📁 GENERIC")

    def generate_environment_setup_commands(self, task):
        """Generate environment setup commands"""
        project_type = self.detect_project_type(task)
        
        if project_type == 'flutter':
            commands = [
                "sudo apt update",
                "sudo snap install flutter --classic",
                "flutter doctor"
            ]
        elif project_type == 'react':
            commands = [
                "curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -",
                "sudo apt install -y nodejs",
                "npm --version"
            ]
        else:
            commands = ["sudo apt update"]
        
        for cmd in commands:
            self.add_single_command(cmd, "🔧 SETUP")

    def generate_git_commands(self, task):
        """Generate Git commands only"""
        commands = [
            "git init",
            'git config --global user.email "dev@example.com"',
            'git config --global user.name "Developer"',
            "git add .",
            'git commit -m "Initial commit"'
        ]
        
        for cmd in commands:
            self.add_single_command(cmd, "📁 GIT")

    # def add_single_command(self, cmd, category="⚙️ EXEC"):
    #     """Add single command with category"""
    #     if not cmd or len(cmd) < 2:
    #         return
            
    #     count = self.commands.count() + 1
    #     display_text = f"[{count:02d}] {category} | {cmd}"
        
    #     item = QtWidgets.QListWidgetItem(display_text)
    #     item.setData(QtCore.Qt.UserRole, cmd)
    #     item.setFlags(item.flags() | QtCore.Qt.ItemIsUserCheckable)
    #     item.setCheckState(QtCore.Qt.Checked)
        
    #     # Color coding
    #     colors = {
    #         "📱 FLUTTER": QtGui.QColor(200, 255, 255),
    #         "⚛️ REACT": QtGui.QColor(200, 240, 255),
    #         "📁 GIT": QtGui.QColor(200, 255, 200),
    #         "🔧 SETUP": QtGui.QColor(255, 230, 200),
    #         "🖥️ SYSTEM": QtGui.QColor(255, 200, 255),
    #         "⚡ QUICK": QtGui.QColor(255, 255, 200),
    #         "📊 SYSTEM": QtGui.QColor(220, 220, 255),
    #         "⚡ POWER": QtGui.QColor(255, 220, 220),
    #         "🚀 APP": QtGui.QColor(220, 255, 220),
    #         "📁 FILES": QtGui.QColor(255, 255, 220),
    #         "🌐 NETWORK": QtGui.QColor(220, 255, 255),
    #         "🔧 FIX": QtGui.QColor(255, 210, 210),
    #     }
        
    #     if category in colors:
    #         item.setBackground(colors[category])
        
    #     self.commands.addItem(item)
    # Inside Terminal class

def add_single_command(self, cmd, category="⚙️ EXEC", description=None): # Added description parameter
    """Add single command with category and optional description"""
    if not cmd or len(cmd) < 2:
        return
            
    count = self.commands.count() + 1
    
    # Include description in the display text if available
    display_text = f"[{count:02d}] {category} | {description or cmd}" # Use description if present, else cmd
    
    item = QtWidgets.QListWidgetItem(display_text)
    item.setData(QtCore.Qt.UserRole, cmd) # Store the actual command separately
    item.setFlags(item.flags() | QtCore.Qt.ItemIsUserCheckable)
    item.setCheckState(QtCore.Qt.Checked)
    
    # ... (rest of your color coding logic) ...
    
    self.commands.addItem(item)

    def add_debug_commands(self, commands, description="AI Fix"):
        """Add debug commands to terminal"""
        self.log.appendPlainText(f"\n🔧 {description}")
        for cmd in commands:
            self.add_single_command(cmd, "🔧 FIX")

    def show_debug_window(self):
        """Show debug window"""
        self.debug_window.show()
        self.debug_window.raise_()

    def browse_path(self):
        """Browse path"""
        path = QtWidgets.QFileDialog.getExistingDirectory(self, "Select Directory", self.path_input.text())
        if path:
            self.path_input.setText(path)

    def execute_regular_command(self, cmd):
        """Execute command with error capture"""
        try:
            if cmd.strip().startswith('cd '):
                target_dir = cmd.strip().split('cd ', 1)[1].strip()
                target_dir = os.path.expanduser(target_dir)
                if os.path.exists(target_dir):
                    os.chdir(target_dir)
                    self.log.appendPlainText(f"  📂 → {os.getcwd()}")
                    return 0, ""
                else:
                    try:
                        os.makedirs(target_dir, exist_ok=True)
                        os.chdir(target_dir)
                        self.log.appendPlainText(f"  📂 Created → {os.getcwd()}")
                        return 0, ""
                    except Exception as e:
                        return 1, str(e)
            
            process = subprocess.Popen(
                ["bash", "-c", cmd],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            stdout, stderr = process.communicate()
            
            if stdout:
                for line in stdout.splitlines()[:3]:
                    self.log.appendPlainText(f"  📋 {line}")
                    QtWidgets.QApplication.processEvents()
            
            return process.returncode, str(stderr) if stderr else ""
            
        except Exception as e:
            return -1, str(e)

    def run_selected(self):
        """Execute selected commands"""
        selected = []
        for i in range(self.commands.count()):
            it = self.commands.item(i)
            if it.checkState() == QtCore.Qt.Checked:
                cmd = it.data(QtCore.Qt.UserRole)
                if cmd:
                    selected.append((it.text(), cmd))
                    
        if not selected:
            return
        
        self.log.appendPlainText(f"🚀 Executing {len(selected)} commands...\n")
        successful = failed = 0
        
        for i, (display_text, cmd) in enumerate(selected, 1):
            self.log.appendPlainText(f"📋 Step {i}: {cmd}")
            self.status_bar.setText(f"⚡ Step {i}/{len(selected)}")
            QtWidgets.QApplication.processEvents()
            
            exit_code, error_output = self.execute_regular_command(cmd)
                
            if exit_code == 0:
                self.log.appendPlainText(f"  ✅ Success")
                successful += 1
            else:
                self.log.appendPlainText(f"  ❌ Failed (exit code: {exit_code})")
                failed += 1
                
                # Send to BEAUTIFUL debug window with chain-of-thought
                self.debug_window.add_failed_command(
                    str(cmd), str(error_output), exit_code, self.execution_context
                )
                if failed == 1:
                    self.show_debug_window()
                
            self.log.appendPlainText("  " + "─" * 30)
            QtWidgets.QApplication.processEvents()
            
        self.log.appendPlainText(f"\n🎯 Result: ✅{successful} | ❌{failed}")
        
        if failed == 0:
            self.status_bar.setText(f"🎉 All {successful} commands completed!")
        else:
            self.status_bar.setText(f"⚠️ {failed} failures - AI Debug Assistant with chain-of-thought available")
    # Inside Terminal class

def call_llm_for_commands(self, user_task, task_type, project_path):
    """
    Sends the user's task to the LLM service to generate a list of commands.
    
    Args:
        user_task (str): The natural language description from the user.
        task_type (str): 'create', 'setup', or 'git' to guide the LLM.
        project_path (str): The current project path for context.
        
    Returns:
        dict: The JSON response from the LLM, or None if an error occurs.
    """
    self.status_bar.setText(f"🤖 AI thinking: Generating {task_type} commands...")
    self.log.appendPlainText(f"\n🤖 Requesting AI for: '{user_task}' ({task_type.upper()})")
    QtWidgets.QApplication.processEvents() # Update UI
    
    # Construct a more comprehensive prompt for the LLM
    prompt_template = """
You are an expert developer and Linux system administrator.
Given the following user request, generate a sequence of Linux bash commands to accomplish the task.
The commands should be executable in a Linux (Debian/Ubuntu) environment.
If creating a project, assume the project should be created within the specified project_path.

User Request: {user_task}
Task Type: {task_type}
Current Project Path: {project_path}
OS: Linux (Debian/Ubuntu)

Output ONLY a JSON object with the following structure:
{{
  "reasoning": "A brief explanation of the plan (e.g., 'To create a Flutter YouTube clone, I will first create the project, add necessary dependencies, and open it in VS Code.')",
  "commands": [
    {{
      "command": "command1",
      "description": "description of command1"
    }},
    {{
      "command": "command2",
      "description": "description of command2"
    }}
  ],
  "project_type": "flutter" # or "react", "react_native", "generic", "node", "python", etc.
}}

Example for 'Create Flutter YouTube clone':
{{
  "reasoning": "To create a Flutter YouTube clone, I will first navigate to the project directory, use 'flutter create' to scaffold the project, add common dependencies like 'http' and 'provider', create basic directory structure for screens and widgets, and finally open the project in VS Code.",
  "commands": [
    {{"command": "mkdir -p {project_path}", "description": "Ensure project directory exists"}},
    {{"command": "cd {project_path}", "description": "Navigate to the project root"}},
    {{"command": "flutter create youtube_clone", "description": "Create a new Flutter project named youtube_clone"}},
    {{"command": "cd youtube_clone", "description": "Navigate into the new project directory"}},
    {{"command": "flutter pub add http provider firebase_core", "description": "Add common Flutter dependencies for a YouTube clone"}},
    {{"command": "mkdir -p lib/screens lib/widgets lib/models lib/services", "description": "Create essential project subdirectories"}},
    {{"command": "flutter pub get", "description": "Fetch all new dependencies"}},
    {{"command": "code .", "description": "Open the project in VS Code"}}
  ],
  "project_type": "flutter"
}}

Example for 'Install Node.js environment for a React project':
{{
  "reasoning": "To install Node.js and npm, I will first update the system, then use NodeSource repository to install the latest LTS version of Node.js, and finally verify the installation.",
  "commands": [
    {{"command": "sudo apt update", "description": "Update package lists"}},
    {{"command": "curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -", "description": "Add Node.js 18.x repository"}},
    {{"command": "sudo apt install -y nodejs", "description": "Install Node.js and npm"}},
    {{"command": "node -v", "description": "Verify Node.js version"}},
    {{"command": "npm -v", "description": "Verify npm version"}}
  ],
  "project_type": "node"
}}

Example for 'Initialize git and push to GitHub (assume repo exists, 'my-repo' and remote 'origin')':
{{
  "reasoning": "To initialize Git and push to GitHub, I will first initialize a new git repository in the current directory, add user config, add all files, commit them, and then add a remote and push.",
  "commands": [
    {{"command": "git init", "description": "Initialize a new Git repository"}},
    {{"command": "git config --global user.email \"you@example.com\"", "description": "Configure Git user email"}},
    {{"command": "git config --global user.name \"Your Name\"", "description": "Configure Git user name"}},
    {{"command": "git add .", "description": "Stage all current files"}},
    {{"command": "git commit -m \"Initial commit from AI-Terminal\"", "description": "Commit staged files"}},
    {{"command": "git remote add origin https://github.com/your-username/my-repo.git", "description": "Add remote origin (REPLACE WITH ACTUAL REPO URL)"}},
    {{"command": "git branch -M main", "description": "Rename current branch to main"}},
    {{"command": "git push -u origin main", "description": "Push changes to GitHub (initial push)"}}
  ],
  "project_type": "git"
}}

---

Now, generate the JSON output for the following:
User Request: {user_task}
Task Type: {task_type}
Current Project Path: {project_path}
"""
    
    full_prompt = prompt_template.format(user_task=user_task, task_type=task_type, project_path=project_path)
    
    try:
        # Assuming your LLM service (SERVICE/nl2bash) accepts a 'task' key for the prompt
        response = requests.post(
            f"{SERVICE}/nl2bash",
            json={"task": full_prompt},
            timeout=120 # Increased timeout for potentially longer LLM responses
        )
        response.raise_for_status() # Raise an exception for bad status codes
        
        return response.json()
        
    except requests.exceptions.RequestException as e:
        self.status_bar.setText(f"❌ LLM communication error: {e}")
        self.log.appendPlainText(f"❌ LLM communication error: {e}")
        return None
    except json.JSONDecodeError as e:
        self.status_bar.setText(f"❌ LLM returned invalid JSON: {e}")
        self.log.appendPlainText(f"❌ LLM returned invalid JSON: {response.text[:500]}...") # Log part of the bad response
        return None

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle('Fusion')
    w = Terminal()
    w.show()
    sys.exit(app.exec_())


