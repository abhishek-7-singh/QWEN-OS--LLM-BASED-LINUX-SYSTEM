#!/usr/bin/env python3

import sys
from PyQt5.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QAction
from PyQt5.QtGui import QIcon

class FixedTrayApp:
    """A fixed system tray icon that stays visible without executing commands"""
    
    def __init__(self):
        # Create QApplication - crucial for tray functionality
        self.app = QApplication(sys.argv)
        
        # CRITICAL: Prevent app from closing when no windows are visible
        self.app.setQuitOnLastWindowClosed(False)
        
        # Create tray icon with built-in system icon (always available)
        icon = self.app.style().standardIcon(self.app.style().SP_ComputerIcon)
        self.tray = QSystemTrayIcon(icon)
        
        # Create menu (required for right-click functionality)
        self.menu = QMenu()
        
        # Add minimal menu items (no functionality - just labels)
        status_action = QAction("🔧 System Status: Active", self.menu)
        status_action.setEnabled(False)  # Disabled = no action when clicked
        
        info_action = QAction("ℹ️ Info: Fixed Tray v1.0", self.menu)
        info_action.setEnabled(False)
        
        separator = self.menu.addSeparator()
        
        # Only add quit option that actually works
        quit_action = QAction("❌ Quit", self.menu)
        quit_action.triggered.connect(self.quit_app)
        
        # Build menu
        self.menu.addAction(status_action)
        self.menu.addAction(info_action)
        self.menu.addSeparator()
        self.menu.addAction(quit_action)
        
        # Attach menu to tray
        self.tray.setContextMenu(self.menu)
        self.tray.setToolTip("Fixed Tray Icon - Right-click to view")
        
        # Show tray icon
        self.tray.show()
        
        # CRITICAL: Keep references to prevent garbage collection
        self.app.tray_ref = self.tray
        self.app.menu_ref = self.menu
        
        print("✅ Fixed tray icon created - should be visible in system tray")
        print("Right-click the tray icon to see menu (no commands will execute)")
    
    def quit_app(self):
        """Only functional action - quit the application"""
        print("Quitting fixed tray application...")
        self.tray.hide()
        self.app.quit()
    
    def run(self):
        """Start the application event loop"""
        print("Starting fixed tray event loop...")
        return self.app.exec_()

def main():
    """Main entry point"""
    try:
        # Check if system tray is available
        app_check = QApplication(sys.argv)
        if not QSystemTrayIcon.isSystemTrayAvailable():
            print("❌ System tray is not available on this desktop environment")
            return 1
        app_check.quit()
        
        # Create and run fixed tray app
        fixed_tray = FixedTrayApp()
        return fixed_tray.run()
        
    except Exception as e:
        print(f"❌ Error: {e}")
        return 1

if __name__ == '__main__':
    sys.exit(main())
