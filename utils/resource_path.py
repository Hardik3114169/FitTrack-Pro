import os
import sys

#resource_path() is a helper function used to locate application resources such as images, icons, and other bundled files. When running as a PyInstaller executable
def resource_path(path):
    
    try:
        base_path = sys._MEIPASS     # sys._MEIPASS is a special variable created by PyInstaller when your Python program is running as an EXE,It contains the path to a temporary folder where PyInstaller extracts your bundled files
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, path)


# folder for storing receipts, reports, and member photos
def get_writable_path(path):

    if getattr(sys, 'frozen', False):
        base_path = os.path.dirname(sys.executable)
    else:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, path)