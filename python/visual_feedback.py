# visual_feedback.py

import os
import time
import pyautogui
from utils import log

SCREENSHOT_DIR = os.path.join("assets", "screenshots")

def ensure_directory_exists(path):
    """
    Crée le dossier de capture s'il n'existe pas.
    """
    if not os.path.exists(path):
        os.makedirs(path)
        log(f"📁 Dossier créé : {path}")

def generate_filename():
    """
    Génère un nom de fichier unique basé sur le timestamp.
    """
    timestamp = time.strftime("%Y%m%d_%H%M%S")
    return f"screenshot_{timestamp}.png"

def capture_screen():
    """
    Capture l'écran entier et sauvegarde l'image.
    Retourne le chemin du fichier.
    """
    try:
        ensure_directory_exists(SCREENSHOT_DIR)
        filename = generate_filename()
        filepath = os.path.join(SCREENSHOT_DIR, filename)

        screenshot = pyautogui.screenshot()
        screenshot.save(filepath)

        log(f"📸 Capture enregistrée : {filepath}")
        return filepath

    except Exception as e:
        log(f"⚠️ Erreur de capture : {str(e)}")
        return None
