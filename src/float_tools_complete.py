import os, yaml, sys, threading
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image, ImageGrab
import pytesseract, requests, pyperclip
import argostranslate.package, argostranslate.translate

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
with open(CONF, "r") as f:
    cfg = yaml.safe_load(f)

class ScreenSelector(QtWidgets.QWidget):
    """Overlay widget for selecting screen regions"""
    
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.begin = QtCore.QPoint()
        self.end = QtCore.QPoint()
        
        # Make fullscreen overlay
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Tool)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setWindowState(QtCore.Qt.WindowFullScreen)
        self.setCursor(QtCore.Qt.CrossCursor)

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.setPen(QtGui.QPen(QtGui.QColor(255, 0, 0), 3))
        painter.setBrush(QtGui.QBrush(QtGui.QColor(0, 0, 0, 50)))
        
        # Draw selection rectangle
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end)
            painter.drawRect(rect.normalized())

    def mousePressEvent(self, event):
        self.begin = event.pos()
        self.end = event.pos()
        self.update()

    def mouseMoveEvent(self, event):
        self.end = event.pos()
        self.update()

    def mouseReleaseEvent(self, event):
        self.end = event.pos()
        
        # Get selection rectangle
        rect = QtCore.QRect(self.begin, self.end).normalized()
        if rect.width() > 10 and rect.height() > 10:
            # Capture the selected area
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
            
            # Convert to PIL Image
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            buffer = qimg.bits().asstring(qimg.byteCount())
            pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
            
            # Call the callback with the captured image
            self.callback(pil_image)
        
        self.close()

class TrayApp(QtWidgets.QSystemTrayIcon):
    def __init__(self):
        app = QtWidgets.QApplication.instance()
        icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        super().__init__(icon)
        
        # Create menu
        self.menu = QtWidgets.QMenu()
        
        self.ocr_action = QtWidgets.QAction("OCR Selection", self)
        self.ask_action = QtWidgets.QAction("Circle to Search", self) 
        self.translate_action = QtWidgets.QAction("Translate Clipboard", self)
        self.quit_action = QtWidgets.QAction("Quit", self)
        
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action)
        self.menu.addAction(self.translate_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        # Connect signals
        self.ocr_action.triggered.connect(self.start_ocr_selection)
        self.ask_action.triggered.connect(self.start_circle_search)
        self.translate_action.triggered.connect(self.translate_clipboard)
        self.quit_action.triggered.connect(self.quit_app)
        
        self.setContextMenu(self.menu)
        self.setToolTip("AI Overlay Tools - Right-click for options")

    def start_ocr_selection(self):
        """Start OCR selection mode"""
        print("Starting OCR selection...")
        self.selector = ScreenSelector(self.process_ocr)
        self.selector.show()

    def process_ocr(self, image):
        """Process OCR on captured image"""
        try:
            # Extract text using OCR
            text = pytesseract.image_to_string(image).strip()
            
            if text:
                # Copy to clipboard
                pyperclip.copy(text)
                QtWidgets.QMessageBox.information(None, "OCR Complete", 
                    f"Text extracted and copied to clipboard:\n\n{text[:200]}{'...' if len(text) > 200 else ''}")
            else:
                QtWidgets.QMessageBox.warning(None, "OCR Result", "No text found in the selected area.")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "OCR Error", f"OCR failed: {str(e)}")

    def start_circle_search(self):
        """Start Circle to Search mode"""
        print("Starting Circle to Search...")
        self.selector = ScreenSelector(self.process_circle_search)
        self.selector.show()

    def process_circle_search(self, image):
        """Process Circle to Search on captured image"""
        try:
            # Extract text using OCR
            text = pytesseract.image_to_string(image).strip()
            
            if not text:
                QtWidgets.QMessageBox.warning(None, "No Text", "No text found in the selected area.")
                return
            
            # Ask user for question
            question, ok = QtWidgets.QInputDialog.getText(None, "Circle to Search", 
                f"Text found: {text[:100]}{'...' if len(text) > 100 else ''}\n\nWhat would you like to ask about this text?")
            
            if not ok or not question.strip():
                return
            
            # Send to AI assistant
            try:
                response = requests.post("http://127.0.0.1:8755/ask", 
                    json={"question": question, "context": text}, timeout=30)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer received")
                    
                    # Show answer in a dialog
                    msg_box = QtWidgets.QMessageBox()
                    msg_box.setWindowTitle("AI Assistant Answer")
                    msg_box.setText(f"Question: {question}")
                    msg_box.setDetailedText(f"Context: {text}\n\nAnswer: {answer}")
                    msg_box.setInformativeText(answer[:300] + ("..." if len(answer) > 300 else ""))
                    msg_box.exec_()
                else:
                    QtWidgets.QMessageBox.critical(None, "AI Error", "Failed to get response from AI assistant")
                    
            except requests.RequestException as e:
                QtWidgets.QMessageBox.critical(None, "Connection Error", 
                    f"Could not connect to AI assistant: {str(e)}\n\nMake sure the assistant service is running.")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Error", f"Circle to Search failed: {str(e)}")

    def translate_clipboard(self):
        """Translate clipboard text"""
        try:
            text = pyperclip.paste()
            if not text.strip():
                QtWidgets.QMessageBox.warning(None, "No Text", "Clipboard is empty.")
                return
            
            # Ensure Argos translation models are available
            fr = cfg["translate"]["from"]
            to = cfg["translate"]["to"]
            
            # Check if language pair is installed
            argostranslate.package.update_package_index()
            installed = {(p.from_code, p.to_code) for p in argostranslate.package.get_installed_packages()}
            
            if (fr, to) not in installed:
                # Try to install the language pair
                available = argostranslate.package.get_available_packages()
                for package in available:
                    if package.from_code == fr and package.to_code == to:
                        path = package.download()
                        argostranslate.package.install_from_path(path)
                        break
                else:
                    QtWidgets.QMessageBox.critical(None, "Translation Error", 
                        f"Translation from {fr} to {to} is not available.")
                    return
            
            # Translate
            translated = argostranslate.translate.translate(text, fr, to)
            
            # Copy back to clipboard
            pyperclip.copy(translated)
            
            QtWidgets.QMessageBox.information(None, "Translation Complete", 
                f"Original ({fr}): {text[:100]}{'...' if len(text) > 100 else ''}\n\n"
                f"Translated ({to}): {translated[:100]}{'...' if len(translated) > 100 else ''}\n\n"
                f"Translation copied to clipboard!")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Translation Error", f"Translation failed: {str(e)}")

    def quit_app(self):
        self.hide()
        QtWidgets.QApplication.quit()

def main():
    app = QtWidgets.QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    # Check system tray availability
    if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
        QtWidgets.QMessageBox.critical(None, "System Tray", 
            "System tray is not available on this desktop environment.")
        sys.exit(1)
    
    # Create and show tray
    tray = TrayApp()
    tray.show()
    
    # Keep reference
    app.tray_instance = tray
    
    # Show startup notification
    tray.showMessage("AI Overlay Started", "Right-click the tray icon to access OCR and AI features!", 
                     QtWidgets.QSystemTrayIcon.Information, 3000)
    
    print("AI Overlay Tools started. Right-click the system tray icon to use features.")
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
