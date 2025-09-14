import os, yaml, sys, threading
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image
import pytesseract, requests, keyboard, pyperclip
import argostranslate.package, argostranslate.translate

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
with open(CONF, "r") as f:
    cfg = yaml.safe_load(f)

SERVICE = "http://127.0.0.1:8755"

class TrayApp(QtWidgets.QSystemTrayIcon):
    def __init__(self, icon, parent=None):
        super().__init__(icon, parent)
        
        # Keep strong references to prevent garbage collection
        self.menu = QtWidgets.QMenu()
        self.ocr_action = QtWidgets.QAction("OCR Selection", self)
        self.ask_action = QtWidgets.QAction("Circle-to-Ask (OCR + LLM)", self)
        self.tr_action = QtWidgets.QAction("Translate Selection", self)
        self.quit_action = QtWidgets.QAction("Quit", self)
        
        # Add actions to menu
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action)
        self.menu.addAction(self.tr_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        # Connect signals
        self.ocr_action.triggered.connect(self.ocr_flow)
        self.ask_action.triggered.connect(self.ask_flow)
        self.tr_action.triggered.connect(self.translate_clip)
        self.quit_action.triggered.connect(self.quit_app)
        
        # Set context menu
        self.setContextMenu(self.menu)
        
        # Try to set up hotkeys (may fail without root)
        try:
            hk = cfg["overlay"]["hotkeys"]
            threading.Thread(target=lambda: keyboard.add_hotkey(hk["ocr"], self.ocr_flow), daemon=True).start()
            threading.Thread(target=lambda: keyboard.add_hotkey(hk["ask"], self.ask_flow), daemon=True).start()
            threading.Thread(target=lambda: keyboard.add_hotkey(hk["translate"], self.translate_clip), daemon=True).start()
        except Exception as e:
            print(f"Hotkeys disabled (need root): {e}")

    def quit_app(self):
        QtWidgets.QApplication.quit()

    def ocr_flow(self):
        QtWidgets.QMessageBox.information(None, "OCR", "OCR Selection clicked!\n\nThis is a test - implement screen capture here.")

    def ask_flow(self):
        text = "Sample text for testing"
        q, ok = QtWidgets.QInputDialog.getText(None, "Ask", "Question about the text:")
        if not ok: return
        try:
            r = requests.post("http://127.0.0.1:8755/ask", json={"question": q, "context": text}, timeout=30)
            ans = r.json().get("answer", "")
        except Exception as e:
            ans = f"[error] {e}"
        QtWidgets.QMessageBox.information(None, "Answer", ans)

    def translate_clip(self):
        fr = cfg["translate"]["from"]
        to = cfg["translate"]["to"]
        try:
            text = pyperclip.paste()
            if not text:
                QtWidgets.QMessageBox.information(None, "Translate", "Clipboard empty.")
                return
            # Simple test translation (implement Argos here)
            QtWidgets.QMessageBox.information(None, "Translate", f"Would translate: {text[:50]}...")
        except Exception as e:
            QtWidgets.QMessageBox.information(None, "Translate", f"Error: {e}")

def main():
    app = QtWidgets.QApplication(sys.argv)
    
    # Prevent app from quitting when windows close
    app.setQuitOnLastWindowClosed(False)
    
    # Create tray with a standard icon
    icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
    tray = TrayApp(icon)
    tray.setToolTip("AI Skin Tools")
    
    # Show tray
    if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
        QtWidgets.QMessageBox.critical(None, "Systray", "System tray is not available.")
        sys.exit(1)
    
    tray.show()
    
    # Keep reference to prevent garbage collection
    app.tray_instance = tray
    
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
