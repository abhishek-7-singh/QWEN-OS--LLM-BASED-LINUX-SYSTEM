# import os, yaml, sys
# from PyQt5 import QtWidgets, QtGui, QtCore
# from PIL import Image, ImageGrab, ImageOps, ImageFilter, ImageEnhance
# import pytesseract, requests, pyperclip
# import numpy as np

# BASE = os.path.dirname(os.path.abspath(__file__))
# CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
# with open(CONF, "r") as f:
#     cfg = yaml.safe_load(f)

# def super_preprocess_for_ocr(image):
#     """Advanced preprocessing specifically for stylized text like your 'Overview' example"""
    
#     # Convert to grayscale first
#     if image.mode != 'L':
#         image = ImageOps.grayscale(image)
    
#     # Scale up significantly for better character recognition
#     width, height = image.size
#     image = image.resize((width * 4, height * 4), Image.LANCZOS)
    
#     # Extreme contrast enhancement for bold text
#     enhancer = ImageEnhance.Contrast(image)
#     image = enhancer.enhance(4.0)  # Very high contrast
    
#     # Sharpen before thresholding
#     image = image.filter(ImageFilter.SHARPEN)
    
#     # Adaptive thresholding - better for varied backgrounds
#     # Convert to numpy array for advanced processing
#     img_array = np.array(image)
    
#     # Apply adaptive threshold (inverts if needed)
#     # For white text on dark background, we need to invert
#     mean_val = np.mean(img_array)
#     if mean_val < 128:  # Dark background detected
#         # Invert: make text black on white background
#         img_array = 255 - img_array
    
#     # Strong binary threshold
#     threshold = np.mean(img_array) * 0.7  # Dynamic threshold
#     img_array = np.where(img_array > threshold, 255, 0).astype(np.uint8)
    
#     # Convert back to PIL
#     image = Image.fromarray(img_array, mode='L')
    
#     # Remove small noise with morphological operations
#     image = image.filter(ImageFilter.MedianFilter(size=5))
    
#     # Final sharpening
#     image = image.filter(ImageFilter.SHARPEN)
    
#     return image

# class ScreenSelector(QtWidgets.QWidget):
#     def __init__(self, callback):
#         super().__init__()
#         self.callback = callback
#         self.begin = QtCore.QPoint()
#         self.end = QtCore.QPoint()
        
#         self.setWindowFlags(QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Tool)
#         self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
#         self.setWindowState(QtCore.Qt.WindowFullScreen)
#         self.setCursor(QtCore.Qt.CrossCursor)

#     def paintEvent(self, event):
#         painter = QtGui.QPainter(self)
#         painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 100))
        
#         if not self.begin.isNull() and not self.end.isNull():
#             rect = QtCore.QRect(self.begin, self.end).normalized()
#             painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
#             painter.fillRect(rect, QtCore.Qt.transparent)
#             painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
#             painter.setPen(QtGui.QPen(QtGui.QColor(0, 255, 0), 4))  # Green border
#             painter.drawRect(rect)

#     def mousePressEvent(self, event):
#         self.begin = event.pos()
#         self.end = event.pos()
#         self.update()

#     def mouseMoveEvent(self, event):
#         self.end = event.pos()
#         self.update()

#     def mouseReleaseEvent(self, event):
#         self.end = event.pos()
#         rect = QtCore.QRect(self.begin, self.end).normalized()
        
#         if rect.width() > 30 and rect.height() > 15:
#             screen = QtWidgets.QApplication.primaryScreen()
#             screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
            
#             qimg = screenshot.toImage()
#             w, h = qimg.width(), qimg.height()
#             buffer = qimg.bits().asstring(qimg.byteCount())
#             pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
            
#             self.callback(pil_image)
#         else:
#             QtWidgets.QMessageBox.information(None, "Selection Too Small", 
#                 "Please select a larger area for better OCR accuracy.")
        
#         self.close()

# class TrayApp(QtWidgets.QSystemTrayIcon):
#     def __init__(self):
#         app = QtWidgets.QApplication.instance()
#         icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
#         super().__init__(icon)
        
#         self.menu = QtWidgets.QMenu()
        
#         self.ocr_action = QtWidgets.QAction("🔤 Super OCR", self)
#         self.ask_action = QtWidgets.QAction("🔍 Circle to Search", self)
#         self.test_action = QtWidgets.QAction("🧪 Debug OCR", self)
#         self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
#         self.menu.addAction(self.ocr_action)
#         self.menu.addAction(self.ask_action)
#         self.menu.addAction(self.test_action)
#         self.menu.addSeparator()
#         self.menu.addAction(self.quit_action)
        
#         self.ocr_action.triggered.connect(self.start_super_ocr)
#         self.ask_action.triggered.connect(self.start_circle_search)
#         self.test_action.triggered.connect(self.debug_ocr)
#         self.quit_action.triggered.connect(self.quit_app)
        
#         self.setContextMenu(self.menu)
#         self.setToolTip("Super Enhanced OCR Tools")

#     def start_super_ocr(self):
#         print("Starting Super OCR selection...")
#         self.selector = ScreenSelector(self.process_super_ocr)
#         self.selector.show()

#     def process_super_ocr(self, image):
#         try:
#             # Show processing message
#             progress = QtWidgets.QProgressDialog("Processing image with advanced OCR...", "Cancel", 0, 100)
#             progress.setWindowTitle("Super OCR")
#             progress.setWindowModality(QtCore.Qt.WindowModal)
#             progress.show()
#             progress.setValue(20)
#             QtWidgets.QApplication.processEvents()
            
#             # Apply super preprocessing
#             processed_image = super_preprocess_for_ocr(image)
#             progress.setValue(50)
#             QtWidgets.QApplication.processEvents()
            
#             # Try multiple OCR configurations
#             configs = [
#                 r'--oem 3 --psm 6',   # Block of text
#                 r'--oem 3 --psm 7',   # Single text line  
#                 r'--oem 3 --psm 8',   # Single word
#                 r'--oem 3 --psm 10',  # Single character
#                 r'--oem 3 --psm 11',  # Sparse text
#                 r'--oem 3 --psm 13',  # Raw line
#             ]
            
#             results = []
#             for i, config in enumerate(configs):
#                 try:
#                     text = pytesseract.image_to_string(processed_image, config=config).strip()
#                     if text:
#                         results.append((text, len(text), config))
#                     progress.setValue(50 + (i+1) * 8)
#                     QtWidgets.QApplication.processEvents()
#                 except Exception as e:
#                     print(f"Config {config} failed: {e}")
#                     continue
            
#             progress.setValue(100)
#             progress.close()
            
#             if results:
#                 # Sort by length and pick the best result
#                 best_result = max(results, key=lambda x: x[1])
#                 best_text, length, config_used = best_result
                
#                 # Copy to clipboard
#                 pyperclip.copy(best_text)
                
#                 # Show detailed results
#                 all_results = "\n".join([f"• {text} (config: {cfg})" for text, _, cfg in results])
                
#                 result_dialog = QtWidgets.QMessageBox()
#                 result_dialog.setWindowTitle("🔤 Super OCR Results")
#                 result_dialog.setText(f"✅ Best Result ({length} chars):\n\n{best_text}")
#                 result_dialog.setInformativeText("✓ Copied to clipboard!")
#                 result_dialog.setDetailedText(f"All OCR attempts:\n{all_results}\n\nBest config: {config_used}")
#                 result_dialog.exec_()
#             else:
#                 # Save processed image for debugging
#                 processed_image.save("/tmp/debug_ocr.png")
                
#                 QtWidgets.QMessageBox.warning(None, "No Text Found", 
#                     "No text could be extracted.\n\n"
#                     "Tips:\n"
#                     "• Try selecting just the text area without borders\n"
#                     "• Ensure good contrast between text and background\n"
#                     "• Select larger text if possible\n\n"
#                     "Processed image saved to /tmp/debug_ocr.png for inspection.")
                
#         except Exception as e:
#             if 'progress' in locals():
#                 progress.close()
#             QtWidgets.QMessageBox.critical(None, "OCR Error", f"Super OCR failed: {str(e)}")

#     def debug_ocr(self):
#         """Debug OCR with current clipboard or test image"""
#         try:
#             # Create a test with current screen center
#             screen = QtWidgets.QApplication.primaryScreen()
#             screenshot = screen.grabWindow(0)
            
#             qimg = screenshot.toImage()
#             w, h = qimg.width(), qimg.height()
            
#             # Take center area for debugging
#             center_x, center_y = w // 2, h // 2
#             test_area = qimg.copy(center_x - 150, center_y - 75, 300, 150)
            
#             buffer = test_area.bits().asstring(test_area.byteCount())
#             pil_image = Image.frombuffer("RGB", (300, 150), buffer, "raw", "RGB", 0, 1)
            
#             # Save original
#             pil_image.save("/tmp/debug_original.png")
            
#             # Process and save
#             processed = super_preprocess_for_ocr(pil_image)
#             processed.save("/tmp/debug_processed.png")
            
#             # OCR test
#             text = pytesseract.image_to_string(processed, config=r'--oem 3 --psm 6').strip()
            
#             QtWidgets.QMessageBox.information(None, "🧪 Debug OCR", 
#                 f"Debug OCR completed!\n\n"
#                 f"Original: /tmp/debug_original.png\n"
#                 f"Processed: /tmp/debug_processed.png\n\n"
#                 f"Extracted text: {text[:100] if text else 'No text found'}")
                
#         except Exception as e:
#             QtWidgets.QMessageBox.critical(None, "Debug Error", f"Debug failed: {str(e)}")

#     def start_circle_search(self):
#         print("Starting Circle to Search...")
#         self.selector = ScreenSelector(self.process_circle_search)
#         self.selector.show()

#     def process_circle_search(self, image):
#         try:
#             processed_image = super_preprocess_for_ocr(image)
#             text = pytesseract.image_to_string(processed_image, config=r'--oem 3 --psm 6').strip()
            
#             if not text:
#                 QtWidgets.QMessageBox.warning(None, "No Text", "No text found in selection.")
#                 return
            
#             question, ok = QtWidgets.QInputDialog.getText(None, "🔍 Circle to Search", 
#                 f"📝 Found: {text}\n\n❓ Your question:")
            
#             if not ok or not question.strip():
#                 return
            
#             try:
#                 response = requests.post("http://127.0.0.1:8755/ask", 
#                     json={"question": question, "context": text}, timeout=30)
                
#                 if response.status_code == 200:
#                     answer = response.json().get("answer", "No answer")
#                     QtWidgets.QMessageBox.information(None, "🤖 AI Answer", 
#                         f"Q: {question}\n\nA: {answer}")
#                 else:
#                     QtWidgets.QMessageBox.critical(None, "AI Error", "AI service unavailable")
                    
#             except Exception as e:
#                 QtWidgets.QMessageBox.critical(None, "Connection Error", 
#                     f"Could not connect to AI: {str(e)}")
                
#         except Exception as e:
#             QtWidgets.QMessageBox.critical(None, "Error", f"Circle to Search failed: {str(e)}")

#     def quit_app(self):
#         self.hide()
#         QtWidgets.QApplication.quit()

# def main():
#     app = QtWidgets.QApplication(sys.argv)
#     app.setQuitOnLastWindowClosed(False)
    
#     if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
#         QtWidgets.QMessageBox.critical(None, "System Tray", "System tray not available.")
#         sys.exit(1)
    
#     tray = TrayApp()
#     tray.show()
#     app.tray_instance = tray
    
#     tray.showMessage("🚀 Super OCR Ready", 
#         "Advanced OCR with multiple algorithms!\nRight-click tray for options.", 
#         QtWidgets.QSystemTrayIcon.Information, 4000)
    
#     print("Super Enhanced OCR started! Try the new preprocessing.")
#     sys.exit(app.exec_())

# if __name__ == "__main__":
#     main()



import os, yaml, sys
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image, ImageGrab, ImageOps, ImageFilter, ImageEnhance
import pytesseract, requests, pyperclip
import numpy as np
import keras_ocr

# Initialize keras_ocr pipeline with your trained weights
pipeline = keras_ocr.pipeline.Pipeline()
# Update this path to where you place your weights file on Linux
WEIGHTS_PATH = "/usr/local/share/keras_ocr_trained_weights.h5"
try:
    pipeline.recognizer.training_model.load_weights(WEIGHTS_PATH)
    print("✅ Loaded trained keras-OCR weights")
except Exception as e:
    print(f"⚠️ Could not load trained weights: {e}")
    print("Continuing with pre-trained keras-OCR model")

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")

# Load config if exists, otherwise use defaults
try:
    with open(CONF, "r") as f:
        cfg = yaml.safe_load(f)
except:
    cfg = {"ai_endpoint": "http://127.0.0.1:8755/ask"}

def super_preprocess_for_ocr(image):
    """Advanced preprocessing specifically for stylized text"""
    
    # Convert to grayscale first
    if image.mode != 'L':
        image = ImageOps.grayscale(image)
    
    # Scale up significantly for better character recognition
    width, height = image.size
    image = image.resize((width * 4, height * 4), Image.LANCZOS)
    
    # Extreme contrast enhancement for bold text
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(4.0)  # Very high contrast
    
    # Sharpen before thresholding
    image = image.filter(ImageFilter.SHARPEN)
    
    # Adaptive thresholding - better for varied backgrounds
    # Convert to numpy array for advanced processing
    img_array = np.array(image)
    
    # Apply adaptive threshold (inverts if needed)
    # For white text on dark background, we need to invert
    mean_val = np.mean(img_array)
    if mean_val < 128:  # Dark background detected
        # Invert: make text black on white background
        img_array = 255 - img_array
    
    # Strong binary threshold
    threshold = np.mean(img_array) * 0.7  # Dynamic threshold
    img_array = np.where(img_array > threshold, 255, 0).astype(np.uint8)
    
    # Convert back to PIL
    image = Image.fromarray(img_array, mode='L')
    
    # Remove small noise with morphological operations
    image = image.filter(ImageFilter.MedianFilter(size=5))
    
    # Final sharpening
    image = image.filter(ImageFilter.SHARPEN)
    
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
        painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 100))
        
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end).normalized()
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
            painter.fillRect(rect, QtCore.Qt.transparent)
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
            painter.setPen(QtGui.QPen(QtGui.QColor(0, 255, 0), 4))  # Green border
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
        
        if rect.width() > 30 and rect.height() > 15:
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
            
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            buffer = qimg.bits().asstring(qimg.byteCount())
            pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
            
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
        
        self.menu = QtWidgets.QMenu()
        
        self.ocr_action = QtWidgets.QAction("🤖 AI-Enhanced OCR", self)
        self.ask_action = QtWidgets.QAction("🔍 Circle to Search", self)
        self.test_action = QtWidgets.QAction("🧪 Debug OCR", self)
        self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.ask_action)
        self.menu.addAction(self.test_action)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        self.ocr_action.triggered.connect(self.start_enhanced_ocr)
        self.ask_action.triggered.connect(self.start_circle_search)
        self.test_action.triggered.connect(self.debug_ocr)
        self.quit_action.triggered.connect(self.quit_app)
        
        self.setContextMenu(self.menu)
        self.setToolTip("AI-Enhanced OCR Tools with Trained Model")

    def start_enhanced_ocr(self):
        print("Starting AI-Enhanced OCR selection...")
        self.selector = ScreenSelector(self.process_enhanced_ocr)
        self.selector.show()

    def process_enhanced_ocr(self, image):
        try:
            # Show processing message
            progress = QtWidgets.QProgressDialog("Processing with AI-trained keras-OCR model...", "Cancel", 0, 100)
            progress.setWindowTitle("🤖 AI-Enhanced OCR")
            progress.setWindowModality(QtCore.Qt.WindowModal)
            progress.show()
            progress.setValue(20)
            QtWidgets.QApplication.processEvents()
            
            # First try keras-OCR (your trained model)
            keras_text = ""
            try:
                predictions = pipeline.recognize([image])
                keras_text = ' '.join([text for text, box in predictions[0]]) if predictions[0] else ""
                progress.setValue(60)
                QtWidgets.QApplication.processEvents()
                print(f"Keras-OCR result: {keras_text}")
            except Exception as e:
                print(f"Keras-OCR failed: {e}")
                keras_text = ""
            
            # Fallback to pytesseract with preprocessing
            processed_image = super_preprocess_for_ocr(image)
            progress.setValue(80)
            QtWidgets.QApplication.processEvents()
            
            tesseract_results = []
            configs = [
                r'--oem 3 --psm 6',   # Block of text
                r'--oem 3 --psm 7',   # Single text line  
                r'--oem 3 --psm 8',   # Single word
                r'--oem 3 --psm 10',  # Single character
                r'--oem 3 --psm 11',  # Sparse text
            ]
            
            for config in configs:
                try:
                    text = pytesseract.image_to_string(processed_image, config=config).strip()
                    if text and len(text) > 1:
                        tesseract_results.append((text, config))
                except Exception as e:
                    print(f"Tesseract config {config} failed: {e}")
                    continue
            
            progress.setValue(100)
            progress.close()
            
            # Choose best result
            all_results = []
            if keras_text:
                all_results.append(("🤖 Keras-OCR", keras_text))
            
            for text, config in tesseract_results:
                all_results.append(("🔤 Tesseract", text))
            
            if all_results:
                # Sort by length and pick the best result
                best_source, best_text = max(all_results, key=lambda x: len(x[1]))
                
                # Copy to clipboard
                pyperclip.copy(best_text)
                
                result_dialog = QtWidgets.QMessageBox()
                result_dialog.setWindowTitle("🤖 AI-Enhanced OCR Results")
                result_dialog.setText(f"✅ Best Result ({len(best_text)} chars):\n\n{best_text}")
                result_dialog.setInformativeText(f"✓ Copied to clipboard!\n🧠 Source: {best_source}")
                
                # Show all results in details
                details = "All OCR Results:\n\n"
                for source, text in all_results:
                    details += f"{source}: {text}\n\n"
                result_dialog.setDetailedText(details)
                result_dialog.exec_()
            else:
                # Save processed image for debugging
                processed_image.save("/tmp/debug_ocr.png")
                
                QtWidgets.QMessageBox.warning(None, "No Text Found", 
                    "No text could be extracted with any method.\n\n"
                    "Tips:\n"
                    "• Try selecting just the text area without borders\n"
                    "• Ensure good contrast between text and background\n"
                    "• Select larger text if possible\n\n"
                    "Processed image saved to /tmp/debug_ocr.png for inspection.")
                
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            QtWidgets.QMessageBox.critical(None, "OCR Error", f"AI-Enhanced OCR failed: {str(e)}")

    def debug_ocr(self):
        """Debug OCR with current clipboard or test image"""
        try:
            # Create a test with current screen center
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0)
            
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            
            # Take center area for debugging
            center_x, center_y = w // 2, h // 2
            test_area = qimg.copy(center_x - 150, center_y - 75, 300, 150)
            
            buffer = test_area.bits().asstring(test_area.byteCount())
            pil_image = Image.frombuffer("RGB", (300, 150), buffer, "raw", "RGB", 0, 1)
            
            # Save original
            pil_image.save("/tmp/debug_original.png")
            
            # Process and save
            processed = super_preprocess_for_ocr(pil_image)
            processed.save("/tmp/debug_processed.png")
            
            # Test both OCR methods
            keras_text = ""
            try:
                predictions = pipeline.recognize([pil_image])
                keras_text = ' '.join([text for text, box in predictions[0]]) if predictions[0] else ""
            except Exception as e:
                keras_text = f"Keras-OCR error: {e}"
            
            tesseract_text = pytesseract.image_to_string(processed, config=r'--oem 3 --psm 6').strip()
            
            QtWidgets.QMessageBox.information(None, "🧪 Debug OCR", 
                f"Debug OCR completed!\n\n"
                f"Original: /tmp/debug_original.png\n"
                f"Processed: /tmp/debug_processed.png\n\n"
                f"🤖 Keras-OCR: {keras_text[:50] if keras_text else 'No text found'}\n"
                f"🔤 Tesseract: {tesseract_text[:50] if tesseract_text else 'No text found'}")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Debug Error", f"Debug failed: {str(e)}")

    def start_circle_search(self):
        print("Starting Circle to Search...")
        self.selector = ScreenSelector(self.process_circle_search)
        self.selector.show()

    def process_circle_search(self, image):
        try:
            # Try keras-OCR first
            text = ""
            try:
                predictions = pipeline.recognize([image])
                text = ' '.join([text for text, box in predictions[0]]) if predictions[0] else ""
            except:
                # Fallback to pytesseract
                processed_image = super_preprocess_for_ocr(image)
                text = pytesseract.image_to_string(processed_image, config=r'--oem 3 --psm 6').strip()
            
            if not text:
                QtWidgets.QMessageBox.warning(None, "No Text", "No text found in selection.")
                return
            
            question, ok = QtWidgets.QInputDialog.getText(None, "🔍 Circle to Search", 
                f"📝 Found: {text}\n\n❓ Your question:")
            
            if not ok or not question.strip():
                return
            
            try:
                ai_endpoint = cfg.get("ai_endpoint", "http://127.0.0.1:8755/ask")
                response = requests.post(ai_endpoint, 
                    json={"question": question, "context": text}, timeout=30)
                
                if response.status_code == 200:
                    answer = response.json().get("answer", "No answer")
                    QtWidgets.QMessageBox.information(None, "🤖 AI Answer", 
                        f"Q: {question}\n\nA: {answer}")
                else:
                    QtWidgets.QMessageBox.critical(None, "AI Error", "AI service unavailable")
                    
            except Exception as e:
                QtWidgets.QMessageBox.critical(None, "Connection Error", 
                    f"Could not connect to AI: {str(e)}")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "Error", f"Circle to Search failed: {str(e)}")

    def quit_app(self):
        self.hide()
        QtWidgets.QApplication.quit()

def main():
    app = QtWidgets.QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
        QtWidgets.QMessageBox.critical(None, "System Tray", "System tray not available.")
        sys.exit(1)
    
    tray = TrayApp()
    tray.show()
    app.tray_instance = tray
    
    tray.showMessage("🚀 AI-Enhanced OCR Ready", 
        "Advanced OCR with trained keras-OCR model!\nRight-click tray for options.", 
        QtWidgets.QSystemTrayIcon.Information, 4000)
    
    print("AI-Enhanced OCR with trained model started!")
    print(f"Weights path: {WEIGHTS_PATH}")
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
