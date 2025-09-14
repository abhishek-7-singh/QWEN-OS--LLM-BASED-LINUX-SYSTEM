import os, yaml, sys
from PyQt5 import QtWidgets, QtGui, QtCore
import requests, pyperclip

# Global variables to prevent garbage collection
app = None
tray = None

class TrayApplication:
    def __init__(self):
        # Load config
        BASE = os.path.dirname(os.path.abspath(__file__))
        CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
        with open(CONF, "r") as f:
            self.cfg = yaml.safe_load(f)
        
        # Create application
        self.app = QtWidgets.QApplication(sys.argv)
        self.app.setQuitOnLastWindowClosed(False)
        
        # Check tray availability
        if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
            QtWidgets.QMessageBox.critical(None, "System Tray", 
                "System tray is not available on this desktop environment.")
            sys.exit(1)
        
        # Create tray icon
        icon = self.app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        self.tray = QtWidgets.QSystemTrayIcon(icon, self.app)
        
        # Create menu
        self.menu = QtWidgets.QMenu()
        
        # Add actions
        self.ocr_action = QtWidgets.QAction("OCR Selection", self.menu)
        self.ask_action = QtWidgets.QAction("Circle-to-Ask", self.menu) 
        self.translate_action = QtWidgets.QAction("Translate Clipboard", self.menu)
        self.quit_action = QtWidgets.QAction("Quit", self.menu)
        
        # Connect signals
        self.ocr_action.triggered.connect(self.test_ocr)
        self.ask_action.triggered.connect(self.test_ask)
        self.translate_action.triggered.connect(self.test_translate)
        self.quit_action.triggered.connect(self.quit_app)
        
        # Build menu
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action)
        self.menu.addAction(self.translate_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        # Set context menu and show
        self.tray.setContextMenu(self.menu)
        self.tray.setToolTip("AI Overlay Tools")
        self.tray.show()
        
        # Show startup message
        self.tray.showMessage("AI Overlay", "Right-click the tray icon to access features", 
                             QtWidgets.QSystemTrayIcon.Information, 3000)
    
    def test_ocr(self):
        QtWidgets.QMessageBox.information(None, "OCR Test", "OCR Selection activated!")
    
    def test_ask(self):
        text, ok = QtWidgets.QInputDialog.getText(None, "Ask AI", "Enter your question:")
        if ok and text:
            QtWidgets.QMessageBox.information(None, "AI Response", f"You asked: {text}")
    
    def test_translate(self):
        text = pyperclip.paste() or "No clipboard content"
        QtWidgets.QMessageBox.information(None, "Translate", f"Would translate: {text[:50]}...")
    
    def quit_app(self):
        self.tray.hide()
        self.app.quit()
    
    def run(self):
        return self.app.exec_()

def main():
    global app, tray
    try:
        tray_app = TrayApplication()
        app = tray_app.app
        tray = tray_app.tray
        return tray_app.run()
    except Exception as e:
        print(f"Error starting tray application: {e}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
