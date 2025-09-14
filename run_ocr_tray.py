#!/usr/bin/env python3

import subprocess
import sys
import os

def check_dependencies():
    """Check if required dependencies are installed"""
    required_packages = ['keras_ocr', 'PyQt5', 'PIL', 'pytesseract', 'pyperclip', 'requests', 'numpy']
    missing = []
    
    for package in required_packages:
        try:
            __import__(package)
        except ImportError:
            missing.append(package)
    
    if missing:
        print(f"❌ Missing packages: {', '.join(missing)}")
        print("Install with: pip3 install " + " ".join(missing))
        return False
    return True

def check_weights_file():
    """Check if weights file exists"""
    weights_path = "/home/shawn/aios-skin/keras_ocr_trained_weights.h5"
    if not os.path.exists(weights_path):
        print(f"❌ Weights file not found: {weights_path}")
        return False
    print(f"✅ Weights file found: {weights_path}")
    return True

def main():
    print("🚀 Starting AI-Enhanced OCR Tray...")
    
    if not check_dependencies():
        sys.exit(1)
    
    if not check_weights_file():
        sys.exit(1)
    
    # Run the main application
    script_path = os.path.join(os.path.dirname(__file__), "enhanced_ocr_tray.py")
    subprocess.run([sys.executable, script_path])

if __name__ == "__main__":
    main()
