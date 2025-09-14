import sys
from PyQt5.QtWidgets import QApplication, QSystemTrayIcon, QMenu, QAction, QMessageBox
from PyQt5.QtGui import QIcon

def main():
    app = QApplication(sys.argv)
    
    # Critical: Don't quit when no windows visible
    app.setQuitOnLastWindowClosed(False)
    
    # Check if tray is available
    if not QSystemTrayIcon.isSystemTrayAvailable():
        QMessageBox.critical(None, "System Tray", "System tray is not available.")
        sys.exit(1)
    
    # Create tray with default icon
    tray = QSystemTrayIcon()
    tray.setIcon(app.style().standardIcon(app.style().SP_ComputerIcon))
    tray.setToolTip("Test Tray App")
    
    # Create menu
    menu = QMenu()
    
    test_action = QAction("Test Action", None)
    test_action.triggered.connect(lambda: print("Test clicked!"))
    menu.addAction(test_action)
    
    quit_action = QAction("Quit", None)
    quit_action.triggered.connect(app.quit)
    menu.addAction(quit_action)
    
    # Set menu and show tray
    tray.setContextMenu(menu)
    tray.show()
    
    # Show confirmation
    print("Tray icon should be visible. Look for computer icon in system tray.")
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
