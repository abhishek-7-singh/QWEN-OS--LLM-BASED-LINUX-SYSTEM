
# import os, yaml, sys, json, traceback
# from PyQt5 import QtWidgets, QtGui, QtCore
# from PIL import Image, ImageOps, ImageFilter, ImageEnhance
# import pytesseract, requests, pyperclip
# import numpy as np
# import keras_ocr
# import threading
# from datetime import datetime

# class AdvancedOCRTool(QtWidgets.QSystemTrayIcon):
#     def __init__(self):
#         app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
#         icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
#         super().__init__(icon)
        
#         # Initialize keras_ocr with your trained weights
#         self.pipeline = keras_ocr.pipeline.Pipeline()
#         self.MODEL_PATH = "/home/shawn/aios-skin/keras_ocr_trained_weights.h5"
        
#         try:
#             # CORRECT method for loading trained weights
#             self.pipeline.recognizer.training_model.load_weights(self.MODEL_PATH)
#             print(f"✅ Loaded trained keras-OCR weights from {self.MODEL_PATH}")
#             self.weights_loaded = True
#         except Exception as e:
#             print(f"⚠️ Could not load trained weights: {e}")
#             print("Continuing with pre-trained keras-OCR model")
#             self.weights_loaded = False
        
#         # Configuration
#         self.config = self.load_config()
#         self.last_recognized_text = ""
        
#         self.create_menu()
#         self.setContextMenu(self.menu)
#         self.setToolTip("🤖 Advanced AI-Enhanced OCR Tool\nRight-click for options")

#     def load_config(self):
#         """Load configuration from YAML file"""
#         config_path = os.path.expanduser("~/.config/advanced-ocr/config.yaml")
#         default_config = {
#             "ai_endpoint": "http://127.0.0.1:8755/ask",
#             "openai_api_key": "",
#             "openai_endpoint": "https://api.openai.com/v1/chat/completions",
#             "debug_mode": True,
#             "save_debug_images": True
#         }
        
#         try:
#             os.makedirs(os.path.dirname(config_path), exist_ok=True)
#             if os.path.exists(config_path):
#                 with open(config_path, 'r') as f:
#                     return {**default_config, **yaml.safe_load(f)}
#             else:
#                 with open(config_path, 'w') as f:
#                     yaml.dump(default_config, f)
#                 return default_config
#         except:
#             return default_config

#     def create_menu(self):
#         """Create system tray menu"""
#         self.menu = QtWidgets.QMenu()
        
#         # Main OCR features
#         self.ocr_action = QtWidgets.QAction("🎯 Smart OCR Selection", self)
#         self.quick_ocr_action = QtWidgets.QAction("⚡ Quick OCR", self)
#         self.document_ocr_action = QtWidgets.QAction("📄 Document OCR", self)
        
#         # Text processing
#         self.view_last_action = QtWidgets.QAction("👁️ View Last Result", self)
#         self.edit_text_action = QtWidgets.QAction("✏️ Edit Last Text", self)
#         self.beautify_action = QtWidgets.QAction("✨ Beautify Text", self)
#         self.summarize_action = QtWidgets.QAction("📝 AI Summarize", self)
#         self.save_to_doc_action = QtWidgets.QAction("💾 Save to Document", self)
        
#         # Utilities
#         self.debug_action = QtWidgets.QAction("🔧 Debug Test", self)
#         self.settings_action = QtWidgets.QAction("⚙️ Settings", self)
#         self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
#         # Add actions to menu
#         self.menu.addAction(self.ocr_action)
#         self.menu.addAction(self.quick_ocr_action)
#         self.menu.addAction(self.document_ocr_action)
#         self.menu.addSeparator()
#         self.menu.addAction(self.view_last_action)
#         self.menu.addAction(self.edit_text_action)
#         self.menu.addAction(self.beautify_action)
#         self.menu.addAction(self.summarize_action)
#         self.menu.addAction(self.save_to_doc_action)
#         self.menu.addSeparator()
#         self.menu.addAction(self.debug_action)
#         self.menu.addAction(self.settings_action)
#         self.menu.addAction(self.quit_action)
        
#         # Connect actions
#         self.ocr_action.triggered.connect(self.start_smart_ocr)
#         self.quick_ocr_action.triggered.connect(self.start_quick_ocr)
#         self.document_ocr_action.triggered.connect(self.start_document_ocr)
#         self.view_last_action.triggered.connect(self.view_last_result)
#         self.edit_text_action.triggered.connect(self.edit_last_text)
#         self.beautify_action.triggered.connect(self.beautify_text)
#         self.summarize_action.triggered.connect(self.summarize_text)
#         self.save_to_doc_action.triggered.connect(self.save_to_document)
#         self.debug_action.triggered.connect(self.debug_test)
#         self.settings_action.triggered.connect(self.show_settings)
#         self.quit_action.triggered.connect(self.quit_app)

#     def get_active_window(self):
#         """Get active window as parent for dialogs"""
#         return QtWidgets.QApplication.activeWindow()

#     def minimal_preprocess_for_keras(self, image):
#         """Minimal preprocessing to match your Windows success"""
#         try:
#             # Convert to RGB if needed (keras-OCR expects RGB)
#             if image.mode == 'RGBA':
#                 background = Image.new('RGB', image.size, (255, 255, 255))
#                 background.paste(image, mask=image.split()[-1])
#                 image = background
#             elif image.mode == 'L':
#                 image = Image.merge('RGB', (image, image, image))
#             elif image.mode != 'RGB':
#                 image = image.convert('RGB')
            
#             # Only upscale if image is very small
#             width, height = image.size
#             if width < 300 or height < 100:
#                 scale_factor = max(300/width, 100/height)
#                 new_width = int(width * scale_factor)
#                 new_height = int(height * scale_factor)
#                 image = image.resize((new_width, new_height), Image.LANCZOS)
            
#             # Save debug image
#             if self.config.get('save_debug_images', True):
#                 timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#                 debug_path = f"/tmp/keras_input_{timestamp}.png"
#                 image.save(debug_path)
#                 print(f"Debug: Saved keras input to {debug_path}")
            
#             return image
#         except Exception as e:
#             print(f"Preprocessing error: {e}")
#             return image

#     def enhanced_preprocess_for_pytesseract(self, image):
#         """Enhanced preprocessing for pytesseract fallback"""
#         try:
#             # Convert to grayscale
#             if image.mode != 'L':
#                 image = ImageOps.grayscale(image)
            
#             # Scale up for better recognition
#             width, height = image.size
#             image = image.resize((width * 3, height * 3), Image.LANCZOS)
            
#             # Moderate contrast enhancement
#             enhancer = ImageEnhance.Contrast(image)
#             image = enhancer.enhance(2.5)
            
#             # Sharpen
#             image = image.filter(ImageFilter.SHARPEN)
            
#             # Convert to numpy for thresholding
#             img_array = np.array(image)
            
#             # Adaptive thresholding
#             mean_val = np.mean(img_array)
#             if mean_val < 128:  # Dark background
#                 img_array = 255 - img_array
            
#             # Binary threshold
#             threshold = np.percentile(img_array, 70)  # More robust than mean
#             img_array = np.where(img_array > threshold, 255, 0).astype(np.uint8)
            
#             # Convert back to PIL
#             image = Image.fromarray(img_array, 'L')
            
#             # Noise reduction
#             image = image.filter(ImageFilter.MedianFilter(size=3))
            
#             # Save debug image
#             if self.config.get('save_debug_images', True):
#                 timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#                 debug_path = f"/tmp/tesseract_input_{timestamp}.png"
#                 image.save(debug_path)
#                 print(f"Debug: Saved tesseract input to {debug_path}")
            
#             return image
#         except Exception as e:
#             print(f"Tesseract preprocessing error: {e}")
#             return image

#     def extract_text_with_keras(self, image):
#         """Extract text using your trained keras-OCR model"""
#         try:
#             # Minimal preprocessing for keras
#             processed_image = self.minimal_preprocess_for_keras(image)
#             img_array = np.array(processed_image)
            
#             # Use your trained model
#             predictions = self.pipeline.recognize([img_array])
            
#             if predictions and predictions[0]:
#                 # Extract text and sort by y-coordinate for reading order
#                 text_boxes = [(text, box) for text, box in predictions[0]]
#                 if text_boxes:
#                     # Sort by y-coordinate (top to bottom), then x-coordinate (left to right)
#                     text_boxes.sort(key=lambda item: (item[1][0][1], item[1][0][0]))
#                     text = ' '.join([text for text, box in text_boxes])
                    
#                     print(f"Keras-OCR extracted: {len(text)} characters")
#                     return text.strip()
            
#             return ""
#         except Exception as e:
#             print(f"Keras-OCR extraction error: {e}")
#             traceback.print_exc()
#             return ""

#     def extract_text_with_tesseract(self, image):
#         """Extract text using pytesseract as fallback"""
#         try:
#             # Enhanced preprocessing for tesseract
#             processed_image = self.enhanced_preprocess_for_pytesseract(image)
            
#             # Multiple tesseract configurations for better results
#             configs = [
#                 r'--oem 3 --psm 6',   # Block of text
#                 r'--oem 3 --psm 4',   # Single column of text
#                 r'--oem 3 --psm 3',   # Fully automatic page segmentation
#                 r'--oem 3 --psm 7',   # Single text line
#                 r'--oem 3 --psm 8',   # Single word
#             ]
            
#             best_text = ""
#             best_confidence = 0
            
#             for config in configs:
#                 try:
#                     # Get text with confidence
#                     data = pytesseract.image_to_data(processed_image, config=config, output_type=pytesseract.Output.DICT)
                    
#                     # Calculate average confidence
#                     confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
#                     if confidences:
#                         avg_confidence = sum(confidences) / len(confidences)
#                         text = ' '.join([data['text'][i] for i in range(len(data['text'])) if int(data['conf'][i]) > 30])
                        
#                         if avg_confidence > best_confidence and len(text) > len(best_text):
#                             best_confidence = avg_confidence
#                             best_text = text
#                 except:
#                     continue
            
#             print(f"Tesseract extracted: {len(best_text)} characters (confidence: {best_confidence:.1f})")
#             return best_text.strip()
#         except Exception as e:
#             print(f"Tesseract extraction error: {e}")
#             return ""

#     def extract_text_advanced(self, image):
#         """Advanced text extraction using both keras and tesseract"""
#         try:
#             # Try keras-OCR first (your trained model)
#             keras_text = self.extract_text_with_keras(image)
            
#             # Try tesseract as fallback/comparison
#             tesseract_text = self.extract_text_with_tesseract(image)
            
#             # Choose best result based on length and quality
#             if keras_text and len(keras_text) > 10:
#                 if len(keras_text) >= len(tesseract_text) * 0.7:  # Keras result is reasonable
#                     source = "🤖 Keras-OCR (Your Trained Model)"
#                     final_text = keras_text
#                 else:
#                     source = "🔤 Tesseract (Better Length)"
#                     final_text = tesseract_text
#             elif tesseract_text:
#                 source = "🔤 Tesseract (Fallback)"
#                 final_text = tesseract_text
#             else:
#                 source = "❌ No OCR"
#                 final_text = keras_text or tesseract_text or ""
            
#             print(f"Final choice: {source}")
#             return final_text, source
#         except Exception as e:
#             print(f"Advanced extraction error: {e}")
#             traceback.print_exc()
#             return "", "❌ Error"

#     def start_smart_ocr(self):
#         """Start smart OCR with area selection"""
#         print("Starting Smart OCR selection...")
#         self.selector = AdvancedScreenSelector(self.process_smart_ocr)
#         self.selector.show()

#     def start_quick_ocr(self):
#         """Quick OCR without preview"""
#         print("Starting Quick OCR...")
#         self.selector = AdvancedScreenSelector(self.process_quick_ocr)
#         self.selector.show()

#     def start_document_ocr(self):
#         """Document-optimized OCR"""
#         print("Starting Document OCR...")
#         self.selector = AdvancedScreenSelector(self.process_document_ocr)
#         self.selector.show()

#     def process_smart_ocr(self, image):
#         """Process smart OCR with full dialog"""
#         try:
#             parent_window = self.get_active_window()
            
#             progress = QtWidgets.QProgressDialog("🤖 Processing with AI-trained model...", "Cancel", 0, 100, parent_window)
#             progress.setWindowTitle("Smart OCR Processing")
#             progress.setWindowModality(QtCore.Qt.WindowModal)
#             progress.show()
#             progress.setValue(20)
#             QtWidgets.QApplication.processEvents()
            
#             # Extract text
#             extracted_text, source = self.extract_text_advanced(image)
#             self.last_recognized_text = extracted_text
            
#             progress.setValue(100)
#             progress.close()
            
#             if extracted_text:
#                 # Copy to clipboard
#                 pyperclip.copy(extracted_text)
                
#                 # Show result dialog - FIXED: Use None as parent
#                 dialog = AdvancedResultDialog(extracted_text, source, parent=parent_window)
#                 dialog.exec_()
#             else:
#                 QtWidgets.QMessageBox.warning(parent_window, "No Text Found", 
#                     "No text could be extracted from the selected area.\n\n"
#                     "Tips:\n"
#                     "• Select text with good contrast\n"
#                     "• Ensure text is large enough\n"
#                     "• Avoid selecting borders or backgrounds")
                    
#         except Exception as e:
#             if 'progress' in locals():
#                 progress.close()
#             QtWidgets.QMessageBox.critical(self.get_active_window(), "OCR Error", 
#                 f"Smart OCR failed: {str(e)}\n\n{traceback.format_exc()}")

#     def process_quick_ocr(self, image):
#         """Process quick OCR with minimal UI"""
#         try:
#             extracted_text, source = self.extract_text_advanced(image)
#             self.last_recognized_text = extracted_text
            
#             if extracted_text:
#                 pyperclip.copy(extracted_text)
#                 self.show_notification("Quick OCR Complete", 
#                     f"Extracted {len(extracted_text)} characters\n"
#                     f"Source: {source}\n"
#                     f"✓ Copied to clipboard!")
#             else:
#                 self.show_notification("Quick OCR Failed", "No text found in selection")
                
#         except Exception as e:
#             self.show_notification("Quick OCR Error", f"Failed: {str(e)}")

#     def process_document_ocr(self, image):
#         """Process document OCR with table/column awareness"""
#         try:
#             parent_window = self.get_active_window()
            
#             # Enhanced preprocessing for documents
#             if image.mode != 'RGB':
#                 image = image.convert('RGB')
            
#             # Document-specific processing
#             extracted_text, source = self.extract_text_advanced(image)
#             self.last_recognized_text = extracted_text
            
#             if extracted_text:
#                 # Post-process for better document structure
#                 lines = extracted_text.split('\n')
#                 processed_lines = []
                
#                 for line in lines:
#                     line = line.strip()
#                     if line:
#                         processed_lines.append(line)
                
#                 final_text = '\n'.join(processed_lines)
#                 pyperclip.copy(final_text)
                
#                 # FIXED: Use parent_window as parent
#                 dialog = AdvancedResultDialog(final_text, f"{source} + Document Processing", parent=parent_window)
#                 dialog.exec_()
#             else:
#                 QtWidgets.QMessageBox.warning(parent_window, "Document OCR Failed", "No text found")
                
#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self.get_active_window(), "Document OCR Error", f"Failed: {str(e)}")

#     def view_last_result(self):
#         """View last OCR result"""
#         if self.last_recognized_text:
#             # FIXED: Use get_active_window() as parent
#             dialog = AdvancedResultDialog(self.last_recognized_text, "Last Result", parent=self.get_active_window())
#             dialog.exec_()
#         else:
#             QtWidgets.QMessageBox.information(self.get_active_window(), "No Results", "No previous OCR results to display")

#     def edit_last_text(self):
#         """Edit last recognized text"""
#         if self.last_recognized_text:
#             # FIXED: Use get_active_window() as parent
#             dialog = TextEditDialog(self.last_recognized_text, parent=self.get_active_window())
#             if dialog.exec_() == QtWidgets.QDialog.Accepted:
#                 self.last_recognized_text = dialog.get_text()
#                 pyperclip.copy(self.last_recognized_text)
#                 self.show_notification("Text Updated", "Edited text copied to clipboard!")
#         else:
#             QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No previous text to edit")

#     def beautify_text(self):
#         """Beautify last recognized text"""
#         if not self.last_recognized_text:
#             QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No text to beautify")
#             return
        
#         try:
#             # Simple beautification
#             lines = self.last_recognized_text.split('\n')
#             beautified_lines = []
            
#             for line in lines:
#                 line = line.strip()
#                 if line:
#                     # Fix common OCR issues
#                     line = line.replace('  ', ' ')  # Double spaces
#                     line = line.replace(' .', '.')  # Space before period
#                     line = line.replace(' ,', ',')  # Space before comma
#                     line = line.replace(' ;', ';')  # Space before semicolon
#                     line = line.replace(' :', ':')  # Space before colon
#                     line = line.replace('( ', '(')   # Space after opening parenthesis
#                     line = line.replace(' )', ')')   # Space before closing parenthesis
#                     beautified_lines.append(line)
            
#             beautified_text = '\n'.join(beautified_lines)
#             self.last_recognized_text = beautified_text
#             pyperclip.copy(beautified_text)
            
#             # FIXED: Use get_active_window() as parent
#             dialog = AdvancedResultDialog(beautified_text, "✨ Beautified Text", parent=self.get_active_window())
#             dialog.exec_()
            
#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self.get_active_window(), "Beautify Error", f"Failed: {str(e)}")

#     def summarize_text(self):
#         """Summarize text using AI"""
#         if not self.last_recognized_text:
#             QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No text to summarize")
#             return
        
#         try:
#             parent_window = self.get_active_window()
            
#             progress = QtWidgets.QProgressDialog("🤖 AI Summarizing...", "Cancel", 0, 100, parent_window)
#             progress.setWindowTitle("AI Processing")
#             progress.show()
#             progress.setValue(50)
#             QtWidgets.QApplication.processEvents()
            
#             # Call AI service
#             response = requests.post(
#                 self.config.get("ai_endpoint", "http://127.0.0.1:8755/ask"),
#                 json={
#                     "question": "Please summarize this text concisely, keeping key information:",
#                     "context": self.last_recognized_text
#                 },
#                 timeout=30
#             )
            
#             progress.setValue(100)
#             progress.close()
            
#             if response.status_code == 200:
#                 summary = response.json().get("answer", "No summary generated")
#                 # FIXED: Use parent_window as parent
#                 dialog = AdvancedResultDialog(summary, "🤖 AI Summary", parent=parent_window)
#                 dialog.exec_()
#             else:
#                 QtWidgets.QMessageBox.critical(parent_window, "AI Error", "AI service unavailable")
                
#         except Exception as e:
#             if 'progress' in locals():
#                 progress.close()
#             QtWidgets.QMessageBox.critical(self.get_active_window(), "AI Error", f"Summarization failed: {str(e)}")

#     def save_to_document(self):
#         """Save text to document"""
#         if not self.last_recognized_text:
#             QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No text to save")
#             return
        
#         try:
#             parent_window = self.get_active_window()
            
#             filename, _ = QtWidgets.QFileDialog.getSaveFileName(
#                 parent_window, "Save OCR Text", f"ocr_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
#                 "Text Files (*.txt);;All Files (*)"
#             )
            
#             if filename:
#                 with open(filename, 'w', encoding='utf-8') as f:
#                     f.write(f"# OCR Result - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
#                     f.write(f"# Source: Advanced OCR Tool\n")
#                     f.write(f"# Length: {len(self.last_recognized_text)} characters\n\n")
#                     f.write(self.last_recognized_text)
                
#                 self.show_notification("Document Saved", f"Text saved to {filename}")
                
#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self.get_active_window(), "Save Error", f"Failed to save: {str(e)}")

#     def debug_test(self):
#         """Debug test OCR functionality"""
#         try:
#             # Create test image area
#             screen = QtWidgets.QApplication.primaryScreen()
#             screenshot = screen.grabWindow(0)
            
#             qimg = screenshot.toImage()
#             w, h = qimg.width(), qimg.height()
            
#             # Take center area for testing
#             center_x, center_y = w // 2, h // 2
#             test_area = qimg.copy(center_x - 200, center_y - 100, 400, 200)
            
#             buffer = test_area.bits().asstring(test_area.byteCount())
#             pil_image = Image.frombuffer("RGB", (400, 200), buffer, "raw", "RGB", 0, 1)
            
#             # Test OCR
#             keras_text = self.extract_text_with_keras(pil_image)
#             tesseract_text = self.extract_text_with_tesseract(pil_image)
            
#             debug_info = f"""🔧 Debug Test Results

# 🤖 Keras-OCR Result ({len(keras_text)} chars):
# {keras_text[:200]}{'...' if len(keras_text) > 200 else ''}

# 🔤 Tesseract Result ({len(tesseract_text)} chars):
# {tesseract_text[:200]}{'...' if len(tesseract_text) > 200 else ''}

# ⚙️ System Info:
# - Weights loaded: {'✅ Yes' if self.weights_loaded else '❌ No'}
# - Model path: {self.MODEL_PATH}
# - Debug images: {'✅ Enabled' if self.config.get('save_debug_images') else '❌ Disabled'}
# - Test area: {test_area.width()}x{test_area.height()} pixels"""
            
#             QtWidgets.QMessageBox.information(self.get_active_window(), "Debug Test Results", debug_info)
            
#         except Exception as e:
#             QtWidgets.QMessageBox.critical(self.get_active_window(), "Debug Error", f"Debug test failed: {str(e)}")

#     def show_settings(self):
#         """Show settings dialog"""
#         # FIXED: Use get_active_window() as parent
#         dialog = SettingsDialog(self.config, parent=self.get_active_window())
#         if dialog.exec_() == QtWidgets.QDialog.Accepted:
#             self.config = dialog.get_config()
#             # Save config
#             try:
#                 config_path = os.path.expanduser("~/.config/advanced-ocr/config.yaml")
#                 with open(config_path, 'w') as f:
#                     yaml.dump(self.config, f)
#                 self.show_notification("Settings Saved", "Configuration updated successfully!")
#             except Exception as e:
#                 QtWidgets.QMessageBox.warning(self.get_active_window(), "Save Error", f"Could not save settings: {e}")

#     def show_notification(self, title, message):
#         """Show system tray notification"""
#         self.showMessage(title, message, QtWidgets.QSystemTrayIcon.Information, 3000)

#     def quit_app(self):
#         """Quit application"""
#         self.hide()
#         QtWidgets.QApplication.quit()

# class AdvancedScreenSelector(QtWidgets.QWidget):
#     """Advanced screen selector with enhanced visual feedback"""
    
#     def __init__(self, callback):
#         super().__init__()
#         self.callback = callback
#         self.begin = QtCore.QPoint()
#         self.end = QtCore.QPoint()
#         self.selecting = False
        
#         # Full screen overlay
#         self.setWindowFlags(QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Tool)
#         self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
#         self.setWindowState(QtCore.Qt.WindowFullScreen)
#         self.setCursor(QtCore.Qt.CrossCursor)

#     def paintEvent(self, event):
#         """Enhanced paint event with better selection rectangle"""
#         painter = QtGui.QPainter(self)
        
#         # Semi-transparent overlay
#         painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 120))
        
#         if not self.begin.isNull() and not self.end.isNull():
#             rect = QtCore.QRect(self.begin, self.end).normalized()
            
#             # Clear selection area
#             painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
#             painter.fillRect(rect, QtCore.Qt.transparent)
            
#             # Draw selection border
#             painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
            
#             # Animated border effect
#             pen = QtGui.QPen(QtGui.QColor(0, 255, 0), 3)
#             pen.setStyle(QtCore.Qt.SolidLine)
#             painter.setPen(pen)
#             painter.drawRect(rect)
            
#             # Corner indicators
#             corner_size = 20
#             corner_pen = QtGui.QPen(QtGui.QColor(255, 255, 0), 2)
#             painter.setPen(corner_pen)
            
#             # Top-left corner
#             painter.drawLine(rect.x(), rect.y(), rect.x() + corner_size, rect.y())
#             painter.drawLine(rect.x(), rect.y(), rect.x(), rect.y() + corner_size)
            
#             # Top-right corner  
#             painter.drawLine(rect.x() + rect.width() - corner_size, rect.y(), rect.x() + rect.width(), rect.y())
#             painter.drawLine(rect.x() + rect.width(), rect.y(), rect.x() + rect.width(), rect.y() + corner_size)
            
#             # Bottom-left corner
#             painter.drawLine(rect.x(), rect.y() + rect.height() - corner_size, rect.x(), rect.y() + rect.height())
#             painter.drawLine(rect.x(), rect.y() + rect.height(), rect.x() + corner_size, rect.y() + rect.height())
            
#             # Bottom-right corner
#             painter.drawLine(rect.x() + rect.width() - corner_size, rect.y() + rect.height(), rect.x() + rect.width(), rect.y() + rect.height())
#             painter.drawLine(rect.x() + rect.width(), rect.y() + rect.height() - corner_size, rect.x() + rect.width(), rect.y() + rect.height())
            
#             # Size indicator
#             size_text = f"{rect.width()} × {rect.height()}"
#             painter.setPen(QtGui.QPen(QtGui.QColor(255, 255, 255), 1))
#             painter.drawText(rect.x() + 5, rect.y() - 5, size_text)

#     def mousePressEvent(self, event):
#         """Start selection"""
#         if event.button() == QtCore.Qt.LeftButton:
#             self.begin = event.pos()
#             self.end = event.pos()
#             self.selecting = True
#             self.update()

#     def mouseMoveEvent(self, event):
#         """Update selection"""
#         if self.selecting:
#             self.end = event.pos()
#             self.update()

#     def mouseReleaseEvent(self, event):
#         """Complete selection and capture"""
#         if event.button() == QtCore.Qt.LeftButton and self.selecting:
#             self.end = event.pos()
#             rect = QtCore.QRect(self.begin, self.end).normalized()
            
#             if rect.width() > 20 and rect.height() > 15:
#                 try:
#                     # High-DPI aware screenshot capture
#                     screen = QtWidgets.QApplication.primaryScreen()
#                     pixel_ratio = screen.devicePixelRatio()
                    
#                     screenshot = screen.grabWindow(
#                         0,
#                         int(rect.x() * pixel_ratio),
#                         int(rect.y() * pixel_ratio), 
#                         int(rect.width() * pixel_ratio),
#                         int(rect.height() * pixel_ratio)
#                     )
                    
#                     # Convert to PIL Image
#                     qimg = screenshot.toImage()
#                     w, h = qimg.width(), qimg.height()
                    
#                     # Ensure RGB format
#                     if qimg.format() != QtGui.QImage.Format_RGB888:
#                         qimg = qimg.convertToFormat(QtGui.QImage.Format_RGB888)
                    
#                     buffer = qimg.bits().asstring(qimg.byteCount())
#                     pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
                    
#                     # Save debug image
#                     timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#                     debug_path = f"/tmp/captured_{timestamp}.png"
#                     pil_image.save(debug_path)
#                     print(f"Debug: Saved captured area to {debug_path}")
                    
#                     self.close()
#                     self.callback(pil_image)
                    
#                 except Exception as e:
#                     print(f"Screenshot capture error: {e}")
#                     QtWidgets.QMessageBox.critical(None, "Capture Error", f"Failed to capture screenshot: {str(e)}")
#                     self.close()
#             else:
#                 QtWidgets.QMessageBox.information(None, "Selection Too Small", 
#                     "Please select a larger area (minimum 20×15 pixels)")
#                 self.close()

#     def keyPressEvent(self, event):
#         """Handle escape key"""
#         if event.key() == QtCore.Qt.Key_Escape:
#             self.close()

# class AdvancedResultDialog(QtWidgets.QDialog):
#     """Advanced result dialog with editing capabilities"""
    
#     def __init__(self, text, source, parent=None):
#         super().__init__(parent)
#         self.text = text
#         self.setWindowTitle("🤖 OCR Results")
#         self.setModal(True)
#         self.resize(800, 600)
        
#         # Set window icon
#         self.setWindowIcon(QtWidgets.QApplication.instance().style().standardIcon(QtWidgets.QStyle.SP_FileDialogDetailedView))
        
#         layout = QtWidgets.QVBoxLayout(self)
        
#         # Header
#         header_label = QtWidgets.QLabel(f"📊 Extraction Results - {source}")
#         header_label.setStyleSheet("font-size: 14px; font-weight: bold; padding: 10px; background-color: #f0f0f0; border-radius: 5px;")
#         layout.addWidget(header_label)
        
#         # Stats
#         word_count = len(text.split())
#         line_count = len(text.splitlines())
#         char_count = len(text)
#         stats_text = f"📏 Length: {char_count} characters | 📄 Lines: {line_count} | 📝 Words: {word_count}"
#         stats_label = QtWidgets.QLabel(stats_text)
#         stats_label.setStyleSheet("color: gray; padding: 5px; font-style: italic;")
#         layout.addWidget(stats_label)
        
#         # Text display/editor
#         self.text_edit = QtWidgets.QTextEdit()
#         self.text_edit.setPlainText(text)
#         self.text_edit.setFont(QtGui.QFont("Consolas", 11))
#         self.text_edit.setLineWrapMode(QtWidgets.QTextEdit.WidgetWidth)
#         layout.addWidget(self.text_edit)
        
#         # Buttons
#         button_layout = QtWidgets.QHBoxLayout()
        
#         copy_btn = QtWidgets.QPushButton("📋 Copy to Clipboard")
#         copy_btn.setToolTip("Copy text to clipboard")
#         copy_btn.clicked.connect(self.copy_text)
#         button_layout.addWidget(copy_btn)
        
#         save_btn = QtWidgets.QPushButton("💾 Save to File")
#         save_btn.setToolTip("Save text to a file")
#         save_btn.clicked.connect(self.save_text)
#         button_layout.addWidget(save_btn)
        
#         self.edit_btn = QtWidgets.QPushButton("✏️ Edit Text")
#         self.edit_btn.setToolTip("Toggle edit mode")
#         self.edit_btn.clicked.connect(self.toggle_edit_mode)
#         button_layout.addWidget(self.edit_btn)
        
#         close_btn = QtWidgets.QPushButton("❌ Close")
#         close_btn.setToolTip("Close dialog")
#         close_btn.clicked.connect(self.accept)
#         button_layout.addWidget(close_btn)
        
#         layout.addLayout(button_layout)
        
#         # Initially read-only
#         self.text_edit.setReadOnly(True)
#         self.edit_mode = False

#     def copy_text(self):
#         """Copy text to clipboard"""
#         text = self.text_edit.toPlainText()
#         pyperclip.copy(text)
#         QtWidgets.QMessageBox.information(self, "Text Copied", f"Copied {len(text)} characters to clipboard!")

#     def save_text(self):
#         """Save text to file"""
#         text = self.text_edit.toPlainText()
#         filename, _ = QtWidgets.QFileDialog.getSaveFileName(
#             self, "Save OCR Text", f"ocr_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
#             "Text Files (*.txt);;All Files (*)"
#         )
        
#         if filename:
#             try:
#                 with open(filename, 'w', encoding='utf-8') as f:
#                     f.write(f"# OCR Result - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
#                     f.write(f"# Source: Advanced OCR Tool\n")
#                     f.write(f"# Length: {len(text)} characters\n\n")
#                     f.write(text)
#                 QtWidgets.QMessageBox.information(self, "File Saved", f"Text saved to {filename}")
#             except Exception as e:
#                 QtWidgets.QMessageBox.critical(self, "Save Error", f"Could not save file: {e}")

#     def toggle_edit_mode(self):
#         """Toggle between read-only and edit mode"""
#         self.edit_mode = not self.edit_mode
#         self.text_edit.setReadOnly(not self.edit_mode)
        
#         if self.edit_mode:
#             self.edit_btn.setText("👁️ View Mode")
#             self.text_edit.setStyleSheet("background-color: #ffffcc; border: 2px solid #ffa500;")
#         else:
#             self.edit_btn.setText("✏️ Edit Text")
#             self.text_edit.setStyleSheet("")

# class TextEditDialog(QtWidgets.QDialog):
#     """Simple text editing dialog"""
    
#     def __init__(self, text, parent=None):
#         super().__init__(parent)
#         self.setWindowTitle("✏️ Edit Text")
#         self.setModal(True)
#         self.resize(700, 500)
        
#         # Set window icon
#         self.setWindowIcon(QtWidgets.QApplication.instance().style().standardIcon(QtWidgets.QStyle.SP_FileDialogDetailedView))
        
#         layout = QtWidgets.QVBoxLayout(self)
        
#         # Header
#         header_label = QtWidgets.QLabel("✏️ Text Editor")
#         header_label.setStyleSheet("font-size: 14px; font-weight: bold; padding: 10px; background-color: #e8f4fd; border-radius: 5px;")
#         layout.addWidget(header_label)
        
#         # Text editor
#         self.text_edit = QtWidgets.QTextEdit()
#         self.text_edit.setPlainText(text)
#         self.text_edit.setFont(QtGui.QFont("Consolas", 11))
#         self.text_edit.setLineWrapMode(QtWidgets.QTextEdit.WidgetWidth)
#         layout.addWidget(self.text_edit)
        
#         # Character count
#         self.char_count_label = QtWidgets.QLabel(f"Characters: {len(text)}")
#         self.char_count_label.setStyleSheet("color: gray; padding: 5px;")
#         layout.addWidget(self.char_count_label)
        
#         # Update character count on text change
#         self.text_edit.textChanged.connect(self.update_char_count)
        
#         # Buttons
#         button_layout = QtWidgets.QHBoxLayout()
        
#         ok_btn = QtWidgets.QPushButton("✅ Save Changes")
#         ok_btn.setToolTip("Save changes and close")
#         ok_btn.clicked.connect(self.accept)
#         button_layout.addWidget(ok_btn)
        
#         cancel_btn = QtWidgets.QPushButton("❌ Cancel")
#         cancel_btn.setToolTip("Cancel changes and close")
#         cancel_btn.clicked.connect(self.reject)
#         button_layout.addWidget(cancel_btn)
        
#         layout.addLayout(button_layout)

#     def update_char_count(self):
#         """Update character count label"""
#         text = self.text_edit.toPlainText()
#         self.char_count_label.setText(f"Characters: {len(text)} | Words: {len(text.split())}")

#     def get_text(self):
#         """Get edited text"""
#         return self.text_edit.toPlainText()

# class SettingsDialog(QtWidgets.QDialog):
#     """Settings configuration dialog"""
    
#     def __init__(self, config, parent=None):
#         super().__init__(parent)
#         self.config = config.copy()
#         self.setWindowTitle("⚙️ Advanced OCR Settings")
#         self.setModal(True)
#         self.resize(600, 500)
        
#         # Set window icon
#         self.setWindowIcon(QtWidgets.QApplication.instance().style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon))
        
#         layout = QtWidgets.QVBoxLayout(self)
        
#         # Header
#         header_label = QtWidgets.QLabel("⚙️ Configuration Settings")
#         header_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 15px; background-color: #f0f8ff; border-radius: 5px;")
#         layout.addWidget(header_label)
        
#         # Scroll area for settings
#         scroll = QtWidgets.QScrollArea()
#         scroll_widget = QtWidgets.QWidget()
#         scroll_layout = QtWidgets.QVBoxLayout(scroll_widget)
        
#         # AI Endpoint
#         ai_group = QtWidgets.QGroupBox("🤖 AI Service Configuration")
#         ai_group.setStyleSheet("QGroupBox { font-weight: bold; }")
#         ai_layout = QtWidgets.QFormLayout(ai_group)
        
#         self.ai_endpoint_edit = QtWidgets.QLineEdit(config.get("ai_endpoint", ""))
#         self.ai_endpoint_edit.setPlaceholderText("http://127.0.0.1:8755/ask")
#         ai_layout.addRow("AI Endpoint URL:", self.ai_endpoint_edit)
        
#         self.openai_key_edit = QtWidgets.QLineEdit(config.get("openai_api_key", ""))
#         self.openai_key_edit.setEchoMode(QtWidgets.QLineEdit.Password)
#         self.openai_key_edit.setPlaceholderText("Enter your OpenAI API key (optional)")
#         ai_layout.addRow("OpenAI API Key:", self.openai_key_edit)
        
#         scroll_layout.addWidget(ai_group)
        
#         # Debug Options
#         debug_group = QtWidgets.QGroupBox("🔧 Debug Options")
#         debug_group.setStyleSheet("QGroupBox { font-weight: bold; }")
#         debug_layout = QtWidgets.QVBoxLayout(debug_group)
        
#         self.debug_mode_check = QtWidgets.QCheckBox("Enable debug mode (verbose logging)")
#         self.debug_mode_check.setChecked(config.get("debug_mode", True))
#         debug_layout.addWidget(self.debug_mode_check)
        
#         self.save_debug_images_check = QtWidgets.QCheckBox("Save debug images to /tmp directory")
#         self.save_debug_images_check.setChecked(config.get("save_debug_images", True))
#         debug_layout.addWidget(self.save_debug_images_check)
        
#         scroll_layout.addWidget(debug_group)
        
#         # OCR Options
#         ocr_group = QtWidgets.QGroupBox("📝 OCR Options")
#         ocr_group.setStyleSheet("QGroupBox { font-weight: bold; }")
#         ocr_layout = QtWidgets.QVBoxLayout(ocr_group)
        
#         info_label = QtWidgets.QLabel("• Keras-OCR uses your trained model at /home/shawn/aios-skin/keras_ocr_trained_weights.h5\n• Tesseract is used as fallback OCR engine\n• Debug images help troubleshoot OCR issues")
#         info_label.setStyleSheet("color: gray; font-style: italic; padding: 10px; background-color: #f8f8f8; border-radius: 3px;")
#         info_label.setWordWrap(True)
#         ocr_layout.addWidget(info_label)
        
#         scroll_layout.addWidget(ocr_group)
        
#         scroll.setWidget(scroll_widget)
#         layout.addWidget(scroll)
        
#         # Buttons
#         button_layout = QtWidgets.QHBoxLayout()
        
#         reset_btn = QtWidgets.QPushButton("🔄 Reset to Defaults")
#         reset_btn.setToolTip("Reset all settings to default values")
#         reset_btn.clicked.connect(self.reset_to_defaults)
#         button_layout.addWidget(reset_btn)
        
#         button_layout.addStretch()  # Push buttons to the right
        
#         ok_btn = QtWidgets.QPushButton("✅ Save Settings")
#         ok_btn.setToolTip("Save settings and close")
#         ok_btn.clicked.connect(self.accept)
#         button_layout.addWidget(ok_btn)
        
#         cancel_btn = QtWidgets.QPushButton("❌ Cancel")
#         cancel_btn.setToolTip("Cancel changes and close")
#         cancel_btn.clicked.connect(self.reject)
#         button_layout.addWidget(cancel_btn)
        
#         layout.addLayout(button_layout)

#     def reset_to_defaults(self):
#         """Reset settings to default values"""
#         result = QtWidgets.QMessageBox.question(self, "Reset Settings", 
#             "Are you sure you want to reset all settings to default values?",
#             QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        
#         if result == QtWidgets.QMessageBox.Yes:
#             self.ai_endpoint_edit.setText("http://127.0.0.1:8755/ask")
#             self.openai_key_edit.setText("")
#             self.debug_mode_check.setChecked(True)
#             self.save_debug_images_check.setChecked(True)

#     def get_config(self):
#         """Get updated configuration"""
#         self.config["ai_endpoint"] = self.ai_endpoint_edit.text().strip()
#         self.config["openai_api_key"] = self.openai_key_edit.text().strip()
#         self.config["debug_mode"] = self.debug_mode_check.isChecked()
#         self.config["save_debug_images"] = self.save_debug_images_check.isChecked()
#         return self.config

# def main():
#     """Main application entry point"""
#     app = QtWidgets.QApplication(sys.argv)
#     app.setQuitOnLastWindowClosed(False)
    
#     # Set application properties
#     app.setApplicationName("Advanced OCR Tool")
#     app.setApplicationVersion("2.0")
#     app.setOrganizationName("AI Tools")
    
#     # Check system tray availability
#     if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
#         QtWidgets.QMessageBox.critical(None, "System Tray Error", 
#             "System tray is not available on this system.\n"
#             "Please enable system tray support in your desktop environment.")
#         sys.exit(1)
    
#     # Create and show tray application
#     try:
#         tray_app = AdvancedOCRTool()
#         tray_app.show()
        
#         # Show startup notification
#         tray_app.show_notification(
#             "🚀 Advanced OCR Ready", 
#             "AI-Enhanced OCR Tool with trained keras model!\n"
#             "Right-click tray icon for options."
#         )
        
#         print("🤖 Advanced OCR Tool started successfully!")
#         print("📊 Features available:")
#         print("  • 🎯 Smart OCR with trained keras model")
#         print("  • ⚡ Quick OCR for fast extraction")
#         print("  • 📄 Document OCR for complex layouts")  
#         print("  • ✏️ Text editing and beautification")
#         print("  • 🤖 AI summarization")
#         print("  • 💾 Save to document")
#         print("🔧 Right-click system tray icon to access features")
        
#         sys.exit(app.exec_())
        
#     except Exception as e:
#         print(f"❌ Failed to start application: {e}")
#         traceback.print_exc()
#         QtWidgets.QMessageBox.critical(None, "Startup Error", 
#             f"Failed to start Advanced OCR Tool:\n\n{str(e)}\n\n{traceback.format_exc()}")
#         sys.exit(1)

# if __name__ == "__main__":
#     main()


import os, yaml, sys, json, traceback
from PyQt5 import QtWidgets, QtGui, QtCore
from PIL import Image, ImageOps, ImageFilter, ImageEnhance, ImageStat
import pytesseract, requests, pyperclip
import numpy as np
import keras_ocr
import threading
from datetime import datetime
import cv2
from scipy import ndimage

class SmartImageProcessor:
    """Advanced image processing with adaptive preprocessing"""
    
    def __init__(self, config):
        self.config = config
        
    def analyze_image_quality(self, image):
        """Analyze image characteristics to choose optimal preprocessing"""
        try:
            # Convert to numpy array for analysis
            img_array = np.array(image)
            if len(img_array.shape) == 3:  # Color image
                gray_array = np.array(ImageOps.grayscale(image))
            else:
                gray_array = img_array
            
            # Calculate image statistics
            stats = {
                'brightness': np.mean(gray_array),
                'contrast': np.std(gray_array),
                'sharpness': self.calculate_sharpness(gray_array),
                'noise_level': self.calculate_noise_level(gray_array),
                'text_size': self.estimate_text_size(gray_array),
                'is_dark_background': np.mean(gray_array) < 128
            }
            
            if self.config.get('debug_mode', True):
                print(f"📊 Image Analysis: brightness={stats['brightness']:.1f}, "
                      f"contrast={stats['contrast']:.1f}, sharpness={stats['sharpness']:.3f}, "
                      f"noise={stats['noise_level']:.3f}, text_size={stats['text_size']}")
            
            return stats
            
        except Exception as e:
            print(f"Image analysis error: {e}")
            return {'brightness': 128, 'contrast': 50, 'sharpness': 0.1, 
                   'noise_level': 0.1, 'text_size': 'medium', 'is_dark_background': False}
    
    def calculate_sharpness(self, gray_array):
        """Calculate image sharpness using Laplacian variance"""
        try:
            # Convert to OpenCV format
            cv_image = gray_array.astype(np.uint8)
            # Calculate Laplacian variance
            laplacian = cv2.Laplacian(cv_image, cv2.CV_64F)
            return laplacian.var()
        except:
            return 0.1
    
    def calculate_noise_level(self, gray_array):
        """Estimate noise level in image"""
        try:
            # Simple noise estimation using standard deviation
            return np.std(gray_array) / 255.0
        except:
            return 0.1
    
    def estimate_text_size(self, gray_array):
        """Estimate typical text size in image"""
        try:
            # Simple estimation based on image dimensions
            height, width = gray_array.shape
            if height < 50 or width < 200:
                return 'small'
            elif height > 200 and width > 800:
                return 'large'
            else:
                return 'medium'
        except:
            return 'medium'
    
    def adaptive_preprocess_for_keras(self, image):
        """Adaptive preprocessing based on image characteristics"""
        try:
            stats = self.analyze_image_quality(image)
            
            # Convert to RGB for keras-OCR
            if image.mode == 'RGBA':
                background = Image.new('RGB', image.size, (255, 255, 255))
                background.paste(image, mask=image.split()[-1])
                image = background
            elif image.mode == 'L':
                image = Image.merge('RGB', (image, image, image))
            elif image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Adaptive scaling based on text size and image quality
            width, height = image.size
            
            if stats['text_size'] == 'small' or min(width, height) < 100:
                # Aggressive upscaling for small text
                scale_factor = max(4, 400/min(width, height))
                new_width = int(width * scale_factor)
                new_height = int(height * scale_factor)
                image = image.resize((new_width, new_height), Image.LANCZOS)
                print(f"🔍 Small text detected: scaled by {scale_factor:.1f}x")
                
            elif stats['text_size'] == 'large' and max(width, height) > 2000:
                # Slight downscaling for very large images
                scale_factor = min(1.0, 1800/max(width, height))
                new_width = int(width * scale_factor)
                new_height = int(height * scale_factor)
                image = image.resize((new_width, new_height), Image.LANCZOS)
                print(f"📏 Large image: scaled by {scale_factor:.1f}x")
            
            # Adaptive enhancement based on image quality
            if stats['contrast'] < 30:  # Low contrast
                enhancer = ImageEnhance.Contrast(image)
                image = enhancer.enhance(1.8)
                print("🔆 Applied contrast enhancement")
            
            if stats['sharpness'] < 50:  # Blurry image
                image = image.filter(ImageFilter.SHARPEN)
                print("🔧 Applied sharpening filter")
            
            # Save debug image
            if self.config.get('save_debug_images', True):
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                debug_path = f"/tmp/keras_adaptive_{timestamp}.png"
                image.save(debug_path)
                print(f"🐛 Debug: Saved adaptive keras input to {debug_path}")
            
            return image
            
        except Exception as e:
            print(f"Adaptive preprocessing error: {e}")
            # Fallback to minimal processing
            return self.minimal_preprocess_for_keras(image)
    
    def minimal_preprocess_for_keras(self, image):
        """Minimal preprocessing as fallback"""
        try:
            if image.mode == 'RGBA':
                background = Image.new('RGB', image.size, (255, 255, 255))
                background.paste(image, mask=image.split()[-1])
                image = background
            elif image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Only basic upscaling if very small
            width, height = image.size
            if width < 200 or height < 50:
                scale_factor = max(200/width, 50/height) * 2
                new_width = int(width * scale_factor)
                new_height = int(height * scale_factor)
                image = image.resize((new_width, new_height), Image.LANCZOS)
            
            return image
        except Exception as e:
            print(f"Minimal preprocessing error: {e}")
            return image
    
    def multi_strategy_preprocess_for_tesseract(self, image):
        """Multiple preprocessing strategies for tesseract"""
        strategies = []
        
        try:
            stats = self.analyze_image_quality(image)
            
            # Strategy 1: Conservative preprocessing
            strategy1 = self.conservative_tesseract_preprocess(image, stats)
            strategies.append(("Conservative", strategy1))
            
            # Strategy 2: Aggressive preprocessing
            strategy2 = self.aggressive_tesseract_preprocess(image, stats)
            strategies.append(("Aggressive", strategy2))
            
            # Strategy 3: Adaptive preprocessing
            strategy3 = self.adaptive_tesseract_preprocess(image, stats)
            strategies.append(("Adaptive", strategy3))
            
            # Save debug images
            if self.config.get('save_debug_images', True):
                timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                for i, (name, processed_img) in enumerate(strategies):
                    debug_path = f"/tmp/tesseract_{name.lower()}_{timestamp}.png"
                    processed_img.save(debug_path)
                
            return strategies
            
        except Exception as e:
            print(f"Multi-strategy preprocessing error: {e}")
            # Return basic preprocessing as fallback
            basic = ImageOps.grayscale(image)
            return [("Basic", basic)]
    
    def conservative_tesseract_preprocess(self, image, stats):
        """Conservative preprocessing - minimal changes"""
        try:
            if image.mode != 'L':
                image = ImageOps.grayscale(image)
            
            # Moderate scaling
            width, height = image.size
            image = image.resize((width * 2, height * 2), Image.LANCZOS)
            
            # Light contrast enhancement
            if stats['contrast'] < 40:
                enhancer = ImageEnhance.Contrast(image)
                image = enhancer.enhance(1.5)
            
            return image
        except Exception as e:
            print(f"Conservative preprocessing error: {e}")
            return ImageOps.grayscale(image)
    
    def aggressive_tesseract_preprocess(self, image, stats):
        """Aggressive preprocessing - strong enhancements"""
        try:
            if image.mode != 'L':
                image = ImageOps.grayscale(image)
            
            # Strong scaling
            width, height = image.size
            image = image.resize((width * 4, height * 4), Image.LANCZOS)
            
            # Strong contrast enhancement
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(3.0)
            
            # Sharpening
            image = image.filter(ImageFilter.SHARPEN)
            
            # Adaptive thresholding
            img_array = np.array(image)
            
            if stats['is_dark_background']:
                img_array = 255 - img_array
            
            # Aggressive binary threshold
            threshold = np.percentile(img_array, 60)
            img_array = np.where(img_array > threshold, 255, 0).astype(np.uint8)
            
            image = Image.fromarray(img_array, 'L')
            
            # Noise reduction
            image = image.filter(ImageFilter.MedianFilter(size=3))
            
            return image
        except Exception as e:
            print(f"Aggressive preprocessing error: {e}")
            return ImageOps.grayscale(image)
    
    def adaptive_tesseract_preprocess(self, image, stats):
        """Adaptive preprocessing based on image characteristics"""
        try:
            if image.mode != 'L':
                image = ImageOps.grayscale(image)
            
            # Adaptive scaling based on text size
            width, height = image.size
            if stats['text_size'] == 'small':
                scale_factor = 5
            elif stats['text_size'] == 'large':
                scale_factor = 2
            else:
                scale_factor = 3
            
            image = image.resize((width * scale_factor, height * scale_factor), Image.LANCZOS)
            
            # Adaptive contrast enhancement
            if stats['contrast'] < 20:
                enhancement_factor = 3.5
            elif stats['contrast'] < 50:
                enhancement_factor = 2.0
            else:
                enhancement_factor = 1.2
            
            enhancer = ImageEnhance.Contrast(image)
            image = enhancer.enhance(enhancement_factor)
            
            # Conditional sharpening
            if stats['sharpness'] < 30:
                image = image.filter(ImageFilter.SHARPEN)
                image = image.filter(ImageFilter.SHARPEN)  # Double sharpening for very blurry images
            
            # Adaptive noise reduction
            if stats['noise_level'] > 0.1:
                image = image.filter(ImageFilter.MedianFilter(size=5))
            elif stats['noise_level'] > 0.05:
                image = image.filter(ImageFilter.MedianFilter(size=3))
            
            # Smart thresholding
            img_array = np.array(image)
            
            if stats['is_dark_background']:
                img_array = 255 - img_array
            
            # Use percentile-based thresholding for better adaptation
            if stats['contrast'] < 30:
                threshold = np.percentile(img_array, 75)  # More aggressive for low contrast
            else:
                threshold = np.percentile(img_array, 65)  # Standard threshold
            
            img_array = np.where(img_array > threshold, 255, 0).astype(np.uint8)
            image = Image.fromarray(img_array, 'L')
            
            return image
            
        except Exception as e:
            print(f"Adaptive tesseract preprocessing error: {e}")
            return ImageOps.grayscale(image)

class AdvancedOCRTool(QtWidgets.QSystemTrayIcon):
    def __init__(self):
        app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
        icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
        super().__init__(icon)
        
        # Configuration
        self.config = self.load_config()
        self.image_processor = SmartImageProcessor(self.config)
        
        # Initialize keras_ocr with your trained weights
        self.pipeline = keras_ocr.pipeline.Pipeline()
        self.MODEL_PATH = "/home/shawn/aios-skin/keras_ocr_trained_weights.h5"
        
        try:
            self.pipeline.recognizer.training_model.load_weights(self.MODEL_PATH)
            print(f"✅ Loaded trained keras-OCR weights from {self.MODEL_PATH}")
            self.weights_loaded = True
        except Exception as e:
            print(f"⚠️ Could not load trained weights: {e}")
            print("Continuing with pre-trained keras-OCR model")
            self.weights_loaded = False
        
        self.last_recognized_text = ""
        self.ocr_history = []  # Track OCR results for consistency analysis
        
        self.create_menu()
        self.setContextMenu(self.menu)
        self.setToolTip("🤖 Advanced AI-Enhanced OCR Tool\nRight-click for options")

    def load_config(self):
        """Load configuration from YAML file"""
        config_path = os.path.expanduser("~/.config/advanced-ocr/config.yaml")
        default_config = {
            "ai_endpoint": "http://127.0.0.1:8755/ask",
            "openai_api_key": "",
            "openai_endpoint": "https://api.openai.com/v1/chat/completions",
            "debug_mode": True,
            "save_debug_images": True,
            "consistency_threshold": 0.7,  # Minimum confidence for accepting results
            "multi_attempt_ocr": True,     # Try multiple approaches
            "adaptive_preprocessing": True  # Use adaptive preprocessing
        }
        
        try:
            os.makedirs(os.path.dirname(config_path), exist_ok=True)
            if os.path.exists(config_path):
                with open(config_path, 'r') as f:
                    return {**default_config, **yaml.safe_load(f)}
            else:
                with open(config_path, 'w') as f:
                    yaml.dump(default_config, f)
                return default_config
        except:
            return default_config

    def create_menu(self):
        """Create system tray menu"""
        self.menu = QtWidgets.QMenu()
        
        # Main OCR features
        self.ocr_action = QtWidgets.QAction("🎯 Smart OCR Selection", self)
        self.quick_ocr_action = QtWidgets.QAction("⚡ Quick OCR", self)
        self.document_ocr_action = QtWidgets.QAction("📄 Document OCR", self)
        self.multi_ocr_action = QtWidgets.QAction("🔄 Multi-Attempt OCR", self)
        
        # Text processing
        self.view_last_action = QtWidgets.QAction("👁️ View Last Result", self)
        self.edit_text_action = QtWidgets.QAction("✏️ Edit Last Text", self)
        self.beautify_action = QtWidgets.QAction("✨ Beautify Text", self)
        self.summarize_action = QtWidgets.QAction("📝 AI Summarize", self)
        self.save_to_doc_action = QtWidgets.QAction("💾 Save to Document", self)
        
        # Utilities
        self.debug_action = QtWidgets.QAction("🔧 Debug Test", self)
        self.history_action = QtWidgets.QAction("📜 OCR History", self)
        self.settings_action = QtWidgets.QAction("⚙️ Settings", self)
        self.quit_action = QtWidgets.QAction("❌ Quit", self)
        
        # Add actions to menu
        self.menu.addAction(self.ocr_action)
        self.menu.addAction(self.quick_ocr_action)
        self.menu.addAction(self.document_ocr_action)
        self.menu.addAction(self.multi_ocr_action)
        self.menu.addSeparator()
        self.menu.addAction(self.view_last_action)
        self.menu.addAction(self.edit_text_action)
        self.menu.addAction(self.beautify_action)
        self.menu.addAction(self.summarize_action)
        self.menu.addAction(self.save_to_doc_action)
        self.menu.addSeparator()
        self.menu.addAction(self.debug_action)
        self.menu.addAction(self.history_action)
        self.menu.addAction(self.settings_action)
        self.menu.addAction(self.quit_action)
        
        # Connect actions
        self.ocr_action.triggered.connect(self.start_smart_ocr)
        self.quick_ocr_action.triggered.connect(self.start_quick_ocr)
        self.document_ocr_action.triggered.connect(self.start_document_ocr)
        self.multi_ocr_action.triggered.connect(self.start_multi_attempt_ocr)
        self.view_last_action.triggered.connect(self.view_last_result)
        self.edit_text_action.triggered.connect(self.edit_last_text)
        self.beautify_action.triggered.connect(self.beautify_text)
        self.summarize_action.triggered.connect(self.summarize_text)
        self.save_to_doc_action.triggered.connect(self.save_to_document)
        self.debug_action.triggered.connect(self.debug_test)
        self.history_action.triggered.connect(self.show_ocr_history)
        self.settings_action.triggered.connect(self.show_settings)
        self.quit_action.triggered.connect(self.quit_app)

    def get_active_window(self):
        """Get active window as parent for dialogs"""
        return QtWidgets.QApplication.activeWindow()

    def extract_text_with_keras_enhanced(self, image):
        """Enhanced keras extraction with multiple attempts"""
        results = []
        
        try:
            # Attempt 1: Adaptive preprocessing
            if self.config.get('adaptive_preprocessing', True):
                processed_image = self.image_processor.adaptive_preprocess_for_keras(image)
            else:
                processed_image = self.image_processor.minimal_preprocess_for_keras(image)
            
            img_array = np.array(processed_image)
            predictions = self.pipeline.recognize([img_array])
            
            if predictions and predictions[0]:
                text_boxes = [(text, box) for text, box in predictions[0]]
                if text_boxes:
                    text_boxes.sort(key=lambda item: (item[1][0][1], item[1][0][0]))
                    text = ' '.join([text for text, box in text_boxes])
                    results.append(("Adaptive Keras", text.strip(), len(text)))
            
            # Attempt 2: Minimal preprocessing (if adaptive failed or gave short result)
            if not results or len(results[0][1]) < 10:
                processed_image2 = self.image_processor.minimal_preprocess_for_keras(image)
                img_array2 = np.array(processed_image2)
                predictions2 = self.pipeline.recognize([img_array2])
                
                if predictions2 and predictions2[0]:
                    text_boxes2 = [(text, box) for text, box in predictions2[0]]
                    if text_boxes2:
                        text_boxes2.sort(key=lambda item: (item[1][0][1], item[1][0][0]))
                        text2 = ' '.join([text for text, box in text_boxes2])
                        results.append(("Minimal Keras", text2.strip(), len(text2)))
            
            # Choose best result
            if results:
                best_result = max(results, key=lambda x: x[2])  # Choose longest result
                print(f"🤖 Keras-OCR best result: {best_result[0]} ({best_result[2]} chars)")
                return best_result[1]
            
            return ""
            
        except Exception as e:
            print(f"Enhanced keras extraction error: {e}")
            traceback.print_exc()
            return ""

    def extract_text_with_tesseract_enhanced(self, image):
        """Enhanced tesseract extraction with multiple strategies"""
        try:
            strategies = self.image_processor.multi_strategy_preprocess_for_tesseract(image)
            results = []
            
            configs = [
                r'--oem 3 --psm 6',   # Block of text
                r'--oem 3 --psm 4',   # Single column of text
                r'--oem 3 --psm 3',   # Fully automatic page segmentation
                r'--oem 3 --psm 7',   # Single text line
                r'--oem 3 --psm 8',   # Single word
            ]
            
            for strategy_name, processed_image in strategies:
                for config in configs:
                    try:
                        # Get text with confidence
                        data = pytesseract.image_to_data(
                            processed_image, config=config, 
                            output_type=pytesseract.Output.DICT
                        )
                        
                        # Calculate average confidence
                        confidences = [int(conf) for conf in data['conf'] if int(conf) > 0]
                        if confidences:
                            avg_confidence = sum(confidences) / len(confidences)
                            text = ' '.join([
                                data['text'][i] for i in range(len(data['text'])) 
                                if int(data['conf'][i]) > 25  # Lower threshold for more text
                            ])
                            
                            if text.strip() and len(text) > 2:
                                results.append((
                                    f"{strategy_name} + {config}", 
                                    text.strip(), 
                                    avg_confidence, 
                                    len(text)
                                ))
                    except Exception as e:
                        continue
            
            if results:
                # Sort by confidence * length score
                results.sort(key=lambda x: x[2] * np.log(x[3] + 1), reverse=True)
                best_result = results[0]
                print(f"🔤 Tesseract best result: {best_result[0]} "
                      f"(confidence: {best_result[2]:.1f}, {best_result[3]} chars)")
                return best_result[1]
            
            return ""
            
        except Exception as e:
            print(f"Enhanced tesseract extraction error: {e}")
            return ""

    def extract_text_with_consistency_check(self, image):
        """Extract text with consistency checking across multiple methods"""
        try:
            results = []
            
            # Method 1: Enhanced Keras
            keras_text = self.extract_text_with_keras_enhanced(image)
            if keras_text and len(keras_text) > 5:
                results.append(("🤖 Enhanced Keras-OCR", keras_text, len(keras_text)))
            
            # Method 2: Enhanced Tesseract
            tesseract_text = self.extract_text_with_tesseract_enhanced(image)
            if tesseract_text and len(tesseract_text) > 5:
                results.append(("🔤 Enhanced Tesseract", tesseract_text, len(tesseract_text)))
            
            # Consistency analysis
            if len(results) >= 2:
                keras_result = next((r for r in results if "Keras" in r[0]), None)
                tesseract_result = next((r for r in results if "Tesseract" in r[0]), None)
                
                if keras_result and tesseract_result:
                    similarity = self.calculate_text_similarity(keras_result[1], tesseract_result[1])
                    print(f"🔄 OCR Consistency: {similarity:.2f} similarity between methods")
                    
                    if similarity > 0.7:  # High consistency
                        # Choose longer result if similar
                        best_result = max(results, key=lambda x: x[2])
                        return best_result[1], f"{best_result[0]} (High Consistency)"
                    elif similarity > 0.3:  # Medium consistency
                        # Choose result with better characteristics
                        best_result = self.choose_better_result(keras_result, tesseract_result)
                        return best_result[1], f"{best_result[0]} (Medium Consistency)"
            
            # Choose best single result
            if results:
                best_result = max(results, key=lambda x: x[2])  # Longest result
                consistency_note = "Single Method" if len(results) == 1 else "Low Consistency"
                return best_result[1], f"{best_result[0]} ({consistency_note})"
            
            return "", "❌ No OCR Results"
            
        except Exception as e:
            print(f"Consistency check error: {e}")
            traceback.print_exc()
            return "", "❌ Error in OCR"

    def calculate_text_similarity(self, text1, text2):
        """Calculate similarity between two text strings"""
        try:
            from difflib import SequenceMatcher
            # Normalize texts for comparison
            norm_text1 = ''.join(text1.lower().split())
            norm_text2 = ''.join(text2.lower().split())
            
            if not norm_text1 or not norm_text2:
                return 0.0
            
            similarity = SequenceMatcher(None, norm_text1, norm_text2).ratio()
            return similarity
        except:
            return 0.0

    def choose_better_result(self, result1, result2):
        """Choose better result based on multiple criteria"""
        try:
            text1, text2 = result1[1], result2[1]
            
            # Scoring criteria
            score1 = 0
            score2 = 0
            
            # Length score (longer is generally better for OCR)
            if len(text1) > len(text2):
                score1 += 2
            elif len(text2) > len(text1):
                score2 += 2
            
            # Character variety score (more varied characters usually better)
            unique_chars1 = len(set(text1.lower()))
            unique_chars2 = len(set(text2.lower()))
            if unique_chars1 > unique_chars2:
                score1 += 1
            elif unique_chars2 > unique_chars1:
                score2 += 1
            
            # Word count score
            words1 = len(text1.split())
            words2 = len(text2.split())
            if words1 > words2:
                score1 += 1
            elif words2 > words1:
                score2 += 1
            
            # Prefer Keras if scores are equal (trained model)
            if score1 == score2 and "Keras" in result1[0]:
                score1 += 1
            
            return result1 if score1 >= score2 else result2
            
        except:
            return result1  # Default to first result

    def start_smart_ocr(self):
        """Start smart OCR with area selection"""
        print("Starting Smart OCR selection...")
        self.selector = AdvancedScreenSelector(self.process_smart_ocr)
        self.selector.show()

    def start_quick_ocr(self):
        """Quick OCR without preview"""
        print("Starting Quick OCR...")
        self.selector = AdvancedScreenSelector(self.process_quick_ocr)
        self.selector.show()

    def start_document_ocr(self):
        """Document-optimized OCR"""
        print("Starting Document OCR...")
        self.selector = AdvancedScreenSelector(self.process_document_ocr)
        self.selector.show()

    def start_multi_attempt_ocr(self):
        """Start multi-attempt OCR with maximum consistency"""
        print("Starting Multi-Attempt OCR selection...")
        self.selector = AdvancedScreenSelector(self.process_multi_attempt_ocr)
        self.selector.show()

    def process_smart_ocr(self, image):
        """Process smart OCR with enhanced consistency"""
        try:
            parent_window = self.get_active_window()
            
            progress = QtWidgets.QProgressDialog("🤖 Processing with consistency checks...", "Cancel", 0, 100, parent_window)
            progress.setWindowTitle("Smart OCR Processing")
            progress.setWindowModality(QtCore.Qt.WindowModal)
            progress.show()
            progress.setValue(20)
            QtWidgets.QApplication.processEvents()
            
            # Extract text with consistency checking
            extracted_text, source = self.extract_text_with_consistency_check(image)
            self.last_recognized_text = extracted_text
            
            progress.setValue(100)
            progress.close()
            
            if extracted_text:
                pyperclip.copy(extracted_text)
                dialog = AdvancedResultDialog(extracted_text, source, parent=parent_window)
                dialog.exec_()
            else:
                QtWidgets.QMessageBox.warning(parent_window, "No Text Found", 
                    "No text could be extracted from the selected area.\n\n"
                    "Tips:\n"
                    "• Select text with good contrast\n"
                    "• Ensure text is large enough\n"
                    "• Try Multi-Attempt OCR for better results")
                    
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            QtWidgets.QMessageBox.critical(self.get_active_window(), "OCR Error", 
                f"Smart OCR failed: {str(e)}\n\n{traceback.format_exc()}")

    def process_quick_ocr(self, image):
        """Process quick OCR with minimal UI"""
        try:
            extracted_text, source = self.extract_text_with_consistency_check(image)
            self.last_recognized_text = extracted_text
            
            if extracted_text:
                pyperclip.copy(extracted_text)
                self.show_notification("Quick OCR Complete", 
                    f"Extracted {len(extracted_text)} characters\n"
                    f"Source: {source}\n"
                    f"✓ Copied to clipboard!")
            else:
                self.show_notification("Quick OCR Failed", "No text found in selection")
                
        except Exception as e:
            self.show_notification("Quick OCR Error", f"Failed: {str(e)}")

    def process_document_ocr(self, image):
        """Process document OCR with table/column awareness"""
        try:
            parent_window = self.get_active_window()
            
            # Enhanced preprocessing for documents
            if image.mode != 'RGB':
                image = image.convert('RGB')
            
            # Document-specific processing
            extracted_text, source = self.extract_text_with_consistency_check(image)
            self.last_recognized_text = extracted_text
            
            if extracted_text:
                # Post-process for better document structure
                lines = extracted_text.split('\n')
                processed_lines = []
                
                for line in lines:
                    line = line.strip()
                    if line:
                        processed_lines.append(line)
                
                final_text = '\n'.join(processed_lines)
                pyperclip.copy(final_text)
                
                dialog = AdvancedResultDialog(final_text, f"{source} + Document Processing", parent=parent_window)
                dialog.exec_()
            else:
                QtWidgets.QMessageBox.warning(parent_window, "Document OCR Failed", "No text found")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(self.get_active_window(), "Document OCR Error", f"Failed: {str(e)}")

    def process_multi_attempt_ocr(self, image):
        """Process with multiple OCR attempts for maximum consistency"""
        try:
            parent_window = self.get_active_window()
            
            progress = QtWidgets.QProgressDialog(
                "🔄 Multi-Attempt OCR Processing...", "Cancel", 0, 100, parent_window
            )
            progress.setWindowTitle("Multi-Attempt OCR")
            progress.setWindowModality(QtCore.Qt.WindowModal)
            progress.show()
            progress.setValue(20)
            QtWidgets.QApplication.processEvents()
            
            # Multiple attempts with consistency checking
            extracted_text, source = self.extract_text_with_consistency_check(image)
            self.last_recognized_text = extracted_text
            
            # Add to history
            self.ocr_history.append({
                'timestamp': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
                'text': extracted_text,
                'source': source,
                'length': len(extracted_text)
            })
            
            progress.setValue(100)
            progress.close()
            
            if extracted_text:
                pyperclip.copy(extracted_text)
                dialog = AdvancedResultDialog(extracted_text, source, parent=parent_window)
                dialog.exec_()
            else:
                QtWidgets.QMessageBox.warning(parent_window, "Multi-Attempt OCR Failed", 
                    "No text could be extracted despite multiple attempts.\n\n"
                    "Tips:\n"
                    "• Ensure high contrast between text and background\n"
                    "• Select text that is clearly visible\n"
                    "• Try different selection areas\n"
                    "• Check debug images in /tmp for preprocessing results")
                    
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            QtWidgets.QMessageBox.critical(self.get_active_window(), "Multi-Attempt OCR Error", 
                f"Multi-attempt OCR failed: {str(e)}\n\n{traceback.format_exc()}")

    def view_last_result(self):
        """View last OCR result"""
        if self.last_recognized_text:
            dialog = AdvancedResultDialog(self.last_recognized_text, "Last Result", parent=self.get_active_window())
            dialog.exec_()
        else:
            QtWidgets.QMessageBox.information(self.get_active_window(), "No Results", "No previous OCR results to display")

    def edit_last_text(self):
        """Edit last recognized text"""
        if self.last_recognized_text:
            dialog = TextEditDialog(self.last_recognized_text, parent=self.get_active_window())
            if dialog.exec_() == QtWidgets.QDialog.Accepted:
                self.last_recognized_text = dialog.get_text()
                pyperclip.copy(self.last_recognized_text)
                self.show_notification("Text Updated", "Edited text copied to clipboard!")
        else:
            QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No previous text to edit")

    def beautify_text(self):
        """Beautify last recognized text"""
        if not self.last_recognized_text:
            QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No text to beautify")
            return
        
        try:
            # Simple beautification
            lines = self.last_recognized_text.split('\n')
            beautified_lines = []
            
            for line in lines:
                line = line.strip()
                if line:
                    # Fix common OCR issues
                    line = line.replace('  ', ' ')  # Double spaces
                    line = line.replace(' .', '.')  # Space before period
                    line = line.replace(' ,', ',')  # Space before comma
                    line = line.replace(' ;', ';')  # Space before semicolon
                    line = line.replace(' :', ':')  # Space before colon
                    line = line.replace('( ', '(')   # Space after opening parenthesis
                    line = line.replace(' )', ')')   # Space before closing parenthesis
                    beautified_lines.append(line)
            
            beautified_text = '\n'.join(beautified_lines)
            self.last_recognized_text = beautified_text
            pyperclip.copy(beautified_text)
            
            dialog = AdvancedResultDialog(beautified_text, "✨ Beautified Text", parent=self.get_active_window())
            dialog.exec_()
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self.get_active_window(), "Beautify Error", f"Failed: {str(e)}")

    def summarize_text(self):
        """Summarize text using AI"""
        if not self.last_recognized_text:
            QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No text to summarize")
            return
        
        try:
            parent_window = self.get_active_window()
            
            progress = QtWidgets.QProgressDialog("🤖 AI Summarizing...", "Cancel", 0, 100, parent_window)
            progress.setWindowTitle("AI Processing")
            progress.show()
            progress.setValue(50)
            QtWidgets.QApplication.processEvents()
            
            # Call AI service
            response = requests.post(
                self.config.get("ai_endpoint", "http://127.0.0.1:8755/ask"),
                json={
                    "question": "Please summarize this text concisely, keeping key information:",
                    "context": self.last_recognized_text
                },
                timeout=30
            )
            
            progress.setValue(100)
            progress.close()
            
            if response.status_code == 200:
                summary = response.json().get("answer", "No summary generated")
                dialog = AdvancedResultDialog(summary, "🤖 AI Summary", parent=parent_window)
                dialog.exec_()
            else:
                QtWidgets.QMessageBox.critical(parent_window, "AI Error", "AI service unavailable")
                
        except Exception as e:
            if 'progress' in locals():
                progress.close()
            QtWidgets.QMessageBox.critical(self.get_active_window(), "AI Error", f"Summarization failed: {str(e)}")

    def save_to_document(self):
        """Save text to document"""
        if not self.last_recognized_text:
            QtWidgets.QMessageBox.information(self.get_active_window(), "No Text", "No text to save")
            return
        
        try:
            parent_window = self.get_active_window()
            
            filename, _ = QtWidgets.QFileDialog.getSaveFileName(
                parent_window, "Save OCR Text", f"ocr_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
                "Text Files (*.txt);;All Files (*)"
            )
            
            if filename:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"# OCR Result - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"# Source: Advanced OCR Tool\n")
                    f.write(f"# Length: {len(self.last_recognized_text)} characters\n\n")
                    f.write(self.last_recognized_text)
                
                self.show_notification("Document Saved", f"Text saved to {filename}")
                
        except Exception as e:
            QtWidgets.QMessageBox.critical(self.get_active_window(), "Save Error", f"Failed to save: {str(e)}")

    def debug_test(self):
        """Debug test OCR functionality"""
        try:
            # Create test image area
            screen = QtWidgets.QApplication.primaryScreen()
            screenshot = screen.grabWindow(0)
            
            qimg = screenshot.toImage()
            w, h = qimg.width(), qimg.height()
            
            # Take center area for testing
            center_x, center_y = w // 2, h // 2
            test_area = qimg.copy(center_x - 200, center_y - 100, 400, 200)
            
            buffer = test_area.bits().asstring(test_area.byteCount())
            pil_image = Image.frombuffer("RGB", (400, 200), buffer, "raw", "RGB", 0, 1)
            
            # Test OCR
            keras_text = self.extract_text_with_keras_enhanced(pil_image)
            tesseract_text = self.extract_text_with_tesseract_enhanced(pil_image)
            
            debug_info = f"""🔧 Debug Test Results

🤖 Keras-OCR Result ({len(keras_text)} chars):
{keras_text[:200]}{'...' if len(keras_text) > 200 else ''}

🔤 Tesseract Result ({len(tesseract_text)} chars):
{tesseract_text[:200]}{'...' if len(tesseract_text) > 200 else ''}

⚙️ System Info:
- Weights loaded: {'✅ Yes' if self.weights_loaded else '❌ No'}
- Model path: {self.MODEL_PATH}
- Debug images: {'✅ Enabled' if self.config.get('save_debug_images') else '❌ Disabled'}
- Test area: {test_area.width()}x{test_area.height()} pixels"""
            
            QtWidgets.QMessageBox.information(self.get_active_window(), "Debug Test Results", debug_info)
            
        except Exception as e:
            QtWidgets.QMessageBox.critical(self.get_active_window(), "Debug Error", f"Debug test failed: {str(e)}")

    def show_ocr_history(self):
        """Show OCR history dialog"""
        if not self.ocr_history:
            QtWidgets.QMessageBox.information(
                self.get_active_window(), "No History", 
                "No OCR history available. Perform some OCR operations first."
            )
            return
        
        dialog = OCRHistoryDialog(self.ocr_history, parent=self.get_active_window())
        dialog.exec_()

    def show_settings(self):
        """Show settings dialog"""
        dialog = SettingsDialog(self.config, parent=self.get_active_window())
        if dialog.exec_() == QtWidgets.QDialog.Accepted:
            self.config = dialog.get_config()
            # Save config
            try:
                config_path = os.path.expanduser("~/.config/advanced-ocr/config.yaml")
                with open(config_path, 'w') as f:
                    yaml.dump(self.config, f)
                self.show_notification("Settings Saved", "Configuration updated successfully!")
            except Exception as e:
                QtWidgets.QMessageBox.warning(self.get_active_window(), "Save Error", f"Could not save settings: {e}")

    def show_notification(self, title, message):
        """Show system tray notification"""
        self.showMessage(title, message, QtWidgets.QSystemTrayIcon.Information, 3000)

    def quit_app(self):
        """Quit application"""
        self.hide()
        QtWidgets.QApplication.quit()

class AdvancedScreenSelector(QtWidgets.QWidget):
    """Advanced screen selector with enhanced visual feedback"""
    
    def __init__(self, callback):
        super().__init__()
        self.callback = callback
        self.begin = QtCore.QPoint()
        self.end = QtCore.QPoint()
        self.selecting = False
        
        # Full screen overlay
        self.setWindowFlags(QtCore.Qt.FramelessWindowHint | QtCore.Qt.WindowStaysOnTopHint | QtCore.Qt.Tool)
        self.setAttribute(QtCore.Qt.WA_TranslucentBackground)
        self.setWindowState(QtCore.Qt.WindowFullScreen)
        self.setCursor(QtCore.Qt.CrossCursor)

    def paintEvent(self, event):
        """Enhanced paint event with better selection rectangle"""
        painter = QtGui.QPainter(self)
        
        # Semi-transparent overlay
        painter.fillRect(self.rect(), QtGui.QColor(0, 0, 0, 120))
        
        if not self.begin.isNull() and not self.end.isNull():
            rect = QtCore.QRect(self.begin, self.end).normalized()
            
            # Clear selection area
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_Clear)
            painter.fillRect(rect, QtCore.Qt.transparent)
            
            # Draw selection border
            painter.setCompositionMode(QtGui.QPainter.CompositionMode_SourceOver)
            
            # Animated border effect
            pen = QtGui.QPen(QtGui.QColor(0, 255, 0), 3)
            pen.setStyle(QtCore.Qt.SolidLine)
            painter.setPen(pen)
            painter.drawRect(rect)
            
            # Corner indicators
            corner_size = 20
            corner_pen = QtGui.QPen(QtGui.QColor(255, 255, 0), 2)
            painter.setPen(corner_pen)
            
            # Top-left corner
            painter.drawLine(rect.x(), rect.y(), rect.x() + corner_size, rect.y())
            painter.drawLine(rect.x(), rect.y(), rect.x(), rect.y() + corner_size)
            
            # Top-right corner  
            painter.drawLine(rect.x() + rect.width() - corner_size, rect.y(), rect.x() + rect.width(), rect.y())
            painter.drawLine(rect.x() + rect.width(), rect.y(), rect.x() + rect.width(), rect.y() + corner_size)
            
            # Bottom-left corner
            painter.drawLine(rect.x(), rect.y() + rect.height() - corner_size, rect.x(), rect.y() + rect.height())
            painter.drawLine(rect.x(), rect.y() + rect.height(), rect.x() + corner_size, rect.y() + rect.height())
            
            # Bottom-right corner
            painter.drawLine(rect.x() + rect.width() - corner_size, rect.y() + rect.height(), rect.x() + rect.width(), rect.y() + rect.height())
            painter.drawLine(rect.x() + rect.width(), rect.y() + rect.height() - corner_size, rect.x() + rect.width(), rect.y() + rect.height())
            
            # Size indicator
            size_text = f"{rect.width()} × {rect.height()}"
            painter.setPen(QtGui.QPen(QtGui.QColor(255, 255, 255), 1))
            painter.drawText(rect.x() + 5, rect.y() - 5, size_text)

    def mousePressEvent(self, event):
        """Start selection"""
        if event.button() == QtCore.Qt.LeftButton:
            self.begin = event.pos()
            self.end = event.pos()
            self.selecting = True
            self.update()

    def mouseMoveEvent(self, event):
        """Update selection"""
        if self.selecting:
            self.end = event.pos()
            self.update()

    def mouseReleaseEvent(self, event):
        """Complete selection and capture"""
        if event.button() == QtCore.Qt.LeftButton and self.selecting:
            self.end = event.pos()
            rect = QtCore.QRect(self.begin, self.end).normalized()
            
            if rect.width() > 20 and rect.height() > 15:
                try:
                    # High-DPI aware screenshot capture
                    screen = QtWidgets.QApplication.primaryScreen()
                    pixel_ratio = screen.devicePixelRatio()
                    
                    screenshot = screen.grabWindow(
                        0,
                        int(rect.x() * pixel_ratio),
                        int(rect.y() * pixel_ratio), 
                        int(rect.width() * pixel_ratio),
                        int(rect.height() * pixel_ratio)
                    )
                    
                    # Convert to PIL Image
                    qimg = screenshot.toImage()
                    w, h = qimg.width(), qimg.height()
                    
                    # Ensure RGB format
                    if qimg.format() != QtGui.QImage.Format_RGB888:
                        qimg = qimg.convertToFormat(QtGui.QImage.Format_RGB888)
                    
                    buffer = qimg.bits().asstring(qimg.byteCount())
                    pil_image = Image.frombuffer("RGB", (w, h), buffer, "raw", "RGB", 0, 1)
                    
                    # Save debug image
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    debug_path = f"/tmp/captured_{timestamp}.png"
                    pil_image.save(debug_path)
                    print(f"Debug: Saved captured area to {debug_path}")
                    
                    self.close()
                    self.callback(pil_image)
                    
                except Exception as e:
                    print(f"Screenshot capture error: {e}")
                    QtWidgets.QMessageBox.critical(None, "Capture Error", f"Failed to capture screenshot: {str(e)}")
                    self.close()
            else:
                QtWidgets.QMessageBox.information(None, "Selection Too Small", 
                    "Please select a larger area (minimum 20×15 pixels)")
                self.close()

    def keyPressEvent(self, event):
        """Handle escape key"""
        if event.key() == QtCore.Qt.Key_Escape:
            self.close()

class AdvancedResultDialog(QtWidgets.QDialog):
    """Advanced result dialog with editing capabilities"""
    
    def __init__(self, text, source, parent=None):
        super().__init__(parent)
        self.text = text
        self.setWindowTitle("🤖 OCR Results")
        self.setModal(True)
        self.resize(800, 600)
        
        # Set window icon
        self.setWindowIcon(QtWidgets.QApplication.instance().style().standardIcon(QtWidgets.QStyle.SP_FileDialogDetailedView))
        
        layout = QtWidgets.QVBoxLayout(self)
        
        # Header
        header_label = QtWidgets.QLabel(f"📊 Extraction Results - {source}")
        header_label.setStyleSheet("font-size: 14px; font-weight: bold; padding: 10px; background-color: #f0f0f0; border-radius: 5px;")
        layout.addWidget(header_label)
        
        # Stats
        word_count = len(text.split())
        line_count = len(text.splitlines())
        char_count = len(text)
        stats_text = f"📏 Length: {char_count} characters | 📄 Lines: {line_count} | 📝 Words: {word_count}"
        stats_label = QtWidgets.QLabel(stats_text)
        stats_label.setStyleSheet("color: gray; padding: 5px; font-style: italic;")
        layout.addWidget(stats_label)
        
        # Text display/editor
        self.text_edit = QtWidgets.QTextEdit()
        self.text_edit.setPlainText(text)
        self.text_edit.setFont(QtGui.QFont("Consolas", 11))
        self.text_edit.setLineWrapMode(QtWidgets.QTextEdit.WidgetWidth)
        layout.addWidget(self.text_edit)
        
        # Buttons
        button_layout = QtWidgets.QHBoxLayout()
        
        copy_btn = QtWidgets.QPushButton("📋 Copy to Clipboard")
        copy_btn.setToolTip("Copy text to clipboard")
        copy_btn.clicked.connect(self.copy_text)
        button_layout.addWidget(copy_btn)
        
        save_btn = QtWidgets.QPushButton("💾 Save to File")
        save_btn.setToolTip("Save text to a file")
        save_btn.clicked.connect(self.save_text)
        button_layout.addWidget(save_btn)
        
        self.edit_btn = QtWidgets.QPushButton("✏️ Edit Text")
        self.edit_btn.setToolTip("Toggle edit mode")
        self.edit_btn.clicked.connect(self.toggle_edit_mode)
        button_layout.addWidget(self.edit_btn)
        
        close_btn = QtWidgets.QPushButton("❌ Close")
        close_btn.setToolTip("Close dialog")
        close_btn.clicked.connect(self.accept)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)
        
        # Initially read-only
        self.text_edit.setReadOnly(True)
        self.edit_mode = False

    def copy_text(self):
        """Copy text to clipboard"""
        text = self.text_edit.toPlainText()
        pyperclip.copy(text)
        QtWidgets.QMessageBox.information(self, "Text Copied", f"Copied {len(text)} characters to clipboard!")

    def save_text(self):
        """Save text to file"""
        text = self.text_edit.toPlainText()
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Save OCR Text", f"ocr_result_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt",
            "Text Files (*.txt);;All Files (*)"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    f.write(f"# OCR Result - {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
                    f.write(f"# Source: Advanced OCR Tool\n")
                    f.write(f"# Length: {len(text)} characters\n\n")
                    f.write(text)
                QtWidgets.QMessageBox.information(self, "File Saved", f"Text saved to {filename}")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Save Error", f"Could not save file: {e}")

    def toggle_edit_mode(self):
        """Toggle between read-only and edit mode"""
        self.edit_mode = not self.edit_mode
        self.text_edit.setReadOnly(not self.edit_mode)
        
        if self.edit_mode:
            self.edit_btn.setText("👁️ View Mode")
            self.text_edit.setStyleSheet("background-color: #ffffcc; border: 2px solid #ffa500;")
        else:
            self.edit_btn.setText("✏️ Edit Text")
            self.text_edit.setStyleSheet("")

class TextEditDialog(QtWidgets.QDialog):
    """Simple text editing dialog"""
    
    def __init__(self, text, parent=None):
        super().__init__(parent)
        self.setWindowTitle("✏️ Edit Text")
        self.setModal(True)
        self.resize(700, 500)
        
        # Set window icon
        self.setWindowIcon(QtWidgets.QApplication.instance().style().standardIcon(QtWidgets.QStyle.SP_FileDialogDetailedView))
        
        layout = QtWidgets.QVBoxLayout(self)
        
        # Header
        header_label = QtWidgets.QLabel("✏️ Text Editor")
        header_label.setStyleSheet("font-size: 14px; font-weight: bold; padding: 10px; background-color: #e8f4fd; border-radius: 5px;")
        layout.addWidget(header_label)
        
        # Text editor
        self.text_edit = QtWidgets.QTextEdit()
        self.text_edit.setPlainText(text)
        self.text_edit.setFont(QtGui.QFont("Consolas", 11))
        self.text_edit.setLineWrapMode(QtWidgets.QTextEdit.WidgetWidth)
        layout.addWidget(self.text_edit)
        
        # Character count
        self.char_count_label = QtWidgets.QLabel(f"Characters: {len(text)}")
        self.char_count_label.setStyleSheet("color: gray; padding: 5px;")
        layout.addWidget(self.char_count_label)
        
        # Update character count on text change
        self.text_edit.textChanged.connect(self.update_char_count)
        
        # Buttons
        button_layout = QtWidgets.QHBoxLayout()
        
        ok_btn = QtWidgets.QPushButton("✅ Save Changes")
        ok_btn.setToolTip("Save changes and close")
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QtWidgets.QPushButton("❌ Cancel")
        cancel_btn.setToolTip("Cancel changes and close")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)

    def update_char_count(self):
        """Update character count label"""
        text = self.text_edit.toPlainText()
        self.char_count_label.setText(f"Characters: {len(text)} | Words: {len(text.split())}")

    def get_text(self):
        """Get edited text"""
        return self.text_edit.toPlainText()

class SettingsDialog(QtWidgets.QDialog):
    """Settings configuration dialog"""
    
    def __init__(self, config, parent=None):
        super().__init__(parent)
        self.config = config.copy()
        self.setWindowTitle("⚙️ Advanced OCR Settings")
        self.setModal(True)
        self.resize(600, 500)
        
        # Set window icon
        self.setWindowIcon(QtWidgets.QApplication.instance().style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon))
        
        layout = QtWidgets.QVBoxLayout(self)
        
        # Header
        header_label = QtWidgets.QLabel("⚙️ Configuration Settings")
        header_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 15px; background-color: #f0f8ff; border-radius: 5px;")
        layout.addWidget(header_label)
        
        # Scroll area for settings
        scroll = QtWidgets.QScrollArea()
        scroll_widget = QtWidgets.QWidget()
        scroll_layout = QtWidgets.QVBoxLayout(scroll_widget)
        
        # AI Endpoint
        ai_group = QtWidgets.QGroupBox("🤖 AI Service Configuration")
        ai_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        ai_layout = QtWidgets.QFormLayout(ai_group)
        
        self.ai_endpoint_edit = QtWidgets.QLineEdit(config.get("ai_endpoint", ""))
        self.ai_endpoint_edit.setPlaceholderText("http://127.0.0.1:8755/ask")
        ai_layout.addRow("AI Endpoint URL:", self.ai_endpoint_edit)
        
        self.openai_key_edit = QtWidgets.QLineEdit(config.get("openai_api_key", ""))
        self.openai_key_edit.setEchoMode(QtWidgets.QLineEdit.Password)
        self.openai_key_edit.setPlaceholderText("Enter your OpenAI API key (optional)")
        ai_layout.addRow("OpenAI API Key:", self.openai_key_edit)
        
        scroll_layout.addWidget(ai_group)
        
        # Debug Options
        debug_group = QtWidgets.QGroupBox("🔧 Debug Options")
        debug_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        debug_layout = QtWidgets.QVBoxLayout(debug_group)
        
        self.debug_mode_check = QtWidgets.QCheckBox("Enable debug mode (verbose logging)")
        self.debug_mode_check.setChecked(config.get("debug_mode", True))
        debug_layout.addWidget(self.debug_mode_check)
        
        self.save_debug_images_check = QtWidgets.QCheckBox("Save debug images to /tmp directory")
        self.save_debug_images_check.setChecked(config.get("save_debug_images", True))
        debug_layout.addWidget(self.save_debug_images_check)
        
        self.adaptive_preprocessing_check = QtWidgets.QCheckBox("Enable adaptive preprocessing")
        self.adaptive_preprocessing_check.setChecked(config.get("adaptive_preprocessing", True))
        debug_layout.addWidget(self.adaptive_preprocessing_check)
        
        scroll_layout.addWidget(debug_group)
        
        # OCR Options
        ocr_group = QtWidgets.QGroupBox("📝 OCR Options")
        ocr_group.setStyleSheet("QGroupBox { font-weight: bold; }")
        ocr_layout = QtWidgets.QVBoxLayout(ocr_group)
        
        info_label = QtWidgets.QLabel("• Keras-OCR uses your trained model at /home/shawn/aios-skin/keras_ocr_trained_weights.h5\n• Tesseract is used as fallback OCR engine\n• Debug images help troubleshoot OCR issues\n• Adaptive preprocessing improves consistency")
        info_label.setStyleSheet("color: gray; font-style: italic; padding: 10px; background-color: #f8f8f8; border-radius: 3px;")
        info_label.setWordWrap(True)
        ocr_layout.addWidget(info_label)
        
        scroll_layout.addWidget(ocr_group)
        
        scroll.setWidget(scroll_widget)
        layout.addWidget(scroll)
        
        # Buttons
        button_layout = QtWidgets.QHBoxLayout()
        
        reset_btn = QtWidgets.QPushButton("🔄 Reset to Defaults")
        reset_btn.setToolTip("Reset all settings to default values")
        reset_btn.clicked.connect(self.reset_to_defaults)
        button_layout.addWidget(reset_btn)
        
        button_layout.addStretch()  # Push buttons to the right
        
        ok_btn = QtWidgets.QPushButton("✅ Save Settings")
        ok_btn.setToolTip("Save settings and close")
        ok_btn.clicked.connect(self.accept)
        button_layout.addWidget(ok_btn)
        
        cancel_btn = QtWidgets.QPushButton("❌ Cancel")
        cancel_btn.setToolTip("Cancel changes and close")
        cancel_btn.clicked.connect(self.reject)
        button_layout.addWidget(cancel_btn)
        
        layout.addLayout(button_layout)

    def reset_to_defaults(self):
        """Reset settings to default values"""
        result = QtWidgets.QMessageBox.question(self, "Reset Settings", 
            "Are you sure you want to reset all settings to default values?",
            QtWidgets.QMessageBox.Yes | QtWidgets.QMessageBox.No)
        
        if result == QtWidgets.QMessageBox.Yes:
            self.ai_endpoint_edit.setText("http://127.0.0.1:8755/ask")
            self.openai_key_edit.setText("")
            self.debug_mode_check.setChecked(True)
            self.save_debug_images_check.setChecked(True)
            self.adaptive_preprocessing_check.setChecked(True)

    def get_config(self):
        """Get updated configuration"""
        self.config["ai_endpoint"] = self.ai_endpoint_edit.text().strip()
        self.config["openai_api_key"] = self.openai_key_edit.text().strip()
        self.config["debug_mode"] = self.debug_mode_check.isChecked()
        self.config["save_debug_images"] = self.save_debug_images_check.isChecked()
        self.config["adaptive_preprocessing"] = self.adaptive_preprocessing_check.isChecked()
        return self.config

class OCRHistoryDialog(QtWidgets.QDialog):
    """Dialog to show OCR history and consistency trends"""
    
    def __init__(self, history, parent=None):
        super().__init__(parent)
        self.history = history
        self.setWindowTitle("📜 OCR History & Consistency")
        self.setModal(True)
        self.resize(900, 600)
        
        layout = QtWidgets.QVBoxLayout(self)
        
        # Header
        header_label = QtWidgets.QLabel("📜 OCR History & Performance Analysis")
        header_label.setStyleSheet("font-size: 16px; font-weight: bold; padding: 15px; background-color: #f0f8ff; border-radius: 5px;")
        layout.addWidget(header_label)
        
        # History table
        self.history_table = QtWidgets.QTableWidget()
        self.history_table.setColumnCount(4)
        self.history_table.setHorizontalHeaderLabels(["Time", "Source", "Length", "Preview"])
        
        # Populate table
        self.history_table.setRowCount(len(history))
        for i, entry in enumerate(reversed(history[-50:])):  # Show last 50 entries
            self.history_table.setItem(i, 0, QtWidgets.QTableWidgetItem(entry['timestamp']))
            self.history_table.setItem(i, 1, QtWidgets.QTableWidgetItem(entry['source']))
            self.history_table.setItem(i, 2, QtWidgets.QTableWidgetItem(str(entry['length'])))
            preview = entry['text'][:100] + ('...' if len(entry['text']) > 100 else '')
            self.history_table.setItem(i, 3, QtWidgets.QTableWidgetItem(preview))
        
        self.history_table.resizeColumnsToContents()
        layout.addWidget(self.history_table)
        
        # Statistics
        stats_text = self.calculate_history_stats()
        stats_label = QtWidgets.QLabel(stats_text)
        stats_label.setStyleSheet("background-color: #f8f8f8; padding: 10px; border-radius: 3px; font-family: monospace;")
        layout.addWidget(stats_label)
        
        # Buttons
        button_layout = QtWidgets.QHBoxLayout()
        
        clear_btn = QtWidgets.QPushButton("🗑️ Clear History")
        clear_btn.clicked.connect(self.clear_history)
        button_layout.addWidget(clear_btn)
        
        export_btn = QtWidgets.QPushButton("📤 Export History")
        export_btn.clicked.connect(self.export_history)
        button_layout.addWidget(export_btn)
        
        button_layout.addStretch()
        
        close_btn = QtWidgets.QPushButton("❌ Close")
        close_btn.clicked.connect(self.accept)
        button_layout.addWidget(close_btn)
        
        layout.addLayout(button_layout)

    def calculate_history_stats(self):
        """Calculate statistics from OCR history"""
        if not self.history:
            return "No history data available"
        
        total_ocr = len(self.history)
        keras_count = sum(1 for h in self.history if 'Keras' in h['source'])
        tesseract_count = sum(1 for h in self.history if 'Tesseract' in h['source'])
        consistency_high = sum(1 for h in self.history if 'High Consistency' in h['source'])
        
        avg_length = sum(h['length'] for h in self.history) / total_ocr if total_ocr > 0 else 0
        
        return f"""📊 OCR Performance Statistics:
• Total OCR Operations: {total_ocr}
• Keras-OCR Results: {keras_count} ({keras_count/total_ocr*100:.1f}%)
• Tesseract Results: {tesseract_count} ({tesseract_count/total_ocr*100:.1f}%)
• High Consistency Results: {consistency_high} ({consistency_high/total_ocr*100:.1f}%)
• Average Text Length: {avg_length:.1f} characters
• Consistency Rate: {consistency_high/total_ocr*100:.1f}%"""

    def clear_history(self):
        """Clear OCR history"""
        result = QtWidgets.QMessageBox.question(self, "Clear History", 
            "Are you sure you want to clear all OCR history?")
        if result == QtWidgets.QMessageBox.Yes:
            self.history.clear()
            self.accept()

    def export_history(self):
        """Export OCR history to file"""
        filename, _ = QtWidgets.QFileDialog.getSaveFileName(
            self, "Export OCR History", 
            f"ocr_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json",
            "JSON Files (*.json);;All Files (*)"
        )
        
        if filename:
            try:
                with open(filename, 'w', encoding='utf-8') as f:
                    json.dump(self.history, f, indent=2, ensure_ascii=False)
                QtWidgets.QMessageBox.information(self, "Export Complete", 
                    f"OCR history exported to {filename}")
            except Exception as e:
                QtWidgets.QMessageBox.critical(self, "Export Error", 
                    f"Failed to export history: {str(e)}")

def main():
    """Main application entry point"""
    app = QtWidgets.QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    
    app.setApplicationName("Advanced OCR Tool")
    app.setApplicationVersion("2.1")
    app.setOrganizationName("AI Tools")
    
    if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
        QtWidgets.QMessageBox.critical(None, "System Tray Error", 
            "System tray is not available on this system.")
        sys.exit(1)
    
    try:
        tray_app = AdvancedOCRTool()
        tray_app.show()
        
        tray_app.show_notification(
            "🚀 Advanced OCR Ready", 
            "Enhanced OCR with consistency checks!\n"
            "New: Multi-Attempt OCR for better accuracy"
        )
        
        print("🤖 Advanced OCR Tool v2.1 started successfully!")
        print("🆕 New features:")
        print("  • 🔄 Multi-Attempt OCR for maximum consistency")
        print("  • 📊 Adaptive preprocessing based on image analysis")
        print("  • 🔍 Consistency checking between OCR methods")
        print("  • 📜 OCR history and performance tracking")
        print("🔧 Right-click system tray icon to access features")
        
        sys.exit(app.exec_())
        
    except Exception as e:
        print(f"❌ Failed to start application: {e}")
        traceback.print_exc()
        QtWidgets.QMessageBox.critical(None, "Startup Error", 
            f"Failed to start Advanced OCR Tool:\n\n{str(e)}")
        sys.exit(1)

if __name__ == "__main__":
    main()
