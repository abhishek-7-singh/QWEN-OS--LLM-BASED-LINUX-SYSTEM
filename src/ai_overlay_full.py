#!/usr/bin/env python3

import os
import sys
import logging
import requests
import pyperclip
import yaml
import numpy as np
from PIL import Image, ImageOps, ImageEnhance, ImageFilter
import pytesseract
import argostranslate.package
import argostranslate.translate
from PyQt5 import QtWidgets, QtGui, QtCore

# Configuration
BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")

try:
    with open(CONF, "r") as f:
        cfg = yaml.safe_load(f)
except FileNotFoundError:
    cfg = {
        "translate": {"from": "en", "to": "hi"},
        "overlay": {"hotkeys": {"ocr": "ctrl+alt+o", "ask": "ctrl+alt+s", "translate": "ctrl+alt+t"}}
    }

# Logging setup
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler(os.path.expanduser("~/aios_overlay.log"))
    ]
)
logger = logging.getLogger(__name__)

def enhanced_preprocess_for_ocr(image):
    """Enhanced OCR preprocessing"""
    try:
        if image.mode != 'L':
            image = ImageOps.grayscale(image)
        
        w, h = image.size
        image = image.resize((w * 3, h * 3), Image.LANCZOS)
        
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(3.0)
        
        threshold = 150
        image = image.point(lambda p: 255 if p > threshold else 0, '1')
        
        image = image.filter(ImageFilter.MedianFilter(3))
        return image
    except Exception as e:
        logger.error(f"OCR preprocessing failed: {e}")
        return image

class ScreenSelector(QtWidgets.QWidget):
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.begin = QtCore.QPoint()
        self.end = QtCore.QPoint()
        
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Tool)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setWindowState(QtCore.Qt.WindowFullScreen)
        self.setCursor(QtCore.Qt.CrossCursor)

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 120))
        
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end).normalized()
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
            painter.fillRect(rect, QtCore.Qt.transparent)
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
            painter.setPen(QtGui.QPen(QtGui.QColor(0, 255, 0), 3))
            painter.drawRect(rect)

    def mousePressEvent(self, event):
        self.begin = event.pos()
        self.end = event.pos()
        self.update()

    def mouseMoveEvent(self, event):
        self.end = event.pos()
        self.update()

    def mouseReleaseEvent(self, event):
        self.end = event.pos()
        rect = QtCore.QRect(self.begin, self.end).normalized()
        
        if rect.width() < 20 or rect.height() < 10:
            QtWidgets.QMessageBox.information(None, "Selection Too Small", "Please select a larger area.")
            self.close()
            return
        
        try:
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
            
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            buffer = qimg.bits().asstring(qimg.byteCount())
            pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
            
            logger.info(f"Captured area: {w}x{h} pixels")
            self.callback(pil_image)
            
        except Exception as e:
            logger.error(f"Screen capture failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Capture Error", f"Failed to capture screen: {str(e)}")
        
        self.close()

class CompleteAIOverlay(QtWidgets.QSystemTrayIcon):
    def __init__(self):
        app = QtWidgets.QApplication.instance()
        icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        super().__init__(icon)
        
        logger.info("Creating AI overlay with all features...")
        self.setup_complete_menu()
        self.setToolTip("AI Overlay Tools - Right-click for OCR, Search & Translation")

    def setup_complete_menu(self):
        """Setup complete menu with all AI features"""
        self.menu = QtWidgets.QMenu()
        
        # Main AI features
        self.ocr_action = QtWidgets.QAction("📝 OCR Selection", self)
        self.ask_action = QtWidgets.QAction("🔍 Circle to Search", self)
        self.translate_action = QtWidgets.QAction("🌐 Translate Clipboard", self)
        
        # Utility features
        self.test_action = QtWidgets.QAction("🧪 Test AI Service", self)
        self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
        # Build menu structure
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action) 
        self.menu.addAction(self.translate_action)
        self.menu.addSeparator()
        self.menu.addAction(self.test_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        # Connect all signals
        self.ocr_action.triggered.connect(self.start_ocr_selection)
        self.ask_action.triggered.connect(self.start_circle_search)
        self.translate_action.triggered.connect(self.translate_clipboard)
        self.test_action.triggered.connect(self.test_ai_service)
        self.quit_action.triggered.connect(self.quit_application)
        
        # Set context menu
        self.setContextMenu(self.menu)
        
        logger.info("Complete menu setup with OCR, Circle Search, Translation, Test, and Quit")

    def start_ocr_selection(self):
        """Start OCR screen selection"""
        logger.info("Starting OCR selection")
        try:
            self.selector = ScreenSelector(self.process_ocr)
            self.selector.show()
        except Exception as e:
            logger.error(f"OCR selection failed: {e}")
            QtWidgets.QMessageBox.critical(None, "OCR Error", f"Failed to start OCR: {str(e)}")

    def process_ocr(self, image):
        """Process OCR on captured image"""
        try:
            logger.info("Processing OCR...")
            
            # Enhanced preprocessing
            processed_image = enhanced_preprocess_for_ocr(image)
            
            # Try multiple OCR configs
            configs = [
                r'--oem 3 --psm 6',   # Single uniform block
                r'--oem 3 --psm 7',   # Single text line
                r'--oem 3 --psm 11',  # Sparse text
            ]
            
            best_text = ""
            for config in configs:
                try:
                    text = pytesseract.image_to_string(processed_image, config=config).strip()
                    if len(text) > len(best_text):
                        best_text = text
                except Exception as e:
                    logger.warning(f"OCR config {config} failed: {e}")
                    continue
            
            if best_text:
                # Clean and copy text
                import re
                cleaned_text = re.sub(r'\s+', ' ', best_text)
                pyperclip.copy(cleaned_text)
                
                QtWidgets.QMessageBox.information(None, "📝 OCR Complete", 
                    f"✅ Extracted {len(cleaned_text)} characters\n\n"
                    f"Preview: {cleaned_text[:200]}{'...' if len(cleaned_text) > 200 else ''}\n\n"
                    f"✓ Text copied to clipboard!")
                
                logger.info(f"OCR successful: {len(cleaned_text)} characters")
            else:
                QtWidgets.QMessageBox.warning(None, "OCR Result", 
                    "No text could be extracted.\n\n"
                    "Tips:\n• Select clear, high-contrast text\n• Avoid complex backgrounds")
                
        except Exception as e:
            logger.error(f"OCR processing failed: {e}")
            QtWidgets.QMessageBox.critical(None, "OCR Error", f"OCR failed: {str(e)}")

    def start_circle_search(self):
        """Start Circle to Search"""
        logger.info("Starting Circle to Search")
        try:
            self.selector = ScreenSelector(self.process_circle_search)
            self.selector.show()
        except Exception as e:
            logger.error(f"Circle search failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Search Error", f"Failed to start search: {str(e)}")

    def process_circle_search(self, image):
        """Process Circle to Search with AI"""
        try:
            logger.info("Processing Circle to Search...")
            
            # OCR the selected area
            processed_image = enhanced_preprocess_for_ocr(image)
            text = pytesseract.image_to_string(processed_image, config=r'--oem 3 --psm 6').strip()
            
            if not text:
                QtWidgets.QMessageBox.warning(None, "No Text Found", 
                    "No text found in selected area.\nPlease try a different region.")
                return
            
            # Get user question
            question, ok = QtWidgets.QInputDialog.getText(None, "🔍 Circle to Search", 
                f"📝 Found: {text[:100]}{'...' if len(text) > 100 else ''}\n\n"
                f"❓ What would you like to ask about this text?")
            
            if not ok or not question.strip():
                return
            
            # Query AI assistant
            try:
                logger.info(f"Sending to AI: {question[:50]}...")
                response = requests.post("http://127.0.0.1:8755/ask", 
                    json={"question": question, "context": text}, timeout=30)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer received")
                    
                    QtWidgets.QMessageBox.information(None, "🤖 AI Assistant", 
                        f"❓ Question: {question}\n\n"
                        f"🤖 Answer: {answer[:400]}{'...' if len(answer) > 400 else ''}")
                    
                    logger.info("Circle to Search completed successfully")
                else:
                    QtWidgets.QMessageBox.critical(None, "AI Error", 
                        f"AI service error: {response.status_code}")
                    
            except requests.RequestException as e:
                QtWidgets.QMessageBox.critical(None, "Connection Error", 
                    f"Could not connect to AI assistant: {str(e)}\n\n"
                    f"Make sure assistant service is running:\n"
                    f"systemctl --user status aios-assistant.service")
                
        except Exception as e:
            logger.error(f"Circle search failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Search Error", f"Circle to Search failed: {str(e)}")

    def translate_clipboard(self):
        """Translate clipboard text"""
        try:
            logger.info("Starting translation...")
            
            text = pyperclip.paste()
            if not text.strip():
                QtWidgets.QMessageBox.information(None, "Empty Clipboard", 
                    "Clipboard is empty. Copy some text first.")
                return
            
            from_lang = cfg["translate"]["from"]
            to_lang = cfg["translate"]["to"]
            
            # Ensure translation models are available
            argostranslate.package.update_package_index()
            installed_pairs = {(pkg.from_code, pkg.to_code) for pkg in argostranslate.package.get_installed_packages()}
            
            if (from_lang, to_lang) not in installed_pairs:
                QtWidgets.QMessageBox.information(None, "Downloading Model", 
                    f"Downloading {from_lang} → {to_lang} translation model...")
                
                available_packages = argostranslate.package.get_available_packages()
                for package in available_packages:
                    if package.from_code == from_lang and package.to_code == to_lang:
                        download_path = package.download()
                        argostranslate.package.install_from_path(download_path)
                        logger.info(f"Installed translation model: {from_lang} → {to_lang}")
                        break
                else:
                    QtWidgets.QMessageBox.critical(None, "Translation Error", 
                        f"Translation from {from_lang} to {to_lang} not available.")
                    return
            
            # Perform translation
            translated_text = argostranslate.translate.translate(text, from_lang, to_lang)
            pyperclip.copy(translated_text)
            
            QtWidgets.QMessageBox.information(None, "🌐 Translation Complete", 
                f"✅ Translated {len(text)} → {len(translated_text)} characters\n\n"
                f"From {from_lang.upper()} to {to_lang.upper()}\n\n"
                f"Result: {translated_text[:200]}{'...' if len(translated_text) > 200 else ''}\n\n"
                f"✓ Translation copied to clipboard!")
            
            logger.info(f"Translation completed: {from_lang} → {to_lang}")
            
        except Exception as e:
            logger.error(f"Translation failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Translation Error", f"Translation failed: {str(e)}")

    def test_ai_service(self):
        """Test AI assistant connectivity"""
        try:
            logger.info("Testing AI service...")
            response = requests.post("http://127.0.0.1:8755/ask", 
                json={"question": "Hello, are you working?", "context": "test"}, timeout=10)
            
            if response.status_code == 200:
                answer = response.json().get("answer", "No response")
                QtWidgets.QMessageBox.information(None, "🤖 AI Service Test", 
                    f"✅ AI Service is working!\n\nTest Response: {answer}")
                logger.info("AI service test successful")
            else:
                QtWidgets.QMessageBox.warning(None, "AI Service Test", 
                    f"❌ AI Service error: {response.status_code}")
                
        except requests.RequestException as e:
            QtWidgets.QMessageBox.critical(None, "AI Service Test", 
                f"❌ Could not connect to AI service: {str(e)}\n\n"
                f"Check if assistant service is running:\n"
                f"systemctl --user status aios-assistant.service")

    def quit_application(self):
        """Quit the overlay application"""
        logger.info("Quitting AI Overlay")
        self.hide()
        QtWidgets.QApplication.quit()

def main():
    """Main application entry point"""
    try:
        logger.info("Starting Complete AI Overlay...")
        
        app = QtWidgets.QApplication(sys.argv)
        app.setQuitOnLastWindowClosed(False)
        
        if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
            QtWidgets.QMessageBox.critical(None, "System Tray Error", 
                "System tray not available on this desktop environment.")
            logger.error("System tray not available")
            sys.exit(1)
        
        # Create complete AI overlay
        overlay = CompleteAIOverlay()
        overlay.show()
        
        # Keep reference to prevent garbage collection
        app.overlay_instance = overlay
        
        # Show startup notification
        overlay.showMessage("🚀 AI Overlay Ready", 
            "Complete AI tools ready! Right-click for OCR, Search & Translation", 
            QtWidgets.QSystemTrayIcon.Information, 4000)
        
        logger.info("Complete AI Overlay started successfully")
        
        return app.exec_()
        
    except Exception as e:
        logger.error(f"Application startup failed: {e}")
        QtWidgets.QMessageBox.critical(None, "Startup Error", f"Failed to start: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
