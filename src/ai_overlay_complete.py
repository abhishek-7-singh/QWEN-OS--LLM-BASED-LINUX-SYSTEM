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

# Configuration loading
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
    """Advanced OCR preprocessing for maximum accuracy"""
    try:
        # Convert to grayscale
        if image.mode != 'L':
            image = ImageOps.grayscale(image)
        
        # Significant upscaling for better character recognition
        w, h = image.size
        scale_factor = 4
        image = image.resize((w * scale_factor, h * scale_factor), Image.LANCZOS)
        
        # Extreme contrast enhancement
        enhancer = ImageEnhance.Contrast(image)
        image = enhancer.enhance(4.0)
        
        # Convert to numpy for advanced processing
        img_array = np.array(image)
        
        # Auto-detect background (dark vs light)
        mean_intensity = np.mean(img_array)
        if mean_intensity < 127:
            # Invert for white text on dark background
            img_array = 255 - img_array
        
        # Adaptive thresholding
        threshold = np.mean(img_array) * 0.75
        img_array = np.where(img_array > threshold, 255, 0).astype(np.uint8)
        
        # Convert back to PIL
        image = Image.fromarray(img_array, mode='L')
        
        # Noise removal and sharpening
        image = image.filter(ImageFilter.MedianFilter(size=3))
        image = image.filter(ImageFilter.SHARPEN)
        
        return image
    except Exception as e:
        logger.error(f"OCR preprocessing failed: {e}")
        return image

class ScreenSelector(QtWidgets.QWidget):
    """Full-screen overlay for area selection"""
    
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.begin = QtCore.QPoint()
        self.end = QtCore.QPoint()
        
        # Fullscreen overlay setup
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Tool)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setWindowState(QtCore.Qt.WindowFullScreen)
        self.setCursor(QtCore.Qt.CrossCursor)
        
        logger.info("Screen selector initialized")

    def paintEvent(self, event):
        painter = QtGui.QPainter(self)
        painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 100))
        
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end).normalized()
            
            # Clear selected area
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
            painter.fillRect(rect, QtCore.Qt.transparent)
            
            # Draw selection border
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
            QtWidgets.QMessageBox.information(None, "Selection Too Small", 
                "Please select a larger area for better OCR accuracy.")
            self.close()
            return
        
        try:
            # Capture selected area
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
            
            # Convert to PIL Image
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

class AIOverlayApp(QtWidgets.QSystemTrayIcon):
    """Complete AI Overlay Application with OCR, Circle to Search, and Translation"""
    
    def __init__(self):
        app = QtWidgets.QApplication.instance()
        icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        super().__init__(icon)
        
        self.setup_menu()
        self.setToolTip("AI Overlay Tools - Right-click for options")
        
        logger.info("AI Overlay application initialized")

    def setup_menu(self):
        """Create context menu with all features"""
        self.menu = QtWidgets.QMenu()
        
        # Main features
        self.ocr_action = QtWidgets.QAction("📝 OCR Selection", self)
        self.ask_action = QtWidgets.QAction("🔍 Circle to Search", self)
        self.translate_action = QtWidgets.QAction("🌐 Translate Clipboard", self)
        
        # Utility actions
        self.test_action = QtWidgets.QAction("🧪 Test AI Service", self)
        self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
        # Build menu
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action)
        self.menu.addAction(self.translate_action)
        self.menu.addSeparator()
        self.menu.addAction(self.test_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        # Connect signals
        self.ocr_action.triggered.connect(self.start_ocr_selection)
        self.ask_action.triggered.connect(self.start_circle_search)
        self.translate_action.triggered.connect(self.translate_clipboard)
        self.test_action.triggered.connect(self.test_ai_service)
        self.quit_action.triggered.connect(self.quit_application)
        
        self.setContextMenu(self.menu)

    def start_ocr_selection(self):
        """Start OCR screen selection mode"""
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
            
            # Show progress
            progress = QtWidgets.QProgressDialog("Processing OCR...", "Cancel", 0, 100)
            progress.setWindowTitle("OCR Analysis")
            progress.setWindowModality(QtCore.Qt.WindowModal)
            progress.show()
            progress.setValue(20)
            QtWidgets.QApplication.processEvents()
            
            # Enhanced preprocessing
            processed_image = enhanced_preprocess_for_ocr(image)
            progress.setValue(50)
            QtWidgets.QApplication.processEvents()
            
            # Multiple OCR attempts with different configurations
            configs = [
                r'--oem 3 --psm 6',   # Single uniform block of text
                r'--oem 3 --psm 7',   # Single text line
                r'--oem 3 --psm 11',  # Sparse text
                r'--oem 3 --psm 4',   # Single column of text
            ]
            
            best_text = ""
            for i, config in enumerate(configs):
                try:
                    text = pytesseract.image_to_string(processed_image, config=config).strip()
                    if len(text) > len(best_text):
                        best_text = text
                    progress.setValue(50 + (i + 1) * 10)
                    QtWidgets.QApplication.processEvents()
                except Exception as e:
                    logger.warning(f"OCR config {config} failed: {e}")
                    continue
            
            progress.setValue(100)
            progress.close()
            
            if best_text:
                # Clean up text
                import re
                cleaned_text = re.sub(r'\s+', ' ', best_text)
                
                # Copy to clipboard
                pyperclip.copy(cleaned_text)
                
                # Show result
                result_dialog = QtWidgets.QMessageBox()
                result_dialog.setWindowTitle("📝 OCR Complete")
                result_dialog.setText(f"✅ Extracted {len(cleaned_text)} characters")
                result_dialog.setInformativeText(
                    f"Preview: {cleaned_text[:200]}{'...' if len(cleaned_text) > 200 else ''}\n\n"
                    f"✓ Text copied to clipboard!"
                )
                result_dialog.setDetailedText(f"Full extracted text:\n\n{cleaned_text}")
                result_dialog.exec_()
                
                logger.info(f"OCR successful: {len(cleaned_text)} characters extracted")
            else:
                QtWidgets.QMessageBox.warning(None, "OCR Result", 
                    "No text could be extracted from the selected area.\n\n"
                    "Tips:\n"
                    "• Select areas with clear, high-contrast text\n"
                    "• Avoid decorative elements or complex backgrounds\n"
                    "• Try selecting smaller, focused text regions")
                logger.warning("OCR found no text")
                
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            logger.error(f"OCR processing failed: {e}")
            QtWidgets.QMessageBox.critical(None, "OCR Error", f"OCR processing failed: {str(e)}")

    def start_circle_search(self):
        """Start Circle to Search mode"""
        logger.info("Starting Circle to Search")
        try:
            self.selector = ScreenSelector(self.process_circle_search)
            self.selector.show()
        except Exception as e:
            logger.error(f"Circle to Search failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Search Error", f"Failed to start search: {str(e)}")

    def process_circle_search(self, image):
        """Process Circle to Search on captured image"""
        try:
            logger.info("Processing Circle to Search...")
            
            # OCR first
            processed_image = enhanced_preprocess_for_ocr(image)
            text = pytesseract.image_to_string(processed_image, config=r'--oem 3 --psm 6').strip()
            
            if not text:
                QtWidgets.QMessageBox.warning(None, "No Text Found", 
                    "No text found in the selected area.\nPlease try selecting a different region with clear text.")
                return
            
            # Get user question
            question, ok = QtWidgets.QInputDialog.getText(None, "🔍 Circle to Search", 
                f"📝 Text found: {text[:100]}{'...' if len(text) > 100 else ''}\n\n"
                f"❓ What would you like to ask about this text?")
            
            if not ok or not question.strip():
                return
            
            # Send to AI assistant
            try:
                logger.info(f"Sending question to AI: {question[:50]}...")
                response = requests.post("http://127.0.0.1:8755/ask", 
                    json={"question": question, "context": text}, timeout=30)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer received")
                    
                    # Show comprehensive result
                    result_dialog = QtWidgets.QMessageBox()
                    result_dialog.setWindowTitle("🤖 AI Assistant Answer")
                    result_dialog.setText(f"❓ Question: {question}")
                    result_dialog.setInformativeText(f"🤖 Answer: {answer[:300]}{'...' if len(answer) > 300 else ''}")
                    result_dialog.setDetailedText(f"Original Text:\n{text}\n\n{'='*50}\n\nQuestion:\n{question}\n\n{'='*50}\n\nAI Answer:\n{answer}")
                    result_dialog.exec_()
                    
                    logger.info("Circle to Search completed successfully")
                else:
                    QtWidgets.QMessageBox.critical(None, "AI Error", 
                        f"AI service returned error: {response.status_code}")
                    
            except requests.RequestException as e:
                QtWidgets.QMessageBox.critical(None, "Connection Error", 
                    f"Could not connect to AI assistant: {str(e)}\n\n"
                    f"Make sure the assistant service is running:\n"
                    f"systemctl --user status aios-assistant.service")
                logger.error(f"AI service connection failed: {e}")
                
        except Exception as e:
            logger.error(f"Circle to Search processing failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Search Error", f"Circle to Search failed: {str(e)}")

    def translate_clipboard(self):
        """Translate clipboard text using Argos Translate"""
        try:
            logger.info("Starting translation...")
            
            text = pyperclip.paste()
            if not text.strip():
                QtWidgets.QMessageBox.information(None, "Empty Clipboard", 
                    "Clipboard is empty. Copy some text first, then try translation.")
                return
            
            # Show progress
            progress = QtWidgets.QProgressDialog("Preparing translation...", "Cancel", 0, 100)
            progress.setWindowTitle("Translation")
            progress.setWindowModality(QtCore.Qt.WindowModal)
            progress.show()
            progress.setValue(20)
            QtWidgets.QApplication.processEvents()
            
            # Get language settings
            from_lang = cfg["translate"]["from"]
            to_lang = cfg["translate"]["to"]
            
            # Ensure translation models are available
            argostranslate.package.update_package_index()
            installed_pairs = {(pkg.from_code, pkg.to_code) for pkg in argostranslate.package.get_installed_packages()}
            
            if (from_lang, to_lang) not in installed_pairs:
                progress.setLabelText("Downloading translation model...")
                progress.setValue(40)
                QtWidgets.QApplication.processEvents()
                
                available_packages = argostranslate.package.get_available_packages()
                for package in available_packages:
                    if package.from_code == from_lang and package.to_code == to_lang:
                        download_path = package.download()
                        argostranslate.package.install_from_path(download_path)
                        logger.info(f"Installed translation model: {from_lang} → {to_lang}")
                        break
                else:
                    progress.close()
                    QtWidgets.QMessageBox.critical(None, "Translation Error", 
                        f"Translation from {from_lang} to {to_lang} is not available.")
                    return
            
            progress.setLabelText("Translating text...")
            progress.setValue(70)
            QtWidgets.QApplication.processEvents()
            
            # Perform translation
            translated_text = argostranslate.translate.translate(text, from_lang, to_lang)
            progress.setValue(100)
            progress.close()
            
            # Copy to clipboard
            pyperclip.copy(translated_text)
            
            # Show result
            result_dialog = QtWidgets.QMessageBox()
            result_dialog.setWindowTitle("🌐 Translation Complete")
            result_dialog.setText(f"✅ Translated {len(text)} → {len(translated_text)} characters")
            result_dialog.setInformativeText(f"From {from_lang.upper()} to {to_lang.upper()}\n\n✓ Translation copied to clipboard!")
            result_dialog.setDetailedText(f"Original ({from_lang}):\n{text}\n\n{'='*50}\n\nTranslated ({to_lang}):\n{translated_text}")
            result_dialog.exec_()
            
            logger.info(f"Translation completed: {from_lang} → {to_lang}")
            
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            logger.error(f"Translation failed: {e}")
            QtWidgets.QMessageBox.critical(None, "Translation Error", f"Translation failed: {str(e)}")

    def test_ai_service(self):
        """Test AI assistant service connectivity"""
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
                    f"❌ AI Service returned error: {response.status_code}")
                
        except requests.RequestException as e:
            QtWidgets.QMessageBox.critical(None, "AI Service Test", 
                f"❌ Could not connect to AI service: {str(e)}\n\n"
                f"Make sure the assistant service is running:\n"
                f"systemctl --user status aios-assistant.service")
            logger.error(f"AI service test failed: {e}")

    def quit_application(self):
        """Quit the application"""
        logger.info("Quitting AI Overlay application")
        self.hide()
        QtWidgets.QApplication.quit()

def main():
    """Main application entry point"""
    try:
        logger.info("Starting AI Overlay application...")
        
        # Create QApplication
        app = QtWidgets.QApplication(sys.argv)
        app.setQuitOnLastWindowClosed(False)
        
        # Check system tray availability
        if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
            QtWidgets.QMessageBox.critical(None, "System Tray Error", 
                "System tray is not available on this desktop environment.\n"
                "Please install system tray support or use a different desktop environment.")
            logger.error("System tray not available")
            sys.exit(1)
        
        # Create and show tray application
        tray_app = AIOverlayApp()
        tray_app.show()
        
        # Keep reference to prevent garbage collection
        app.tray_instance = tray_app
        
        # Show startup notification
        tray_app.showMessage("🚀 AI Overlay Ready", 
            "Right-click the tray icon to access OCR, AI search, and translation features!", 
            QtWidgets.QSystemTrayIcon.Information, 4000)
        
        logger.info("AI Overlay application started successfully")
        
        # Start event loop
        return app.exec_()
        
    except Exception as e:
        logger.error(f"Application startup failed: {e}")
        QtWidgets.QMessageBox.critical(None, "Startup Error", f"Failed to start application: {str(e)}")
        return 1

if __name__ == "__main__":
    sys.exit(main())
