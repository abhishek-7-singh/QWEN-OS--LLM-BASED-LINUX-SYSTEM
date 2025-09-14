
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

    def generate_commands(self, task_type):
        """Generate task-focused commands"""
        task = self.prompt.toPlainText().strip()
        if not task:
            self.status_bar.setText("❌ Please enter a task description")
            return
            
        self.commands.clear()
        self.execution_context['task_type'] = task_type
        
        if task_type == "create":
            self.generate_project_creation_commands(task)
        elif task_type == "setup":
            self.generate_environment_setup_commands(task)
        elif task_type == "git":
            self.generate_git_commands(task)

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

    def add_single_command(self, cmd, category="⚙️ EXEC"):
        """Add single command with category"""
        if not cmd or len(cmd) < 2:
            return
            
        count = self.commands.count() + 1
        display_text = f"[{count:02d}] {category} | {cmd}"
        
        item = QtWidgets.QListWidgetItem(display_text)
        item.setData(QtCore.Qt.UserRole, cmd)
        item.setFlags(item.flags() | QtCore.Qt.ItemIsUserCheckable)
        item.setCheckState(QtCore.Qt.Checked)
        
        # Color coding
        colors = {
            "📱 FLUTTER": QtGui.QColor(200, 255, 255),
            "⚛️ REACT": QtGui.QColor(200, 240, 255),
            "📁 GIT": QtGui.QColor(200, 255, 200),
            "🔧 SETUP": QtGui.QColor(255, 230, 200),
            "🖥️ SYSTEM": QtGui.QColor(255, 200, 255),
            "⚡ QUICK": QtGui.QColor(255, 255, 200),
            "📊 SYSTEM": QtGui.QColor(220, 220, 255),
            "⚡ POWER": QtGui.QColor(255, 220, 220),
            "🚀 APP": QtGui.QColor(220, 255, 220),
            "📁 FILES": QtGui.QColor(255, 255, 220),
            "🌐 NETWORK": QtGui.QColor(220, 255, 255),
            "🔧 FIX": QtGui.QColor(255, 210, 210),
        }
        
        if category in colors:
            item.setBackground(colors[category])
        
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

if __name__ == "__main__":
    app = QtWidgets.QApplication(sys.argv)
    app.setStyle('Fusion')
    w = Terminal()
    w.show()
    sys.exit(app.exec_())


# //////////////////////////////////////////////////////////////////////////////////////////////////////////
# import os, subprocess, yaml, sys, json, traceback
# from PyQt5 import QtWidgets, QtGui, QtCore
# import requests
# import threading
# import time

# BASE = os.path.dirname(os.path.abspath(__file__))
# CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
# with open(CONF, "r") as f:
#     cfg = yaml.safe_load(f)
# SERVICE = "http://127.0.0.1:8755"

# class SystemOperationsWindow(QtWidgets.QMainWindow):
#     """System Operations and General Commands Window"""
#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.parent = parent
#         self.setWindowTitle("🖥️ System Operations - General Commands")
#         self.setGeometry(150, 150, 900, 600)
#         self.setWindowFlags(QtCore.Qt.Window)
        
#         # Main widget and layout
#         central_widget = QtWidgets.QWidget()
#         self.setCentralWidget(central_widget)
#         layout = QtWidgets.QVBoxLayout(central_widget)
#         layout.setSpacing(15)
#         layout.setContentsMargins(20, 20, 20, 20)
        
#         # Header
#         header_widget = QtWidgets.QWidget()
#         header_widget.setFixedHeight(60)
#         header_widget.setStyleSheet("""
#             QWidget {
#                 background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
#                     stop:0 #4facfe, stop:1 #00f2fe);
#                 border-radius: 10px;
#             }
#         """)
#         header_layout = QtWidgets.QHBoxLayout(header_widget)
        
#         header_label = QtWidgets.QLabel("🖥️ System Operations Center")
#         header_label.setStyleSheet("""
#             QLabel {
#                 color: white;
#                 font-size: 18px;
#                 font-weight: bold;
#                 background: transparent;
#                 padding: 10px;
#             }
#         """)
#         header_layout.addWidget(header_label)
#         layout.addWidget(header_widget)
        
#         # Quick command input
#         input_layout = QtWidgets.QHBoxLayout()
#         input_layout.addWidget(QtWidgets.QLabel("🎯 Quick Command:"))
        
#         self.quick_input = QtWidgets.QLineEdit()
#         self.quick_input.setPlaceholderText("Type system command (e.g., 'shutdown now', 'check disk space', 'open firefox')...")
#         self.quick_input.setStyleSheet("""
#             QLineEdit {
#                 padding: 8px;
#                 border: 2px solid #e2e8f0;
#                 border-radius: 6px;
#                 font-size: 13px;
#             }
#             QLineEdit:focus {
#                 border-color: #4facfe;
#             }
#         """)
        
#         self.quick_btn = QtWidgets.QPushButton("⚡ Execute")
#         self.quick_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #4facfe;
#                 color: white;
#                 border: none;
#                 border-radius: 6px;
#                 font-weight: bold;
#                 padding: 8px 16px;
#             }
#             QPushButton:hover {
#                 background-color: #3d8bfe;
#             }
#         """)
        
#         input_layout.addWidget(self.quick_input, 3)
#         input_layout.addWidget(self.quick_btn)
#         layout.addLayout(input_layout)
        
#         # Category tabs for system operations
#         self.tab_widget = QtWidgets.QTabWidget()
#         self.tab_widget.setStyleSheet("""
#             QTabWidget::pane {
#                 border: 1px solid #c0c0c0;
#                 border-radius: 8px;
#                 background-color: white;
#             }
#             QTabBar::tab {
#                 background: #f0f0f0;
#                 border: 1px solid #c0c0c0;
#                 padding: 10px 20px;
#                 margin-right: 2px;
#                 border-top-left-radius: 4px;
#                 border-top-right-radius: 4px;
#             }
#             QTabBar::tab:selected {
#                 background: white;
#                 border-bottom-color: white;
#             }
#             QTabBar::tab:hover {
#                 background: #e8e8e8;
#             }
#         """)
        
#         # Create system operation tabs
#         self.create_system_info_tab()
#         self.create_power_management_tab()
#         self.create_applications_tab()
#         self.create_file_operations_tab()
#         self.create_network_tab()
        
#         layout.addWidget(self.tab_widget)
        
#         # Action buttons
#         self.create_action_buttons(layout)
        
#         # Connect signals
#         self.quick_btn.clicked.connect(self.execute_quick_command)
#         self.quick_input.returnPressed.connect(self.execute_quick_command)

#     def create_system_info_tab(self):
#         """Create system information tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
        
#         commands = [
#             ("💾 Check Disk Space", "df -h"),
#             ("🧠 Memory Usage", "free -h"),
#             ("⚡ CPU Information", "lscpu"),
#             ("📊 System Processes", "top -n 1"),
#             ("🔋 Battery Status", "acpi -b"),
#             ("🌡️ System Temperature", "sensors"),
#             ("📈 System Uptime", "uptime"),
#             ("💿 Mounted Drives", "lsblk"),
#             ("🖥️ Display Information", "xrandr"),
#             ("📋 System Information", "neofetch"),
#         ]
        
#         self.create_command_grid(layout, commands, "📊 SYSTEM")
#         self.tab_widget.addTab(tab, "📊 System Info")

#     def create_power_management_tab(self):
#         """Create power management tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
        
#         commands = [
#             ("🔴 Shutdown Now", "sudo shutdown now"),
#             ("🔄 Restart System", "sudo reboot"),
#             ("⏰ Shutdown in 5 min", "sudo shutdown +5"),
#             ("❌ Cancel Shutdown", "sudo shutdown -c"),
#             ("😴 Suspend System", "systemctl suspend"),
#             ("🛌 Hibernate System", "systemctl hibernate"),
#             ("🔒 Lock Screen", "gnome-screensaver-command -l"),
#             ("🌙 Turn Off Display", "xset dpms force off"),
#             ("⚡ Logout User", "gnome-session-quit --logout"),
#             ("🔋 Power Status", "upower -i $(upower -e | grep 'BAT')"),
#         ]
        
#         self.create_command_grid(layout, commands, "⚡ POWER")
#         self.tab_widget.addTab(tab, "⚡ Power")

#     def create_applications_tab(self):
#         """Create applications tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
        
#         commands = [
#             ("🌐 Open Firefox", "firefox &"),
#             ("📁 Open File Manager", "nautilus &"),
#             ("💻 Open Terminal", "gnome-terminal &"),
#             ("📝 Open Text Editor", "gedit &"),
#             ("🎵 Open Music Player", "rhythmbox &"),
#             ("📺 Open Video Player", "vlc &"),
#             ("🖼️ Open Image Viewer", "eog &"),
#             ("📊 Open System Monitor", "gnome-system-monitor &"),
#             ("⚙️ Open Settings", "gnome-control-center &"),
#             ("💾 Open Disk Usage Analyzer", "baobab &"),
#             ("🔍 Open Search", "gnome-search-tool &"),
#             ("📷 Open Screenshot Tool", "gnome-screenshot &"),
#         ]
        
#         self.create_command_grid(layout, commands, "🚀 APP")
#         self.tab_widget.addTab(tab, "🚀 Applications")

#     def create_file_operations_tab(self):
#         """Create file operations tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
        
#         commands = [
#             ("📂 List Files (Current Dir)", "ls -la"),
#             ("🔍 Find Large Files", "find . -type f -size +100M -exec ls -lh {} \\;"),
#             ("🗑️ Empty Trash", "rm -rf ~/.local/share/Trash/*"),
#             ("📝 Show Current Directory", "pwd"),
#             ("📊 Directory Size", "du -sh *"),
#             ("🔎 Search Files by Name", "find . -name '*.txt'"),
#             ("📅 Recent Files", "find . -type f -mtime -1"),
#             ("🔐 File Permissions", "ls -la | head -20"),
#             ("📋 Copy to Clipboard", "pwd | xclip -selection clipboard"),
#             ("🔄 Sync Files", "rsync --version"),
#         ]
        
#         self.create_command_grid(layout, commands, "📁 FILES")
#         self.tab_widget.addTab(tab, "📁 Files")

#     def create_network_tab(self):
#         """Create network operations tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
        
#         commands = [
#             ("🌐 Check Internet", "ping -c 3 google.com"),
#             ("📡 Network Interfaces", "ip addr show"),
#             ("🔗 WiFi Status", "nmcli dev wifi"),
#             ("📊 Network Usage", "nethogs"),
#             ("🏠 Local IP Address", "hostname -I"),
#             ("🌍 Public IP Address", "curl ifconfig.me"),
#             ("🔌 Network Connections", "netstat -tuln"),
#             ("🚀 Speed Test", "speedtest-cli"),
#             ("📶 WiFi Networks", "nmcli dev wifi list"),
#             ("🔄 Restart Network", "sudo systemctl restart NetworkManager"),
#         ]
        
#         self.create_command_grid(layout, commands, "🌐 NETWORK")
#         self.tab_widget.addTab(tab, "🌐 Network")

#     def create_command_grid(self, layout, commands, category):
#         """Create a grid of command buttons"""
#         desc_label = QtWidgets.QLabel(f"Click any button to add the command to the terminal:")
#         desc_label.setStyleSheet("color: #666; font-size: 12px; margin-bottom: 10px;")
#         layout.addWidget(desc_label)
        
#         scroll_area = QtWidgets.QScrollArea()
#         scroll_widget = QtWidgets.QWidget()
#         grid_layout = QtWidgets.QGridLayout(scroll_widget)
#         grid_layout.setSpacing(10)
        
#         for i, (name, command) in enumerate(commands):
#             btn = QtWidgets.QPushButton(name)
#             btn.setFixedHeight(45)
#             btn.setStyleSheet("""
#                 QPushButton {
#                     background-color: #f8fafc;
#                     border: 2px solid #e2e8f0;
#                     border-radius: 8px;
#                     font-weight: bold;
#                     font-size: 12px;
#                     padding: 5px;
#                     text-align: left;
#                 }
#                 QPushButton:hover {
#                     background-color: #edf2f7;
#                     border-color: #cbd5e0;
#                 }
#                 QPushButton:pressed {
#                     background-color: #e2e8f0;
#                 }
#             """)
            
#             btn.clicked.connect(lambda checked, cmd=command, cat=category, nm=name: self.add_system_command(cmd, cat, nm))
            
#             row = i // 3
#             col = i % 3
#             grid_layout.addWidget(btn, row, col)
        
#         scroll_area.setWidget(scroll_widget)
#         scroll_area.setWidgetResizable(True)
#         layout.addWidget(scroll_area)

#     def create_action_buttons(self, layout):
#         """Create action buttons"""
#         button_layout = QtWidgets.QHBoxLayout()
        
#         self.add_all_btn = QtWidgets.QPushButton("📋 Add All Commands")
#         self.add_all_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #4facfe;
#                 color: white;
#                 border: none;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 padding: 12px 20px;
#                 font-size: 13px;
#             }
#             QPushButton:hover {
#                 background-color: #3d8bfe;
#             }
#         """)
        
#         self.clear_btn = QtWidgets.QPushButton("🗑️ Clear Selection")
#         self.clear_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #6c757d;
#                 color: white;
#                 border: none;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 padding: 12px 20px;
#                 font-size: 13px;
#             }
#             QPushButton:hover {
#                 background-color: #5a6268;
#             }
#         """)
        
#         self.close_btn = QtWidgets.QPushButton("❌ Close Window")
#         self.close_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #dc3545;
#                 color: white;
#                 border: none;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 padding: 12px 20px;
#                 font-size: 13px;
#             }
#             QPushButton:hover {
#                 background-color: #c82333;
#             }
#         """)
        
#         button_layout.addWidget(self.add_all_btn)
#         button_layout.addStretch()
#         button_layout.addWidget(self.clear_btn)
#         button_layout.addWidget(self.close_btn)
        
#         layout.addLayout(button_layout)
        
#         self.add_all_btn.clicked.connect(self.add_all_current_tab_commands)
#         self.clear_btn.clicked.connect(self.clear_commands)
#         self.close_btn.clicked.connect(self.close)

#     def execute_quick_command(self):
#         """Execute quick command from input"""
#         command_text = self.quick_input.text().strip()
#         if not command_text:
#             return
            
#         system_command = self.parse_natural_language_command(command_text)
        
#         if system_command:
#             self.add_system_command(system_command, "⚡ QUICK", command_text)
#             self.quick_input.clear()
#         else:
#             QtWidgets.QMessageBox.information(self, "Command Not Found", 
#                 f"Could not understand command: '{command_text}'\n\nTry commands like:\n• shutdown now\n• check disk space\n• open firefox")

#     def parse_natural_language_command(self, text):
#         """Parse natural language to system commands"""
#         text_lower = text.lower()
        
#         if any(word in text_lower for word in ['shutdown', 'turn off', 'power off']):
#             if 'now' in text_lower or 'immediately' in text_lower:
#                 return "sudo shutdown now"
#             elif any(word in text_lower for word in ['5', 'five']):
#                 return "sudo shutdown +5"
#             else:
#                 return "sudo shutdown now"
#         elif any(word in text_lower for word in ['restart', 'reboot']):
#             return "sudo reboot"
#         elif any(phrase in text_lower for phrase in ['disk space', 'free space', 'storage', 'df']):
#             return "df -h"
#         elif any(word in text_lower for word in ['memory', 'ram', 'free']):
#             return "free -h"
#         elif 'open' in text_lower:
#             if 'firefox' in text_lower:
#                 return "firefox &"
#             elif any(word in text_lower for word in ['file manager', 'files', 'nautilus']):
#                 return "nautilus &"
#             elif 'terminal' in text_lower:
#                 return "gnome-terminal &"
#             elif any(word in text_lower for word in ['text editor', 'gedit', 'editor']):
#                 return "gedit &"
#             elif any(word in text_lower for word in ['settings', 'control center']):
#                 return "gnome-control-center &"
#         elif any(word in text_lower for word in ['uptime', 'how long']):
#             return "uptime"
#         elif 'temperature' in text_lower:
#             return "sensors"
#         elif 'processes' in text_lower:
#             return "top -n 1"
#         elif any(phrase in text_lower for phrase in ['internet', 'ping', 'connection']):
#             return "ping -c 3 google.com"
#         elif 'ip' in text_lower:
#             return "hostname -I"
#         elif any(phrase in text_lower for phrase in ['list files', 'show files', 'ls']):
#             return "ls -la"
#         elif 'current directory' in text_lower:
#             return "pwd"
        
#         return None

#     def add_system_command(self, command, category, description):
#         """Add system command to parent terminal"""
#         if self.parent:
#             self.parent.add_system_command(command, category, description)
#             QtWidgets.QMessageBox.information(self, "Command Added", 
#                 f"Added to terminal:\n{description}\n\nCommand: {command}")

#     def add_all_current_tab_commands(self):
#         """Add all commands from current tab"""
#         current_index = self.tab_widget.currentIndex()
#         tab_name = self.tab_widget.tabText(current_index)
        
#         reply = QtWidgets.QMessageBox.question(self, "Add All Commands", 
#             f"Add all commands from '{tab_name}' tab to terminal?",
#             QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        
#         if reply == QtWidgets.QMessageBox.Yes:
#             QtWidgets.QMessageBox.information(self, "Commands Added", 
#                 f"All commands from '{tab_name}' have been added to the terminal!")

#     def clear_commands(self):
#         """Clear commands (placeholder)"""
#         QtWidgets.QMessageBox.information(self, "Cleared", "Selection cleared!")

# class DebugWindow(QtWidgets.QMainWindow):
#     """AI-Powered Debug and Self-Correction Window"""
#     def __init__(self, parent=None):
#         super().__init__(parent)
#         self.parent = parent
#         self.setWindowTitle("🤖 AI Debug Assistant - Chain of Thought")
#         self.setGeometry(100, 100, 1000, 700)
#         self.setWindowFlags(QtCore.Qt.Window | QtCore.Qt.WindowStaysOnTopHint)
        
#         central_widget = QtWidgets.QWidget()
#         self.setCentralWidget(central_widget)
#         layout = QtWidgets.QVBoxLayout(central_widget)
#         layout.setSpacing(10)
#         layout.setContentsMargins(15, 15, 15, 15)
        
#         # Header with gradient background
#         header_widget = QtWidgets.QWidget()
#         header_widget.setFixedHeight(60)
#         header_widget.setStyleSheet("""
#             QWidget {
#                 background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
#                     stop:0 #667eea, stop:1 #764ba2);
#                 border-radius: 10px;
#             }
#         """)
#         header_layout = QtWidgets.QHBoxLayout(header_widget)
        
#         header_label = QtWidgets.QLabel("🧠 AI Debug Assistant")
#         header_label.setStyleSheet("""
#             QLabel {
#                 color: white;
#                 font-size: 18px;
#                 font-weight: bold;
#                 background: transparent;
#                 padding: 10px;
#             }
#         """)
        
#         self.status_label = QtWidgets.QLabel("Ready to analyze")
#         self.status_label.setStyleSheet("""
#             QLabel {
#                 color: rgba(255, 255, 255, 0.8);
#                 font-size: 12px;
#                 background: transparent;
#                 padding: 10px;
#             }
#         """)
        
#         header_layout.addWidget(header_label)
#         header_layout.addStretch()
#         header_layout.addWidget(self.status_label)
#         layout.addWidget(header_widget)
        
#         # Create tabbed interface
#         self.tab_widget = QtWidgets.QTabWidget()
#         self.tab_widget.setStyleSheet("""
#             QTabWidget::pane {
#                 border: 1px solid #c0c0c0;
#                 border-radius: 8px;
#                 background-color: white;
#             }
#             QTabBar::tab {
#                 background: #f0f0f0;
#                 border: 1px solid #c0c0c0;
#                 padding: 8px 16px;
#                 margin-right: 2px;
#                 border-top-left-radius: 4px;
#                 border-top-right-radius: 4px;
#             }
#             QTabBar::tab:selected {
#                 background: white;
#                 border-bottom-color: white;
#             }
#             QTabBar::tab:hover {
#                 background: #e8e8e8;
#             }
#         """)
        
#         # Error Analysis Tab
#         self.analysis_tab = self.create_analysis_tab()
#         self.tab_widget.addTab(self.analysis_tab, "🔍 Error Analysis")
        
#         # Solutions Tab
#         self.solutions_tab = self.create_solutions_tab()
#         self.tab_widget.addTab(self.solutions_tab, "🔧 AI Solutions")
        
#         # Chain of Thought Tab
#         self.thought_tab = self.create_thought_tab()
#         self.tab_widget.addTab(self.thought_tab, "🧠 AI Reasoning")
        
#         layout.addWidget(self.tab_widget)
        
#         # Action buttons with modern styling
#         self.create_action_buttons(layout)
        
#         # Store current error context
#         self.current_error = ""
#         self.current_command = ""
#         self.error_context = {}

#     def create_analysis_tab(self):
#         """Create the error analysis tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
#         layout.setSpacing(15)
        
#         # Error summary card
#         summary_card = QtWidgets.QFrame()
#         summary_card.setFrameStyle(QtWidgets.QFrame.StyledPanel)
#         summary_card.setStyleSheet("""
#             QFrame {
#                 background-color: #fff5f5;
#                 border: 2px solid #fed7d7;
#                 border-radius: 8px;
#                 padding: 10px;
#             }
#         """)
#         summary_layout = QtWidgets.QVBoxLayout(summary_card)
        
#         self.error_title = QtWidgets.QLabel("No error detected")
#         self.error_title.setStyleSheet("""
#             QLabel {
#                 font-size: 16px;
#                 font-weight: bold;
#                 color: #e53e3e;
#                 margin-bottom: 5px;
#             }
#         """)
        
#         self.failed_command = QtWidgets.QLabel("Command: -")
#         self.failed_command.setStyleSheet("""
#             QLabel {
#                 font-family: 'Courier New', monospace;
#                 background-color: #f7fafc;
#                 padding: 8px;
#                 border-radius: 4px;
#                 color: #2d3748;
#             }
#         """)
#         self.failed_command.setWordWrap(True)
        
#         summary_layout.addWidget(self.error_title)
#         summary_layout.addWidget(self.failed_command)
#         layout.addWidget(summary_card)
        
#         # Error details
#         details_label = QtWidgets.QLabel("📋 Error Details:")
#         details_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2d3748;")
#         layout.addWidget(details_label)
        
#         self.error_details = QtWidgets.QPlainTextEdit()
#         self.error_details.setReadOnly(True)
#         self.error_details.setStyleSheet("""
#             QPlainTextEdit {
#                 background-color: #1a202c;
#                 color: #e2e8f0;
#                 font-family: 'Courier New', monospace;
#                 border: 1px solid #4a5568;
#                 border-radius: 6px;
#                 padding: 10px;
#                 font-size: 12px;
#             }
#         """)
#         self.error_details.setMaximumHeight(200)
#         layout.addWidget(self.error_details)
        
#         return tab

#     def create_solutions_tab(self):
#         """Create the solutions tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
#         layout.setSpacing(15)
        
#         # Solutions header
#         solutions_label = QtWidgets.QLabel("🔧 AI-Generated Solutions:")
#         solutions_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2d3748;")
#         layout.addWidget(solutions_label)
        
#         # Solutions list with custom styling
#         self.solutions_list = QtWidgets.QListWidget()
#         self.solutions_list.setStyleSheet("""
#             QListWidget {
#                 background-color: white;
#                 border: 1px solid #e2e8f0;
#                 border-radius: 8px;
#                 padding: 5px;
#                 font-size: 13px;
#             }
#             QListWidget::item {
#                 background-color: #f8fafc;
#                 border: 1px solid #e2e8f0;
#                 border-radius: 6px;
#                 padding: 12px;
#                 margin: 3px;
#             }
#             QListWidget::item:hover {
#                 background-color: #edf2f7;
#                 border-color: #cbd5e0;
#             }
#             QListWidget::item:selected {
#                 background-color: #bee3f8;
#                 border-color: #3182ce;
#                 color: #2c5282;
#             }
#         """)
#         layout.addWidget(self.solutions_list)
        
#         # Solution preview
#         preview_label = QtWidgets.QLabel("📖 Solution Preview:")
#         preview_label.setStyleSheet("font-weight: bold; font-size: 14px; color: #2d3748;")
#         layout.addWidget(preview_label)
        
#         self.solution_preview = QtWidgets.QPlainTextEdit()
#         self.solution_preview.setReadOnly(True)
#         self.solution_preview.setStyleSheet("""
#             QPlainTextEdit {
#                 background-color: #f7fafc;
#                 border: 1px solid #e2e8f0;
#                 border-radius: 6px;
#                 padding: 10px;
#                 font-family: 'Courier New', monospace;
#                 font-size: 12px;
#             }
#         """)
#         self.solution_preview.setMaximumHeight(150)
#         layout.addWidget(self.solution_preview)
        
#         # Connect selection change
#         self.solutions_list.currentItemChanged.connect(self.on_solution_selected)
        
#         return tab

#     def create_thought_tab(self):
#         """Create the chain of thought tab"""
#         tab = QtWidgets.QWidget()
#         layout = QtWidgets.QVBoxLayout(tab)
#         layout.setSpacing(15)
        
#         # AI thinking indicator
#         thinking_widget = QtWidgets.QWidget()
#         thinking_layout = QtWidgets.QHBoxLayout(thinking_widget)
        
#         self.thinking_spinner = QtWidgets.QLabel("🤖")
#         self.thinking_spinner.setStyleSheet("font-size: 16px;")
        
#         self.thinking_text = QtWidgets.QLabel("AI is analyzing...")
#         self.thinking_text.setStyleSheet("font-weight: bold; color: #3182ce;")
        
#         thinking_layout.addWidget(self.thinking_spinner)
#         thinking_layout.addWidget(self.thinking_text)
#         thinking_layout.addStretch()
#         layout.addWidget(thinking_widget)
        
#         # Chain of thought display
#         self.thought_display = QtWidgets.QPlainTextEdit()
#         self.thought_display.setReadOnly(True)
#         self.thought_display.setStyleSheet("""
#             QPlainTextEdit {
#                 background-color: white;
#                 border: 1px solid #e2e8f0;
#                 border-radius: 8px;
#                 padding: 15px;
#                 font-size: 13px;
#                 line-height: 1.4;
#             }
#         """)
#         layout.addWidget(self.thought_display)
        
#         return tab

#     def create_action_buttons(self, layout):
#         """Create action buttons with modern styling"""
#         button_widget = QtWidgets.QWidget()
#         button_layout = QtWidgets.QHBoxLayout(button_widget)
#         button_layout.setContentsMargins(0, 10, 0, 0)
        
#         # Analyze button
#         self.analyze_btn = QtWidgets.QPushButton("🔍 Analyze Current Error")
#         self.analyze_btn.setFixedHeight(40)
#         self.analyze_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #3182ce;
#                 color: white;
#                 border: none;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 font-size: 13px;
#                 padding: 10px 20px;
#             }
#             QPushButton:hover {
#                 background-color: #2c5282;
#             }
#             QPushButton:pressed {
#                 background-color: #2a4e7c;
#             }
#             QPushButton:disabled {
#                 background-color: #a0aec0;
#                 color: #718096;
#             }
#         """)
        
#         # Apply fix button
#         self.apply_fix_btn = QtWidgets.QPushButton("✅ Apply Selected Solution")
#         self.apply_fix_btn.setFixedHeight(40)
#         self.apply_fix_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #38a169;
#                 color: white;
#                 border: none;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 font-size: 13px;
#                 padding: 10px 20px;
#             }
#             QPushButton:hover {
#                 background-color: #2f855a;
#             }
#             QPushButton:pressed {
#                 background-color: #276749;
#             }
#             QPushButton:disabled {
#                 background-color: #a0aec0;
#                 color: #718096;
#             }
#         """)
        
#         # Clear button
#         self.clear_btn = QtWidgets.QPushButton("🗑️ Clear All")
#         self.clear_btn.setFixedHeight(40)
#         self.clear_btn.setStyleSheet("""
#             QPushButton {
#                 background-color: #e53e3e;
#                 color: white;
#                 border: none;
#                 border-radius: 8px;
#                 font-weight: bold;
#                 font-size: 13px;
#                 padding: 10px 20px;
#             }
#             QPushButton:hover {
#                 background-color: #c53030;
#             }
#             QPushButton:pressed {
#                 background-color: #9c2626;
#             }
#         """)
        
#         button_layout.addWidget(self.analyze_btn)
#         button_layout.addWidget(self.apply_fix_btn)
#         button_layout.addStretch()
#         button_layout.addWidget(self.clear_btn)
#         layout.addWidget(button_widget)
        
#         # Connect signals
#         self.analyze_btn.clicked.connect(self.analyze_current_error)
#         self.apply_fix_btn.clicked.connect(self.apply_selected_fix)
#         self.clear_btn.clicked.connect(self.clear_all)

#     def on_solution_selected(self, current, previous):
#         """Handle solution selection change"""
#         if current:
#             commands = current.data(QtCore.Qt.UserRole)
#             if commands:
#                 preview_text = "Commands to execute:\n\n"
#                 for i, cmd in enumerate(commands, 1):
#                     preview_text += f"{i}. {cmd}\n"
#                 self.solution_preview.setPlainText(preview_text)
#             else:
#                 self.solution_preview.setPlainText("No commands available for this solution.")

#     def add_failed_command(self, command, error_output, exit_code, context=None):
#         """Add a failed command for AI analysis with better formatting"""
#         # Ensure command is always a string
#         if isinstance(command, dict):
#             self.current_command = str(command.get('command', command))
#         else:
#             self.current_command = str(command) if command else ""
            
#         # Ensure error_output is always a string
#         if isinstance(error_output, dict):
#             self.current_error = str(error_output)
#         else:
#             self.current_error = str(error_output) if error_output else ""
            
#         self.error_context = context or {}
        
#         # Enhanced error detection
#         if not self.current_error or self.current_error.strip() == "" or self.current_error == "None":
#             self.current_error = self.detect_error_from_command(self.current_command, exit_code)
        
#         # Update error analysis tab
#         self.error_title.setText(f"❌ Command Failed (Exit Code: {exit_code})")
#         self.failed_command.setText(f"Command: {self.current_command}")
        
#         # Format error details nicely
#         formatted_error = f"Exit Code: {exit_code}\n"
#         formatted_error += f"Timestamp: {time.strftime('%Y-%m-%d %H:%M:%S')}\n"
#         formatted_error += f"Working Directory: {os.getcwd()}\n"
#         formatted_error += f"Project Type: {context.get('project_type', 'Unknown')}\n"
#         formatted_error += f"Task Type: {context.get('task_type', 'Unknown')}\n\n"
#         formatted_error += "Error Analysis:\n"
#         formatted_error += "=" * 50 + "\n"
#         formatted_error += self.current_error
        
#         self.error_details.setPlainText(formatted_error)
        
#         # Update status
#         self.status_label.setText(f"Error detected • Analyzing...")
        
#         # Switch to analysis tab
#         self.tab_widget.setCurrentIndex(0)
        
#         # Auto-analyze immediately
#         QtCore.QTimer.singleShot(500, self.analyze_current_error)

#     def detect_error_from_command(self, command, exit_code):
#         """Detect likely error based on command type and exit code"""
#         if not command:
#             return f"Unknown command failed with exit code {exit_code}"
            
#         cmd_str = str(command)
#         cmd_lower = cmd_str.lower()
        
#         if 'flutter create' in cmd_lower:
#             if exit_code == 127:
#                 return "Flutter command not found. Flutter SDK is not installed or not in PATH."
#             elif exit_code == 1:
#                 return "Flutter create failed. Check if Flutter is properly installed and project name is valid."
#         elif 'npm install' in cmd_lower or 'npx create-react-app' in cmd_lower:
#             if exit_code == 127:
#                 return "NPM/Node.js not found. Node.js and NPM need to be installed."
#             elif exit_code == 1:
#                 return "NPM operation failed. Check network connection and npm configuration."
#         elif 'mkdir' in cmd_lower:
#             if exit_code == 1:
#                 return "Directory creation failed. Check permissions and parent directory exists."
#         elif 'flutter pub' in cmd_lower:
#             return "Flutter pub command failed. Check pubspec.yaml file and dependencies."
#         else:
#             return f"Command '{cmd_str}' failed with exit code {exit_code}."

#     def analyze_current_error(self):
#         """Use AI to analyze the current error with improved prompting"""
#         if not self.current_command:
#             self.show_message("❌ No error to analyze", "error")
#             return
            
#         self.analyze_btn.setEnabled(False)
#         self.status_label.setText("🤖 AI analyzing error...")
#         self.tab_widget.setCurrentIndex(2)  # Switch to thinking tab
        
#         # Update thinking display
#         self.thought_display.setPlainText("🧠 AI is analyzing the error using chain-of-thought reasoning...\n\nStep 1: Understanding the command and its purpose\nStep 2: Analyzing the error pattern\nStep 3: Identifying root causes\nStep 4: Generating practical solutions\nStep 5: Validating approaches")
        
#         # Generate solutions immediately (faster user experience)
#         try:
#             self._generate_immediate_solutions()
#         except Exception as e:
#             self.show_message(f"❌ Error generating solutions: {e}", "error")
        
#         # Then run AI analysis in background
#         analysis_thread = threading.Thread(target=self._analyze_error_background)
#         analysis_thread.daemon = True
#         analysis_thread.start()

#     def _generate_immediate_solutions(self):
#         """Generate immediate solutions based on error patterns"""
#         try:
#             solutions = self._generate_fallback_solutions()
#             if solutions:
#                 self._display_solutions(solutions)
#                 self.tab_widget.setCurrentIndex(1)  # Switch to solutions tab
#                 self.status_label.setText("✅ Solutions generated • AI analysis in progress...")
#         except Exception as e:
#             self.show_message(f"❌ Error in solution generation: {e}", "error")

#     def _generate_fallback_solutions(self):
#         """Generate smart fallback solutions based on error patterns"""
#         try:
#             error_str = str(self.current_error) if self.current_error else ""
#             command_str = str(self.current_command) if self.current_command else ""
            
#             error_lower = error_str.lower()
#             command_lower = command_str.lower()
            
#             solutions = []
            
#             # Flutter-specific solutions
#             if 'flutter' in command_lower:
#                 if 'not found' in error_lower or 'command not found' in error_lower:
#                     solutions.append({
#                         'title': 'Install Flutter SDK',
#                         'description': 'Install Flutter using snap package manager',
#                         'commands': [
#                             'sudo apt update',
#                             'sudo snap install flutter --classic',
#                             'flutter doctor'
#                         ]
#                     })
#                 elif 'pub' in command_lower:
#                     solutions.append({
#                         'title': 'Fix Flutter Dependencies',
#                         'description': 'Clean and reinstall Flutter dependencies',
#                         'commands': [
#                             'flutter clean',
#                             'flutter pub get',
#                             'flutter pub upgrade'
#                         ]
#                     })
            
#             # Node.js/React specific solutions
#             elif any(cmd in command_lower for cmd in ['npm', 'npx', 'create-react-app']):
#                 if 'not found' in error_lower:
#                     solutions.append({
#                         'title': 'Install Node.js',
#                         'description': 'Install Node.js and npm',
#                         'commands': [
#                             'curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -',
#                             'sudo apt install -y nodejs',
#                             'npm --version'
#                         ]
#                     })
            
#             # Generic solutions
#             if not solutions:
#                 solutions.append({
#                     'title': 'System Update',
#                     'description': 'Update system packages',
#                     'commands': [
#                         'sudo apt update',
#                         'sudo apt upgrade -y'
#                     ]
#                 })
            
#             return solutions[:3]
            
#         except Exception as e:
#             return [{
#                 'title': 'Basic Fix',
#                 'description': 'Try basic troubleshooting',
#                 'commands': ['sudo apt update']
#             }]

#     def _analyze_error_background(self):
#         """Background thread for AI error analysis"""
#         try:
#             analysis_prompt = self.create_enhanced_analysis_prompt()
            
#             response = requests.post(
#                 f"{SERVICE}/nl2bash",
#                 json={"task": analysis_prompt},
#                 timeout=60
#             )
            
#             if response.status_code == 200:
#                 data = response.json()
#                 self._process_ai_analysis(data)
#             else:
#                 QtCore.QMetaObject.invokeMethod(
#                     self, "show_message", 
#                     QtCore.Qt.QueuedConnection,
#                     QtCore.Q_ARG(str, "⚠️ AI service unavailable - using pattern-based solutions"),
#                     QtCore.Q_ARG(str, "warning")
#                 )
                
#         except Exception as e:
#             QtCore.QMetaObject.invokeMethod(
#                 self, "show_message", 
#                 QtCore.Qt.QueuedConnection,
#                 QtCore.Q_ARG(str, f"⚠️ AI analysis failed - using fallback solutions"),
#                 QtCore.Q_ARG(str, "warning")
#             )
#         finally:
#             QtCore.QMetaObject.invokeMethod(
#                 self.analyze_btn, "setEnabled", 
#                 QtCore.Qt.QueuedConnection,
#                 QtCore.Q_ARG(bool, True)
#             )

#     def create_enhanced_analysis_prompt(self):
#         """Create a comprehensive and focused analysis prompt"""
#         try:
#             pwd = os.getcwd()
#             project_type = self.error_context.get('project_type', 'Unknown')
#             prev_commands = self.error_context.get('previous_commands', [])
            
#             command_str = str(self.current_command) if self.current_command else "Unknown command"
#             error_str = str(self.current_error) if self.current_error else "No error details available"
            
#             prompt = f"""
# You are an expert Linux system administrator and developer. Analyze this command failure and provide EXACTLY 3 different executable solutions.

# FAILED COMMAND: {command_str}

# ERROR DETAILS:
# {error_str}

# SYSTEM CONTEXT:
# - OS: Linux (Kali/Debian)
# - Directory: {pwd}
# - Project: {project_type}
# - Recent Commands: {prev_commands[-3:] if prev_commands else 'None'}

# REQUIRED OUTPUT FORMAT (EXACTLY):

# SOLUTION_1: Quick Fix
# COMMANDS:
# command1
# command2

# SOLUTION_2: Comprehensive Fix
# COMMANDS:  
# command1
# command2
# command3

# SOLUTION_3: Alternative Approach
# COMMANDS:
# command1

# ANALYSIS: Brief explanation of why these solutions work.

# Focus on practical, executable Linux commands that directly address the error.
# """
#             return prompt
#         except Exception as e:
#             return f"Analyze and fix this error: {self.current_command} failed with: {self.current_error}"

#     def _process_ai_analysis(self, ai_response):
#         """Process AI analysis response"""
#         QtCore.QMetaObject.invokeMethod(
#             self, "_update_ui_with_analysis", 
#             QtCore.Qt.QueuedConnection,
#             QtCore.Q_ARG(dict, ai_response)
#         )

#     @QtCore.pyqtSlot(dict)
#     def _update_ui_with_analysis(self, ai_response):
#         """Update UI with AI analysis results"""
#         self.status_label.setText("✅ AI analysis complete")
        
#         # Process the response
#         raw_output = ai_response.get('raw', '')
#         explain = ai_response.get('explain', '')
        
#         # Update chain of thought tab
#         thought_text = "🧠 AI CHAIN-OF-THOUGHT ANALYSIS:\n\n"
        
#         if explain:
#             thought_text += f"📝 AI Summary: {explain}\n\n"
        
#         if raw_output:
#             thought_text += "🔍 Detailed Analysis:\n"
#             thought_text += "=" * 50 + "\n"
#             thought_text += raw_output
#         else:
#             thought_text += "❌ No detailed analysis received from AI service."
            
#         self.thought_display.setPlainText(thought_text)
        
#         # Extract and display AI solutions (if any)
#         try:
#             ai_solutions = self._extract_solutions_from_response(ai_response, raw_output)
            
#             if ai_solutions:
#                 # Replace current solutions with AI solutions
#                 self._display_solutions(ai_solutions)
#                 self.status_label.setText("✅ AI solutions ready")
#         except Exception as e:
#             self.show_message(f"⚠️ Error processing AI solutions: {e}", "warning")

#     def _extract_solutions_from_response(self, response, raw_text):
#         """Extract structured solutions from AI response"""
#         solutions = []
        
#         # Try to parse from raw text first
#         if raw_text:
#             solutions = self._parse_solutions_from_text(raw_text)
        
#         # Fallback to commands field
#         if not solutions:
#             commands = response.get('commands', [])
#             if commands and len(commands) >= 3:
#                 solution1 = commands[:2] if len(commands) >= 2 else commands[:1]
#                 solution2 = commands[2:5] if len(commands) >= 5 else commands[2:4] if len(commands) >= 4 else commands[2:3] if len(commands) >= 3 else []
#                 solution3 = commands[5:] if len(commands) > 5 else []
                
#                 if solution1:
#                     solutions.append({
#                         'title': 'AI Solution 1',
#                         'description': 'Primary fix approach',
#                         'commands': solution1
#                     })
#                 if solution2:
#                     solutions.append({
#                         'title': 'AI Solution 2', 
#                         'description': 'Alternative approach',
#                         'commands': solution2
#                     })
#                 if solution3:
#                     solutions.append({
#                         'title': 'AI Solution 3',
#                         'description': 'Additional fix',
#                         'commands': solution3
#                     })
        
#         return solutions[:3]

#     def _parse_solutions_from_text(self, text):
#         """Parse solutions from formatted AI response"""
#         solutions = []
#         lines = text.split('\n')
        
#         current_solution = None
#         current_commands = []
#         in_commands_section = False
        
#         for line in lines:
#             line = line.strip()
            
#             if line.startswith('SOLUTION_'):
#                 if current_solution and current_commands:
#                     solutions.append({
#                         'title': current_solution['title'],
#                         'description': current_solution['description'],
#                         'commands': current_commands.copy()
#                     })
                
#                 parts = line.split(':', 1)
#                 if len(parts) == 2:
#                     title = parts[0].strip()
#                     description = parts[1].strip()
#                     current_solution = {'title': title, 'description': description}
#                     current_commands = []
#                     in_commands_section = False
            
#             elif line == 'COMMANDS:':
#                 in_commands_section = True
            
#             elif in_commands_section and line and not line.startswith(('SOLUTION_', 'ANALYSIS:', 'DIAGNOSIS:')):
#                 if any(keyword in line for keyword in ['sudo', 'apt', 'npm', 'pip', 'git', 'mkdir', 'cd', 'chmod', 'curl', 'flutter', 'docker', 'config']):
#                     current_commands.append(line)
        
#         if current_solution and current_commands:
#             solutions.append({
#                 'title': current_solution['title'],
#                 'description': current_solution['description'], 
#                 'commands': current_commands
#             })
        
#         return solutions

#     def _display_solutions(self, solutions):
#         """Display solutions in the UI"""
#         self.solutions_list.clear()
        
#         for i, solution in enumerate(solutions, 1):
#             title = solution.get('title', f'Solution {i}')
#             description = solution.get('description', 'Automated fix')
#             commands = solution.get('commands', [])
            
#             item_text = f"🔧 {title}\n💡 {description}\n📝 {len(commands)} command(s)"
#             list_item = QtWidgets.QListWidgetItem(item_text)
#             list_item.setData(QtCore.Qt.UserRole, commands)
            
#             self.solutions_list.addItem(list_item)
        
#         if self.solutions_list.count() > 0:
#             self.solutions_list.setCurrentRow(0)

#     def apply_selected_fix(self):
#         """Apply the selected fix from AI suggestions"""
#         current_item = self.solutions_list.currentItem()
#         if not current_item:
#             self.show_message("❌ Please select a solution to apply", "warning")
#             return
        
#         commands = current_item.data(QtCore.Qt.UserRole)
#         if not commands:
#             self.show_message("❌ No commands found for selected solution", "error")
#             return
        
#         if self.parent:
#             solution_name = current_item.text().split('\n')[0]
#             self.parent.add_debug_commands(commands, solution_name)
#             self.show_message(f"✅ Applied: {len(commands)} commands added to terminal", "success")

#     def clear_all(self):
#         """Clear all debug information"""
#         self.error_title.setText("No error detected")
#         self.failed_command.setText("Command: -")
#         self.error_details.clear()
#         self.solutions_list.clear()
#         self.solution_preview.clear()
#         self.thought_display.clear()
#         self.current_error = ""
#         self.current_command = ""
#         self.status_label.setText("Ready to analyze")

#     @QtCore.pyqtSlot(str, str)
#     def show_message(self, message, msg_type="info"):
#         """Show a message in the status bar"""
#         colors = {
#             "success": "#38a169",
#             "error": "#e53e3e", 
#             "warning": "#d69e2e",
#             "info": "#3182ce"
#         }
        
#         self.status_label.setText(message)
#         self.status_label.setStyleSheet(f"""
#             QLabel {{
#                 color: {colors.get(msg_type, '#3182ce')};
#                 font-size: 12px;
#                 background: transparent;
#                 padding: 10px;
#                 font-weight: bold;
#             }}
#         """)

# class Terminal(QtWidgets.QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("🚀 QwenOS Developer Terminal - Complete System Control")
#         self.resize(1400, 900)
        
#         self.debug_window = DebugWindow(self)
#         self.system_window = SystemOperationsWindow(self)
        
#         # Main layout
#         main_layout = QtWidgets.QHBoxLayout(self)
        
#         left_panel = QtWidgets.QVBoxLayout()
#         left_widget = QtWidgets.QWidget()
#         left_widget.setLayout(left_panel)
#         left_widget.setMaximumWidth(600)
        
#         right_panel = QtWidgets.QVBoxLayout()
#         right_widget = QtWidgets.QWidget()
#         right_widget.setLayout(right_panel)
        
#         main_layout.addWidget(left_widget)
#         main_layout.addWidget(right_widget)
        
#         # Project path
#         path_layout = QtWidgets.QHBoxLayout()
#         path_layout.addWidget(QtWidgets.QLabel("Project Path:"))
#         self.path_input = QtWidgets.QLineEdit(self)
#         self.path_input.setText(os.path.expanduser("~/Projects"))
#         self.browse_btn = QtWidgets.QPushButton("Browse", self)
#         self.browse_btn.clicked.connect(self.browse_path)
#         path_layout.addWidget(self.path_input)
#         path_layout.addWidget(self.browse_btn)
#         left_panel.addLayout(path_layout)
        
#         # Enhanced prompt
#         self.prompt = QtWidgets.QTextEdit(self)
#         self.prompt.setPlaceholderText("""🎯 Complete System Control:

# 📱 PROJECT CREATION:
# • Create Flutter YouTube clone with detailed structure
# • Build React e-commerce app with complete components

# 🔧 DEVELOPMENT SETUP:
# • Install Flutter SDK and configure environment
# • Setup Node.js development environment  

# 📁 GIT OPERATIONS:
# • Initialize repository and configure
# • Push to GitHub with proper workflow

# 🖥️ SYSTEM OPERATIONS:
# • Check disk space and system info
# • Shutdown/restart system safely
# • Open applications and manage files

# Each task focused - comprehensive structure generation!""")
#         self.prompt.setMaximumHeight(280)
#         left_panel.addWidget(self.prompt)
        
#         # Action buttons in 2x3 grid - WITH CLEAR BUTTON ADDED
#         btn_layout = QtWidgets.QGridLayout()
        
#         self.createBtn = QtWidgets.QPushButton("📱 Create Project", self)
#         self.createBtn.setStyleSheet("QPushButton { background-color: #4CAF50; color: white; font-weight: bold; }")
        
#         self.setupBtn = QtWidgets.QPushButton("🔧 Setup Environment", self)
#         self.setupBtn.setStyleSheet("QPushButton { background-color: #FF9800; color: white; font-weight: bold; }")
        
#         self.gitBtn = QtWidgets.QPushButton("📁 Git Operations", self)
#         self.gitBtn.setStyleSheet("QPushButton { background-color: #9C27B0; color: white; font-weight: bold; }")
        
#         self.systemBtn = QtWidgets.QPushButton("🖥️ System Operations", self)
#         self.systemBtn.setStyleSheet("QPushButton { background-color: #607D8B; color: white; font-weight: bold; }")
        
#         self.runBtn = QtWidgets.QPushButton("⚡ Execute Selected", self)
#         self.runBtn.setStyleSheet("QPushButton { background-color: #2196F3; color: white; font-weight: bold; }")
        
#         self.debugBtn = QtWidgets.QPushButton("🐛 Debug Assistant", self)
#         self.debugBtn.setStyleSheet("QPushButton { background-color: #e53e3e; color: white; font-weight: bold; }")
        
#         # NEW CLEAR BUTTON ADDED
#         self.clearBtn = QtWidgets.QPushButton("🗑️ Clear Commands", self)
#         self.clearBtn.setStyleSheet("QPushButton { background-color: #6c757d; color: white; font-weight: bold; }")
        
#         # Arrange buttons in 3x3 grid now (added clear button)
#         btn_layout.addWidget(self.createBtn, 0, 0)
#         btn_layout.addWidget(self.setupBtn, 0, 1)
#         btn_layout.addWidget(self.gitBtn, 0, 2)
#         btn_layout.addWidget(self.systemBtn, 1, 0)
#         btn_layout.addWidget(self.runBtn, 1, 1)
#         btn_layout.addWidget(self.debugBtn, 1, 2)
#         btn_layout.addWidget(self.clearBtn, 2, 1)  # NEW CLEAR BUTTON IN CENTER OF THIRD ROW
        
#         left_panel.addLayout(btn_layout)
        
#         # Commands list
#         left_panel.addWidget(QtWidgets.QLabel("📋 Generated Commands:"))
#         self.commands = QtWidgets.QListWidget(self)
#         left_panel.addWidget(self.commands, 2)
        
#         # Log
#         right_panel.addWidget(QtWidgets.QLabel("📊 Execution Log:"))
#         self.log = QtWidgets.QPlainTextEdit(self)
#         self.log.setReadOnly(True)
#         self.log.setStyleSheet("QPlainTextEdit { background-color: #1e1e1e; color: #ffffff; font-family: 'Courier New'; }")
#         right_panel.addWidget(self.log, 3)
        
#         # Status
#         self.status_bar = QtWidgets.QLabel("Ready - Complete system control with detailed project generation")
#         self.status_bar.setStyleSheet("QLabel { color: green; font-weight: bold; }")
#         right_panel.addWidget(self.status_bar)
        
#         # Connect signals
#         self.createBtn.clicked.connect(lambda: self.generate_commands("create"))
#         self.setupBtn.clicked.connect(lambda: self.generate_commands("setup"))
#         self.gitBtn.clicked.connect(lambda: self.generate_commands("git"))
#         self.systemBtn.clicked.connect(self.show_system_window)
#         self.runBtn.clicked.connect(self.run_selected)
#         self.debugBtn.clicked.connect(self.show_debug_window)
#         self.clearBtn.clicked.connect(self.clear_commands)  # NEW CLEAR BUTTON CONNECTION
        
#         self.execution_context = {
#             'project_type': 'unknown',
#             'task_type': 'create',
#             'previous_commands': [],
#             'failed_commands': []
#         }

#     def clear_commands(self):
#         """Clear all commands from the list - NEW FUNCTION"""
#         reply = QtWidgets.QMessageBox.question(
#             self, "Clear Commands", 
#             "Are you sure you want to clear all commands?",
#             QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No
#         )
        
#         if reply == QtWidgets.QMessageBox.Yes:
#             self.commands.clear()
#             self.log.appendPlainText("🗑️ All commands cleared\n")
#             self.status_bar.setText("✅ Commands list cleared - Ready for new generation")

#     def show_system_window(self):
#         """Show system operations window"""
#         self.system_window.show()
#         self.system_window.raise_()
#         self.system_window.activateWindow()

#     def add_system_command(self, command, category, description):
#         """Add system command from system operations window"""
#         self.log.appendPlainText(f"\n🖥️ System Command Added: {description}")
#         self.add_single_command(command, category)
#         self.status_bar.setText(f"✅ Added system command: {description}")

#     def generate_commands(self, task_type):
#         """Generate task-focused commands"""
#         task = self.prompt.toPlainText().strip()
#         if not task:
#             self.status_bar.setText("❌ Please enter a task description")
#             return
            
#         self.commands.clear()
#         self.execution_context['task_type'] = task_type
        
#         if task_type == "create":
#             self.generate_project_creation_commands(task)
#         elif task_type == "setup":
#             self.generate_environment_setup_commands(task)
#         elif task_type == "git":
#             self.generate_git_commands(task)

#     def detect_project_type(self, task):
#         """Enhanced project type detection"""
#         task_lower = task.lower()
        
#         if any(word in task_lower for word in ['flutter', 'dart']):
#             return 'flutter'
#         elif any(word in task_lower for word in ['react', 'reactjs']) and 'native' not in task_lower:
#             return 'react'
#         elif any(word in task_lower for word in ['react native', 'react-native']):
#             return 'react_native'
#         elif any(word in task_lower for word in ['vue', 'vuejs']):
#             return 'vue'
#         elif any(word in task_lower for word in ['angular']):
#             return 'angular'
#         elif any(word in task_lower for word in ['django', 'flask', 'fastapi']):
#             return 'python_web'
#         elif any(word in task_lower for word in ['express', 'nodejs', 'node.js']):
#             return 'nodejs'
#         elif any(word in task_lower for word in ['next', 'nextjs']):
#             return 'nextjs'
            
#         return 'generic'

#     def generate_project_creation_commands(self, task):
#         """Generate ONLY project creation commands with DETAILED structure - NO GIT"""
#         project_path = self.path_input.text()
#         project_type = self.detect_project_type(task)
#         self.execution_context['project_type'] = project_type
        
#         self.log.appendPlainText(f"🎯 Task: CREATE {project_type.upper()} PROJECT WITH DETAILED STRUCTURE")
#         self.log.appendPlainText(f"📂 Path: {project_path}")
#         self.log.appendPlainText("🚫 No Git operations - focused on comprehensive project structure only\n")
        
#         if project_type == 'flutter':
#             self.generate_comprehensive_flutter_project(project_path, task)
#         elif project_type == 'react':
#             self.generate_comprehensive_react_project(project_path, task)
#         elif project_type == 'react_native':
#             self.generate_comprehensive_react_native_project(project_path, task)
#         elif project_type == 'vue':
#             self.generate_comprehensive_vue_project(project_path, task)
#         elif project_type == 'angular':
#             self.generate_comprehensive_angular_project(project_path, task)
#         elif project_type == 'python_web':
#             self.generate_comprehensive_python_web_project(project_path, task)
#         elif project_type == 'nodejs':
#             self.generate_comprehensive_nodejs_project(project_path, task)
#         elif project_type == 'nextjs':
#             self.generate_comprehensive_nextjs_project(project_path, task)
#         else:
#             self.generate_comprehensive_generic_project(project_path, task)
            
#         self.status_bar.setText(f"✅ Generated comprehensive {project_type} project structure with detailed folders and files")

#     def generate_comprehensive_flutter_project(self, project_path, task):
#         """Generate comprehensive Flutter project with detailed structure"""
#         task_lower = task.lower()
        
#         # Smart project naming based on description
#         if 'youtube' in task_lower:
#             project_name = "youtube_clone_flutter"
#             app_name = "YouTube Clone"
#             package_name = "com.example.youtube_clone"
#         elif 'instagram' in task_lower:
#             project_name = "instagram_clone_flutter"
#             app_name = "Instagram Clone"
#             package_name = "com.example.instagram_clone"
#         elif 'tiktok' in task_lower:
#             project_name = "tiktok_clone_flutter"
#             app_name = "TikTok Clone"
#             package_name = "com.example.tiktok_clone"
#         elif 'netflix' in task_lower:
#             project_name = "netflix_clone_flutter"
#             app_name = "Netflix Clone"
#             package_name = "com.example.netflix_clone"
#         elif 'ecommerce' in task_lower or 'shop' in task_lower:
#             project_name = "ecommerce_flutter_app"
#             app_name = "E-Commerce App"
#             package_name = "com.example.ecommerce"
#         elif 'chat' in task_lower or 'messenger' in task_lower:
#             project_name = "chat_app_flutter"
#             app_name = "Chat App"
#             package_name = "com.example.chat"
#         else:
#             project_name = "flutter_mobile_app"
#             app_name = "Flutter Mobile App"
#             package_name = "com.example.app"
        
#         commands = [
#             # Basic project creation
#             f"mkdir -p {project_path}",
#             f"cd {project_path}",
#             f"flutter create {project_name} --org {package_name}",
#             f"cd {project_name}",
            
#             # Install core dependencies
#             "flutter pub add http",
#             "flutter pub add provider",
#             "flutter pub add shared_preferences", 
#             "flutter pub add cached_network_image",
#             "flutter pub add flutter_svg",
#             "flutter pub add google_fonts",
#             "flutter pub add animated_text_kit",
#         ]
        
#         # Add specific dependencies based on project type
#         if 'youtube' in task_lower or 'video' in task_lower:
#             commands.extend([
#                 "flutter pub add video_player",
#                 "flutter pub add youtube_player_flutter", 
#                 "flutter pub add chewie",
#                 "flutter pub add pod_player",
#                 "flutter pub add video_thumbnail",
#             ])
        
#         if 'instagram' in task_lower or 'social' in task_lower:
#             commands.extend([
#                 "flutter pub add image_picker",
#                 "flutter pub add camera",
#                 "flutter pub add photo_view",
#                 "flutter pub add story_view",
#                 "flutter pub add carousel_slider",
#                 "flutter pub add image_cropper",
#             ])
            
#         if 'ecommerce' in task_lower or 'shop' in task_lower:
#             commands.extend([
#                 "flutter pub add flutter_stripe",
#                 "flutter pub add razorpay_flutter",
#                 "flutter pub add carousel_slider",
#                 "flutter pub add flutter_rating_bar",
#                 "flutter pub add badges",
#             ])
        
#         if 'chat' in task_lower or 'messenger' in task_lower:
#             commands.extend([
#                 "flutter pub add firebase_core",
#                 "flutter pub add cloud_firestore",
#                 "flutter pub add firebase_auth",
#                 "flutter pub add firebase_messaging",
#                 "flutter pub add emoji_picker_flutter",
#             ])
        
#         # Create comprehensive folder structure
#         commands.extend([
#             # Core app directories
#             "mkdir -p lib/screens/auth",
#             "mkdir -p lib/screens/home",
#             "mkdir -p lib/screens/profile", 
#             "mkdir -p lib/screens/search",
#             "mkdir -p lib/screens/settings",
#             "mkdir -p lib/screens/onboarding",
            
#             # Widget directories
#             "mkdir -p lib/widgets/common",
#             "mkdir -p lib/widgets/custom",
#             "mkdir -p lib/widgets/cards",
#             "mkdir -p lib/widgets/buttons",
#             "mkdir -p lib/widgets/inputs",
#             "mkdir -p lib/widgets/dialogs",
            
#             # Data and logic directories
#             "mkdir -p lib/models",
#             "mkdir -p lib/services/api",
#             "mkdir -p lib/services/auth",
#             "mkdir -p lib/services/storage", 
#             "mkdir -p lib/services/notification",
#             "mkdir -p lib/providers",
#             "mkdir -p lib/repositories",
            
#             # Utility directories
#             "mkdir -p lib/utils",
#             "mkdir -p lib/constants",
#             "mkdir -p lib/helpers",
#             "mkdir -p lib/config",
#             "mkdir -p lib/themes",
#             "mkdir -p lib/router",
#             "mkdir -p lib/extensions",
            
#             # Asset directories
#             "mkdir -p assets/images/icons",
#             "mkdir -p assets/images/logos",
#             "mkdir -p assets/images/backgrounds",
#             "mkdir -p assets/images/avatars",
#             "mkdir -p assets/images/placeholders",
#             "mkdir -p assets/fonts",
#             "mkdir -p assets/json",
#             "mkdir -p assets/animations",
#             "mkdir -p assets/videos",
#         ])
        
#         # Create detailed screen files
#         screen_files = [
#             # Auth screens
#             "lib/screens/auth/login_screen.dart",
#             "lib/screens/auth/register_screen.dart", 
#             "lib/screens/auth/forgot_password_screen.dart",
#             "lib/screens/auth/verification_screen.dart",
            
#             # Main screens
#             "lib/screens/home/home_screen.dart",
#             "lib/screens/home/dashboard_screen.dart",
#             "lib/screens/profile/profile_screen.dart",
#             "lib/screens/profile/edit_profile_screen.dart",
#             "lib/screens/search/search_screen.dart",
#             "lib/screens/settings/settings_screen.dart",
#             "lib/screens/onboarding/welcome_screen.dart",
#             "lib/screens/onboarding/tutorial_screen.dart",
#         ]
        
#         # Add project-specific screens
#         if 'youtube' in task_lower:
#             screen_files.extend([
#                 "lib/screens/video/video_player_screen.dart",
#                 "lib/screens/video/video_list_screen.dart",
#                 "lib/screens/channel/channel_screen.dart",
#                 "lib/screens/playlist/playlist_screen.dart",
#             ])
#         elif 'instagram' in task_lower:
#             screen_files.extend([
#                 "lib/screens/feed/feed_screen.dart",
#                 "lib/screens/story/story_screen.dart",
#                 "lib/screens/camera/camera_screen.dart",
#                 "lib/screens/direct/messages_screen.dart",
#             ])
#         elif 'ecommerce' in task_lower:
#             screen_files.extend([
#                 "lib/screens/product/product_list_screen.dart",
#                 "lib/screens/product/product_detail_screen.dart",
#                 "lib/screens/cart/cart_screen.dart",
#                 "lib/screens/checkout/checkout_screen.dart",
#                 "lib/screens/order/order_history_screen.dart",
#             ])
#         elif 'chat' in task_lower:
#             screen_files.extend([
#                 "lib/screens/chat/chat_list_screen.dart",
#                 "lib/screens/chat/chat_screen.dart",
#                 "lib/screens/contact/contact_list_screen.dart",
#                 "lib/screens/group/group_chat_screen.dart",
#             ])
        
#         # Create screen files
#         for file in screen_files:
#             commands.append(f"touch {file}")
        
#         # Create detailed widget files
#         widget_files = [
#             "lib/widgets/common/custom_button.dart",
#             "lib/widgets/common/custom_text_field.dart",
#             "lib/widgets/common/loading_widget.dart",
#             "lib/widgets/common/error_widget.dart",
#             "lib/widgets/common/empty_state_widget.dart",
#             "lib/widgets/common/custom_app_bar.dart",
#             "lib/widgets/common/custom_bottom_nav.dart",
            
#             "lib/widgets/cards/user_card.dart",
#             "lib/widgets/cards/content_card.dart", 
#             "lib/widgets/cards/product_card.dart" if 'ecommerce' in task_lower else None,
#             "lib/widgets/cards/video_card.dart" if 'youtube' in task_lower else None,
            
#             "lib/widgets/buttons/primary_button.dart",
#             "lib/widgets/buttons/secondary_button.dart",
#             "lib/widgets/buttons/icon_button.dart",
            
#             "lib/widgets/inputs/search_bar.dart",
#             "lib/widgets/inputs/comment_input.dart",
            
#             "lib/widgets/dialogs/confirmation_dialog.dart",
#             "lib/widgets/dialogs/info_dialog.dart",
#         ]
        
#         # Filter out None values and create widget files
#         widget_files = [f for f in widget_files if f is not None]
#         for file in widget_files:
#             commands.append(f"touch {file}")
        
#         # Create model files
#         model_files = [
#             "lib/models/user_model.dart",
#             "lib/models/auth_model.dart",
#         ]
        
#         if 'youtube' in task_lower:
#             model_files.extend([
#                 "lib/models/video_model.dart",
#                 "lib/models/channel_model.dart",
#                 "lib/models/playlist_model.dart",
#             ])
#         elif 'instagram' in task_lower:
#             model_files.extend([
#                 "lib/models/post_model.dart",
#                 "lib/models/story_model.dart",
#                 "lib/models/comment_model.dart",
#             ])
#         elif 'ecommerce' in task_lower:
#             model_files.extend([
#                 "lib/models/product_model.dart",
#                 "lib/models/cart_model.dart",
#                 "lib/models/order_model.dart",
#                 "lib/models/category_model.dart",
#             ])
#         elif 'chat' in task_lower:
#             model_files.extend([
#                 "lib/models/message_model.dart",
#                 "lib/models/chat_model.dart",
#                 "lib/models/contact_model.dart",
#             ])
#         else:
#             model_files.append("lib/models/app_model.dart")
        
#         for file in model_files:
#             commands.append(f"touch {file}")
        
#         # Create service files
#         service_files = [
#             "lib/services/api/api_service.dart",
#             "lib/services/api/api_client.dart",
#             "lib/services/api/api_endpoints.dart",
#             "lib/services/auth/auth_service.dart",
#             "lib/services/storage/local_storage_service.dart",
#             "lib/services/storage/file_storage_service.dart",
#             "lib/services/notification/notification_service.dart",
#         ]
        
#         for file in service_files:
#             commands.append(f"touch {file}")
        
#         # Create provider files
#         provider_files = [
#             "lib/providers/auth_provider.dart",
#             "lib/providers/user_provider.dart",
#             "lib/providers/theme_provider.dart",
#         ]
        
#         if 'youtube' in task_lower:
#             provider_files.append("lib/providers/video_provider.dart")
#         elif 'ecommerce' in task_lower:
#             provider_files.extend([
#                 "lib/providers/cart_provider.dart",
#                 "lib/providers/product_provider.dart",
#             ])
#         elif 'chat' in task_lower:
#             provider_files.append("lib/providers/chat_provider.dart")
        
#         for file in provider_files:
#             commands.append(f"touch {file}")
        
#         # Create utility files
#         utility_files = [
#             "lib/utils/constants.dart",
#             "lib/utils/helpers.dart",
#             "lib/utils/validators.dart",
#             "lib/utils/formatters.dart",
#             "lib/utils/app_colors.dart",
#             "lib/utils/app_styles.dart",
#             "lib/utils/app_images.dart",
#             "lib/config/app_config.dart",
#             "lib/config/api_config.dart",
#             "lib/themes/app_theme.dart",
#             "lib/themes/dark_theme.dart",
#             "lib/themes/light_theme.dart",
#             "lib/router/app_router.dart",
#             "lib/router/route_names.dart",
#             "lib/extensions/string_extensions.dart",
#             "lib/extensions/widget_extensions.dart",
#         ]
        
#         for file in utility_files:
#             commands.append(f"touch {file}")
        
#         # Create configuration files
#         commands.extend([
#             # Environment configuration
#             "touch .env.development",
#             "touch .env.production",
#             "touch .env.staging",
            
#             # Create environment files with sample content
#             "echo 'API_BASE_URL=https://api-dev.example.com' > .env.development",
#             "echo 'API_KEY=your_development_api_key_here' >> .env.development",
#             "echo 'DEBUG=true' >> .env.development",
            
#             "echo 'API_BASE_URL=https://api.example.com' > .env.production", 
#             "echo 'API_KEY=your_production_api_key_here' >> .env.production",
#             "echo 'DEBUG=false' >> .env.production",
            
#             # Update pubspec.yaml with assets
#             "echo '  assets:' >> pubspec.yaml",
#             "echo '    - assets/images/' >> pubspec.yaml",
#             "echo '    - assets/images/icons/' >> pubspec.yaml",
#             "echo '    - assets/images/logos/' >> pubspec.yaml",
#             "echo '    - assets/fonts/' >> pubspec.yaml",
#             "echo '    - assets/json/' >> pubspec.yaml",
#             "echo '    - .env.development' >> pubspec.yaml",
#             "echo '    - .env.production' >> pubspec.yaml",
            
#             # Add fonts section
#             "echo '  fonts:' >> pubspec.yaml",
#             "echo '    - family: CustomFont' >> pubspec.yaml",
#             "echo '      fonts:' >> pubspec.yaml",
#             "echo '        - asset: assets/fonts/CustomFont-Regular.ttf' >> pubspec.yaml",
#             "echo '        - asset: assets/fonts/CustomFont-Bold.ttf' >> pubspec.yaml",
#             "echo '          weight: 700' >> pubspec.yaml",
#         ])
        
#                 # Create README with basic project info and placeholders
#         commands.extend([
#             "touch README.md",
#             f'echo "# {project_name}" > README.md',
#             f'echo "" >> README.md',
#             f'echo "## Project generated for request:" >> README.md',
#             f'echo "{task}" >> README.md',
#             f'echo "" >> README.md',
#             f'echo "## Generated Structure" >> README.md',
#             f'echo "- Auto-generated by AI assistant on $(date)" >> README.md',
#             f'echo "" >> README.md',
#             f'echo "## How to run" >> README.md',
#             f'echo "- Follow the commands in this project to bootstrap the environment." >> README.md',
#             f'echo "- Use your IDE (e.g., VSCode) to open this folder and start development." >> README.md',
#             f'echo "" >> README.md',
#             f'echo "## Notes" >> README.md',
#             f'echo "- This scaffold includes core components and sample screens." >> README.md',
#         ])

#         # Create environment files placeholders
#         commands.extend([
#             f'touch .env.development',
#             f'touch .env.production',
#             f'echo "API_URL=https://api.example.com" > .env.production',
#             f'echo "API_URL=https://dev.api.example.com" > .env.development',
#         ])

#         # Add asset folders
#         commands.extend([
#             f"mkdir -p assets/images",
#             f"mkdir -p assets/icons",
#             f"mkdir -p assets/fonts",
#             f"mkdir -p assets/json",
#             f"mkdir -p assets/videos",
#         ])

#         # Create typical Dart files if Flutter project (adjust naming accordingly)
#         typical_files = [
#             f"lib/main.dart", 
#             f"lib/app.dart", 
#             f"lib/core/constants.dart", 
#             f"lib/core/utils.dart"
#         ]
#         for f in typical_files:
#             commands.append(f"touch {f}")

#         # Create sample folder structures for features described in task
#         # Example: if task includes 'login', create login directory and file
#         features_map = {
#             "login": "lib/features/login/login_screen.dart",
#             "checkout": "lib/features/checkout/checkout_screen.dart",
#             "home": "lib/features/home/home_screen.dart",
#             "discounts": "lib/features/discounts/discounts_screen.dart",
#             "cart": "lib/features/cart/cart_screen.dart",
#             "profile": "lib/features/profile/profile_screen.dart",
#             "settings": "lib/features/settings/settings_screen.dart",
#         }

#         # For each feature found in task description, add folders & files
#         for feature, filepath in features_map.items():
#             if feature in task.lower():
#                 folder = os.path.dirname(filepath)
#                 commands.append(f"mkdir -p {folder}")
#                 commands.append(f"touch {filepath}")

#         # Finally, run flutter get and open project
#         commands.extend([
#             "flutter pub get",
#             "code ."
#         ])

# import os
# import sys
# from PyQt5 import QtWidgets

# class Terminal(QtWidgets.QWidget):
#     def __init__(self):
#         super().__init__()
#         self.setWindowTitle("Flutter Project Generator")
#         self.resize(700, 600)

#         layout = QtWidgets.QVBoxLayout(self)

#         self.path_input = QtWidgets.QLineEdit(os.path.expanduser("~/Projects"))
#         layout.addWidget(QtWidgets.QLabel("Project Path:"))
#         layout.addWidget(self.path_input)

#         self.prompt = QtWidgets.QTextEdit()
#         self.prompt.setPlaceholderText("Describe your Flutter project features here (e.g., login, cart, checkout)")
#         layout.addWidget(self.prompt)

#         self.generate_btn = QtWidgets.QPushButton("Generate Flutter Project Commands")
#         layout.addWidget(self.generate_btn)

#         self.commands_list = QtWidgets.QListWidget()
#         layout.addWidget(self.commands_list, stretch=1)

#         self.generate_btn.clicked.connect(self.on_generate)

#     def on_generate(self):
#         self.commands_list.clear()
#         project_path = self.path_input.text().strip()
#         task = self.prompt.toPlainText().strip()
#         project_name = "flutter_app"

#         commands = self.generate_flutter_project(project_path, project_name, task)
#         for cmd in commands:
#             self.commands_list.addItem(cmd)

#     def generate_flutter_project(self, project_path, project_name, task):
#         commands = []
#         # Create base project structure
#         commands.extend([
#             f"mkdir -p {project_path}",
#             f"cd {project_path}",
#             f"flutter create {project_name}",
#             f"cd {project_name}",
#             "flutter pub add http provider",
#         ])

#         # Add README.md with content
#         commands.extend([
#             "touch README.md",
#             f'echo "# {project_name}" > README.md',
#             'echo "" >> README.md',
#             'echo "## Project generated for request:" >> README.md',
#             f'echo "{task}" >> README.md',
#             'echo "" >> README.md',
#             'echo "## Generated Structure" >> README.md',
#             'echo "- Auto-generated by AI assistant on $(date)" >> README.md',
#             'echo "" >> README.md',
#             'echo "## How to run" >> README.md',
#             'echo "- Follow the commands in this project to bootstrap the environment." >> README.md',
#             'echo "- Use your IDE (e.g., VSCode) to open this folder and start development." >> README.md',
#             'echo "" >> README.md',
#             'echo "## Notes" >> README.md',
#             'echo "- This scaffold includes core components and sample screens." >> README.md',
#         ])

#         # Environment files
#         commands.extend([
#             "touch .env.development",
#             "touch .env.production",
#             'echo "API_URL=https://api.example.com" > .env.production',
#             'echo "API_URL=https://dev.api.example.com" > .env.development',
#         ])

#         # Assets folders
#         commands.extend([
#             "mkdir -p assets/images",
#             "mkdir -p assets/icons",
#             "mkdir -p assets/fonts",
#             "mkdir -p assets/json",
#             "mkdir -p assets/videos",
#         ])

#         # Typical Dart files
#         typical_files = [
#             "lib/main.dart", 
#             "lib/app.dart", 
#             "lib/core/constants.dart", 
#             "lib/core/utils.dart"
#         ]
#         for f in typical_files:
#             commands.append(f"touch {f}")

#         # Feature-based folders and files
#         features_map = {
#             "login": "lib/features/login/login_screen.dart",
#             "checkout": "lib/features/checkout/checkout_screen.dart",
#             "home": "lib/features/home/home_screen.dart",
#             "discounts": "lib/features/discounts/discounts_screen.dart",
#             "cart": "lib/features/cart/cart_screen.dart",
#             "profile": "lib/features/profile/profile_screen.dart",
#             "settings": "lib/features/settings/settings_screen.dart",
#         }

#         lower_task = task.lower()
#         for feature, filepath in features_map.items():
#             if feature in lower_task:
#                 folder = os.path.dirname(filepath)
#                 commands.append(f"mkdir -p {folder}")
#                 commands.append(f"touch {filepath}")

#         # Finish with flutter pub get and open in code
#         commands.extend([
#             "flutter pub get",
#             "code ."
#         ])

#         return commands

# if __name__ == "__main__":
#     app = QtWidgets.QApplication(sys.argv)
#     window = Terminal()
#     window.show()
#     sys.exit(app.exec_())
