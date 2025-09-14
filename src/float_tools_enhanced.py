import os, yaml, sys, threading
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image, ImageGrab, ImageOps, ImageFilter, ImageEnhance
import pytesseract, requests, pyperclip
import argostranslate.package, argostranslate.translate

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
with open(CONF, "r") as f:
    cfg = yaml.safe_load(f)

def preprocess_image_for_ocr(image):
    """Enhanced image preprocessing for better OCR accuracy"""
    
    # Convert to grayscale
    if image.mode != 'L':
        image = ImageOps.grayscale(image)
    
    # Resize image to improve character recognition (2x scale)
    width, height = image.size
    image = image.resize((width * 2, height * 2), Image.LANCZOS)
    
    # Enhance contrast
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(2.0)  # Increase contrast
    
    # Apply binary threshold for better text separation
    # Convert to binary (black text on white background)
    threshold = 128
    image = image.point(lambda p: 255 if p > threshold else 0, mode='1')
    
    # Convert back to grayscale for further processing
    image = image.convert('L')
    
    # Remove noise using median filter
    image = image.filter(ImageFilter.MedianFilter(size=3))
    
    # Sharpen the image
    image = image.filter(ImageFilter.SHARPEN)
    
    return image

class ScreenSelector(QtWidgets.QWidget):
    """Enhanced screen selector with preview"""
    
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
        
        # Semi-transparent overlay
        painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 100))
        
        # Draw selection rectangle
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end).normalized()
            
            # Clear the selected area
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
            painter.fillRect(rect, QtCore.Qt.transparent)
            
            # Draw selection border
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
            painter.setPen(QtGui.QPen(QtGui.QColor(255, 0, 0), 3))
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
        
        # Get selection rectangle
        rect = QtCore.QRect(self.begin, self.end).normalized()
        if rect.width() > 20 and rect.height() > 20:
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
        else:
            QtWidgets.QMessageBox.information(None, "Selection Too Small", 
                "Please select a larger area for better OCR accuracy.")
        
        self.close()

class TrayApp(QtWidgets.QSystemTrayIcon):
    def __init__(self):
        app = QtWidgets.QApplication.instance()
        icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        super().__init__(icon)
        
        # Create menu
        self.menu = QtWidgets.QMenu()
        
        self.ocr_action = QtWidgets.QAction("📝 OCR Selection", self)
        self.ask_action = QtWidgets.QAction("🔍 Circle to Search", self) 
        self.translate_action = QtWidgets.QAction("🌐 Translate Clipboard", self)
        self.test_action = QtWidgets.QAction("🧪 Test OCR on Clipboard", self)
        self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action)
        self.menu.addSeparator()
        self.menu.addAction(self.translate_action)
        self.menu.addAction(self.test_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        # Connect signals
        self.ocr_action.triggered.connect(self.start_ocr_selection)
        self.ask_action.triggered.connect(self.start_circle_search)
        self.translate_action.triggered.connect(self.translate_clipboard)
        self.test_action.triggered.connect(self.test_ocr_processing)
        self.quit_action.triggered.connect(self.quit_app)
        
        self.setContextMenu(self.menu)
        self.setToolTip("AI Overlay Tools - Enhanced OCR")

    def start_ocr_selection(self):
        """Start enhanced OCR selection mode"""
        print("Starting enhanced OCR selection...")
        self.selector = ScreenSelector(self.process_ocr)
        self.selector.show()

    def process_ocr(self, image):
        """Process OCR on captured image with enhanced preprocessing"""
        try:
            # Show processing message
            progress = QtWidgets.QMessageBox()
            progress.setWindowTitle("Processing OCR")
            progress.setText("Analyzing image and extracting text...")
            progress.setStandardButtons(QtWidgets.QMessageBox.NoButton)
            progress.show()
            QtWidgets.QApplication.processEvents()
            
            # Preprocess image for better OCR
            processed_image = preprocess_image_for_ocr(image)
            
            # Try multiple OCR configurations for best results
            ocr_configs = [
                r'--oem 3 --psm 6',  # Single uniform block of text
                r'--oem 3 --psm 7',  # Single text line
                r'--oem 3 --psm 8',  # Single word
                r'--oem 3 --psm 13', # Raw line (bypass Tesseract detection)
            ]
            
            best_text = ""
            for config in ocr_configs:
                try:
                    text = pytesseract.image_to_string(processed_image, config=config).strip()
                    if len(text) > len(best_text):
                        best_text = text
                except:
                    continue
            
            progress.close()
            
            if best_text:
                # Copy to clipboard
                pyperclip.copy(best_text)
                
                # Show result with character count
                result_dialog = QtWidgets.QMessageBox()
                result_dialog.setWindowTitle("OCR Complete ✓")
                result_dialog.setText(f"✓ Extracted {len(best_text)} characters")
                result_dialog.setDetailedText(f"Full text:\n{best_text}")
                result_dialog.setInformativeText(f"Preview: {best_text[:150]}{'...' if len(best_text) > 150 else ''}\n\n✓ Copied to clipboard!")
                result_dialog.exec_()
            else:
                QtWidgets.QMessageBox.warning(None, "OCR Result", 
                    "No text found in the selected area.\n\nTips:\n"
                    "• Select areas with clear, high-contrast text\n"
                    "• Try larger selections\n"
                    "• Ensure text is not too small or blurry")
                
        except Exception as e:
            progress.close()
            QtWidgets.QMessageBox.critical(None, "OCR Error", f"OCR processing failed: {str(e)}")

    def test_ocr_processing(self):
        """Test OCR with a sample image from clipboard or screen"""
        try:
            # Capture full screen for testing
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0)
            
            # Convert to PIL Image
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            buffer = qimg.bits().asstring(qimg.byteCount())
            pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
            
            # Take center portion for testing
            center_x, center_y = w // 2, h // 2
            test_area = pil_image.crop((center_x - 200, center_y - 100, center_x + 200, center_y + 100))
            
            # Process with enhanced OCR
            processed = preprocess_image_for_ocr(test_area)
            text = pytesseract.image_to_string(processed, config=r'--oem 3 --psm 6').strip()
            
            QtWidgets.QMessageBox.information(None, "OCR Test", 
                f"Test completed on center screen area.\n\nExtracted text:\n{text[:200] if text else 'No text found'}")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Test Error", f"OCR test failed: {str(e)}")

    def start_circle_search(self):
        """Start Circle to Search mode with enhanced OCR"""
        print("Starting Circle to Search with enhanced OCR...")
        self.selector = ScreenSelector(self.process_circle_search)
        self.selector.show()

    def process_circle_search(self, image):
        """Process Circle to Search with enhanced OCR"""
        try:
            # Show processing message
            progress = QtWidgets.QMessageBox()
            progress.setWindowTitle("Circle to Search")
            progress.setText("Analyzing image and preparing AI query...")
            progress.setStandardButtons(QtWidgets.QMessageBox.NoButton)
            progress.show()
            QtWidgets.QApplication.processEvents()
            
            # Enhanced OCR processing
            processed_image = preprocess_image_for_ocr(image)
            text = pytesseract.image_to_string(processed_image, config=r'--oem 3 --psm 6').strip()
            
            progress.close()
            
            if not text:
                QtWidgets.QMessageBox.warning(None, "No Text Found", 
                    "No text found in the selected area.\nPlease try selecting an area with clear text.")
                return
            
            # Ask user for question
            question, ok = QtWidgets.QInputDialog.getText(None, "🔍 Circle to Search", 
                f"📝 Text found ({len(text)} chars): {text[:100]}{'...' if len(text) > 100 else ''}\n\n"
                f"❓ What would you like to ask about this text?")
            
            if not ok or not question.strip():
                return
            
            # Send to AI assistant with loading indicator
            progress.setText("Getting AI response...")
            progress.show()
            QtWidgets.QApplication.processEvents()
            
            try:
                response = requests.post("http://127.0.0.1:8755/ask", 
                    json={"question": question, "context": text}, timeout=30)
                
                progress.close()
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer received")
                    
                    # Show comprehensive result
                    result_dialog = QtWidgets.QMessageBox()
                    result_dialog.setWindowTitle("🤖 AI Assistant Answer")
                    result_dialog.setText(f"❓ Question: {question}")
                    result_dialog.setInformativeText(f"💬 Answer: {answer[:300]}{'...' if len(answer) > 300 else ''}")
                    result_dialog.setDetailedText(f"📝 Original Text:\n{text}\n\n❓ Question:\n{question}\n\n🤖 Full Answer:\n{answer}")
                    result_dialog.exec_()
                else:
                    QtWidgets.QMessageBox.critical(None, "AI Error", "Failed to get response from AI assistant")
                    
            except requests.RequestException as e:
                progress.close()
                QtWidgets.QMessageBox.critical(None, "Connection Error", 
                    f"Could not connect to AI assistant: {str(e)}\n\n"
                    f"Make sure the assistant service is running:\n"
                    f"systemctl --user status aios-assistant.service")
                
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            QtWidgets.QMessageBox.critical(None, "Error", f"Circle to Search failed: {str(e)}")

    def translate_clipboard(self):
        """Enhanced translate clipboard with better feedback"""
        try:
            text = pyperclip.paste()
            if not text.strip():
                QtWidgets.QMessageBox.warning(None, "No Text", "Clipboard is empty.")
                return
            
            # Show progress
            progress = QtWidgets.QMessageBox()
            progress.setWindowTitle("Translation")
            progress.setText("Preparing translation models...")
            progress.setStandardButtons(QtWidgets.QMessageBox.NoButton)
            progress.show()
            QtWidgets.QApplication.processEvents()
            
            # Setup translation
            fr = cfg["translate"]["from"]
            to = cfg["translate"]["to"]
            
            # Ensure models are available
            argostranslate.package.update_package_index()
            installed = {(p.from_code, p.to_code) for p in argostranslate.package.get_installed_packages()}
            
            if (fr, to) not in installed:
                progress.setText("Downloading translation model...")
                QtWidgets.QApplication.processEvents()
                
                available = argostranslate.package.get_available_packages()
                for package in available:
                    if package.from_code == fr and package.to_code == to:
                        path = package.download()
                        argostranslate.package.install_from_path(path)
                        break
                else:
                    progress.close()
                    QtWidgets.QMessageBox.critical(None, "Translation Error", 
                        f"Translation from {fr} to {to} is not available.")
                    return
            
            progress.setText("Translating text...")
            QtWidgets.QApplication.processEvents()
            
            # Translate
            translated = argostranslate.translate.translate(text, fr, to)
            progress.close()
            
            # Copy back to clipboard
            pyperclip.copy(translated)
            
            # Show result
            result_dialog = QtWidgets.QMessageBox()
            result_dialog.setWindowTitle("🌐 Translation Complete")
            result_dialog.setText(f"✓ Translated {len(text)} → {len(translated)} characters")
            result_dialog.setInformativeText(f"From {fr.upper()} to {to.upper()}\n\n✓ Translation copied to clipboard!")
            result_dialog.setDetailedText(f"Original ({fr}):\n{text}\n\n" + "="*50 + f"\n\nTranslated ({to}):\n{translated}")
            result_dialog.exec_()
                
        except Exception as e:
            if 'progress' in locals():
                progress.close()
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
    tray.showMessage("🚀 Enhanced AI Overlay", 
        "Right-click tray icon for enhanced OCR, AI search & translation!", 
        QtWidgets.QSystemTrayIcon.Information, 4000)
    
    print("Enhanced AI Overlay Tools started with improved OCR accuracy!")
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
