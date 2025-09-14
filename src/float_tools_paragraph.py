import os, yaml, sys
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image, ImageGrab, ImageOps, ImageFilter, ImageEnhance
import pytesseract, requests, pyperclip
import numpy as np

BASE = os.path.dirname(os.path.abspath(__file__))
CONF = os.path.join(os.path.dirname(BASE), "config", "config.yaml")
with open(CONF, "r") as f:
    cfg = yaml.safe_load(f)

def ultra_preprocess_paragraph(image):
    """Ultra preprocessing specifically for paragraph text"""
    
    # Convert to grayscale
    if image.mode != 'L':
        image = ImageOps.grayscale(image)
    
    # Save original size for reference
    orig_width, orig_height = image.size
    
    # Scale up significantly (5x for small text)
    scale_factor = 5
    image = image.resize((orig_width * scale_factor, orig_height * scale_factor), Image.LANCZOS)
    
    # Extreme contrast enhancement
    enhancer = ImageEnhance.Contrast(image)
    image = enhancer.enhance(5.0)
    
    # Convert to numpy for advanced processing
    img_array = np.array(image)
    
    # Auto-detect if we need to invert (white text on dark background)
    mean_intensity = np.mean(img_array)
    if mean_intensity < 127:
        img_array = 255 - img_array
    
    # Adaptive threshold with multiple methods
    from PIL import ImageFilter
    
    # Method 1: Otsu's threshold
    threshold = np.mean(img_array) * 0.8
    binary1 = np.where(img_array > threshold, 255, 0).astype(np.uint8)
    
    # Method 2: Median-based threshold  
    median_val = np.median(img_array)
    binary2 = np.where(img_array > median_val, 255, 0).astype(np.uint8)
    
    # Use the method that creates more defined text
    if np.sum(binary1 == 0) < np.sum(binary2 == 0):  # Less black pixels = cleaner
        img_array = binary1
    else:
        img_array = binary2
    
    # Convert back to PIL
    image = Image.fromarray(img_array, mode='L')
    
    # Morphological operations to clean up
    # Remove small noise
    image = image.filter(ImageFilter.MedianFilter(size=3))
    
    # Sharpen text edges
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
        painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 120))
        
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end).normalized()
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
            painter.fillRect(rect, QtCore.Qt.transparent)
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
            painter.setPen(QtGui.QPen(QtGui.QColor(0, 255, 255), 3))  # Cyan border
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
        
        if rect.width() > 50 and rect.height() > 20:
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0, rect.x(), rect.y(), rect.width(), rect.height())
            
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            buffer = qimg.bits().asstring(qimg.byteCount())
            pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
            
            self.callback(pil_image)
        else:
            QtWidgets.QMessageBox.information(None, "Selection Too Small", 
                "Please select a larger text area.")
        
        self.close()

class TrayApp(QtWidgets.QSystemTrayIcon):
    def __init__(self):
        app = QtWidgets.QApplication.instance()
        icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        super().__init__(icon)
        
        self.menu = QtWidgets.QMenu()
        
        self.paragraph_ocr = QtWidgets.QAction("📄 Paragraph OCR", self)
        self.save_debug = QtWidgets.QAction("💾 Save Debug Images", self)
        self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
        self.menu.addAction(self.paragraph_ocr)
        self.menu.addAction(self.save_debug)
        self.menu.addSeparator()
        self.menu.addAction(self.quit_action)
        
        self.paragraph_ocr.triggered.connect(self.start_paragraph_ocr)
        self.save_debug.triggered.connect(self.toggle_debug)
        self.quit_action.triggered.connect(self.quit_app)
        
        self.setContextMenu(self.menu)
        self.setToolTip("Paragraph OCR - Ultra Enhanced")
        
        self.save_debug_images = True

    def start_paragraph_ocr(self):
        print("Starting Paragraph OCR...")
        self.selector = ScreenSelector(self.process_paragraph_ocr)
        self.selector.show()

    def process_paragraph_ocr(self, image):
        try:
            # Save original if debug enabled
            if self.save_debug_images:
                image.save(os.path.expanduser("~/debug_original.png"))
                print("Original image saved to ~/debug_original.png")
            
            # Ultra preprocessing
            processed_image = ultra_preprocess_paragraph(image)
            
            if self.save_debug_images:
                processed_image.save(os.path.expanduser("~/debug_processed.png"))
                print("Processed image saved to ~/debug_processed.png")
            
            # Multiple OCR attempts with paragraph-specific settings
            configs = [
                r'--oem 3 --psm 4',   # Single column of text of variable sizes
                r'--oem 3 --psm 6',   # Single uniform block of text
                r'--oem 3 --psm 11',  # Sparse text, find as much text as possible
                r'--oem 3 --psm 12',  # Sparse text with OSD (orientation detection)
            ]
            
            results = []
            for config in configs:
                try:
                    text = pytesseract.image_to_string(processed_image, config=config).strip()
                    if text and len(text) > 10:  # Only keep substantial results
                        results.append((text, config))
                        print(f"Config {config}: Found {len(text)} chars")
                except Exception as e:
                    print(f"Config {config} failed: {e}")
                    continue
            
            if results:
                # Pick the longest result
                best_text, best_config = max(results, key=lambda x: len(x[0]))
                
                # Basic cleanup
                # Remove common OCR artifacts
                import re
                cleaned_text = re.sub(r'\s+', ' ', best_text)  # Normalize whitespace
                cleaned_text = re.sub(r'[^\w\s\.,\!\?\-\(\)]', '', cleaned_text)  # Remove weird chars
                
                # Copy to clipboard
                pyperclip.copy(cleaned_text)
                
                # Show result
                result_dialog = QtWidgets.QMessageBox()
                result_dialog.setWindowTitle("📄 Paragraph OCR Success")
                result_dialog.setText(f"✅ Extracted {len(cleaned_text)} characters")
                result_dialog.setInformativeText(f"Preview:\n{cleaned_text[:200]}{'...' if len(cleaned_text) > 200 else ''}\n\n✓ Copied to clipboard!")
                result_dialog.setDetailedText(f"Best config: {best_config}\n\nFull text:\n{cleaned_text}")
                
                if self.save_debug_images:
                    result_dialog.setInformativeText(
                        result_dialog.informativeText() + 
                        f"\n\n🔍 Debug images saved to:\n• ~/debug_original.png\n• ~/debug_processed.png"
                    )
                
                result_dialog.exec_()
            else:
                QtWidgets.QMessageBox.warning(None, "No Text Found", 
                    f"Could not extract text from selection.\n\n"
                    f"Debug info:\n"
                    f"• Original image: ~/debug_original.png\n"
                    f"• Processed image: ~/debug_processed.png\n\n"
                    f"Tips:\n"
                    f"• Select only text areas (avoid images/graphics)\n"
                    f"• Ensure good contrast\n"
                    f"• Try smaller, focused selections")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(None, "OCR Error", 
                f"Paragraph OCR failed: {str(e)}")

    def toggle_debug(self):
        self.save_debug_images = not self.save_debug_images
        status = "enabled" if self.save_debug_images else "disabled"
        QtWidgets.QMessageBox.information(None, "Debug Images", f"Debug image saving {status}!")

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
    
    tray.showMessage("📄 Paragraph OCR Ready", 
        "Ultra-enhanced OCR for complex text!\nDebug images saved to home directory.", 
        QtWidgets.QSystemTrayIcon.Information, 4000)
    
    print("Paragraph OCR Tools started!")
    print("Debug images will be saved to ~/debug_original.png and ~/debug_processed.png")
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
