import sys
from PyQt5 import QtWidgets, QtGui

def main():
    print("Starting basic tray test...")
    app = QtWidgets.QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    # Check if tray is available
    if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
        print("ERROR: System tray not available!")
        return 1
    
    # Create tray icon
    icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
    tray = QtWidgets.QSystemTrayIcon(icon)
    
    # Create menu with debug
    menu = QtWidgets.QMenu()
    
    test_action = QtWidgets.QAction("Test Action")
    test_action.triggered.connect(lambda: print("Test action clicked!"))
    menu.addAction(test_action)
    
    quit_action = QtWidgets.QAction("Quit")
    quit_action.triggered.connect(lambda: (print("Quitting..."), app.quit()))
    menu.addAction(quit_action)
    
    tray.setContextMenu(menu)
    tray.setToolTip("Basic Test Tray")
    tray.show()
    
    print("Tray icon should be visible. Right-click to test.")
    return app.exec_()

if __name__ == "__main__":
    sys.exit(main())
