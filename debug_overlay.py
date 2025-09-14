#!/usr/bin/env python3
import sys
import os
import logging

# Set up logging first
logging.basicConfig(
    level=logging.DEBUG,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.StreamHandler(sys.stdout),
        logging.FileHandler('/tmp/overlay_debug.log')
    ]
)

logger = logging.getLogger(__name__)

try:
    logger.info("=== Starting AI Overlay Debug Version ===")
    
    # Test imports one by one
    logger.info("Testing imports...")
    
    logger.info("Importing PyQt5...")
    from PyQt5 import QtWidgets, QtGui, QtCore
    logger.info("✓ PyQt5 imported successfully")
    
    logger.info("Importing PIL...")
    from PIL import Image
    logger.info("✓ PIL imported successfully")
    
    logger.info("Importing pytesseract...")
    import pytesseract
    logger.info("✓ pytesseract imported successfully")
    
    logger.info("Importing other modules...")
    import requests, pyperclip
    logger.info("✓ Other modules imported successfully")

    logger.info("Creating QApplication...")
    app = QtWidgets.QApplication(sys.argv)
    app.setQuitOnLastWindowClosed(False)
    logger.info("✓ QApplication created successfully")

    # Test system tray availability
    logger.info("Checking system tray availability...")
    if not QtWidgets.QSystemTrayIcon.isSystemTrayAvailable():
        logger.error("❌ System tray is NOT available!")
        QtWidgets.QMessageBox.critical(None, "System Tray Error", 
            "System tray is not available on this desktop environment.")
        sys.exit(1)
    else:
        logger.info("✓ System tray is available")

    # Create a simple tray icon
    logger.info("Creating tray icon...")
    icon = app.style().standardIcon(QtWidgets.QStyle.SP_ComputerIcon)
    tray = QtWidgets.QSystemTrayIcon(icon)
    logger.info("✓ Tray icon created")

    # Create menu
    logger.info("Creating menu...")
    menu = QtWidgets.QMenu()
    
    def test_action():
        logger.info("Test action clicked!")
        QtWidgets.QMessageBox.information(None, "Test", "Menu item clicked successfully!")
    
    def quit_action():
        logger.info("Quit action clicked!")
        app.quit()
    
    test_menu_item = QtWidgets.QAction("🧪 Test", None)
    test_menu_item.triggered.connect(test_action)
    menu.addAction(test_menu_item)
    
    quit_menu_item = QtWidgets.QAction("❌ Quit", None)
    quit_menu_item.triggered.connect(quit_action)
    menu.addAction(quit_menu_item)
    
    logger.info("✓ Menu created with actions")

    # Set up tray
    tray.setContextMenu(menu)
    tray.setToolTip("Debug AI Overlay - Right-click to test")
    logger.info("✓ Menu attached to tray")

    # Show tray
    logger.info("Showing tray icon...")
    tray.show()
    logger.info("✓ Tray icon should now be visible")

    # Show notification
    tray.showMessage("Debug Overlay", "Debug version started! Right-click tray icon.", 
                     QtWidgets.QSystemTrayIcon.Information, 3000)
    logger.info("✓ Notification sent")

    logger.info("=== Setup Complete - Starting Event Loop ===")
    logger.info("Look for the tray icon and right-click it to test.")
    
    # Start event loop
    result = app.exec_()
    logger.info(f"Event loop ended with result: {result}")

except ImportError as e:
    logger.error(f"❌ Import Error: {e}")
    print(f"Missing package: {e}")
    print("Try: pip install PyQt5 pillow pytesseract requests pyperclip")
    
except Exception as e:
    logger.error(f"❌ Unexpected error: {e}")
    import traceback
    logger.error(f"Traceback: {traceback.format_exc()}")
    raise

finally:
    logger.info("=== Debug session ended ===")
