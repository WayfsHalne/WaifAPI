# executor.py

import os
import subprocess
import pyautogui
import time
from config import DEFAULT_SAVE_PATH
from utils import log, create_text_file

def execute_instruction(step):
    """
    Exécute une instruction donnée par l'IA.
    Retourne un dictionnaire avec le statut et les erreurs éventuelles.
    """
    action = step.get("action", "noop")
    log(f"🔧 Exécution de l'action : {action}")

    try:
        if action == "noop":
            return {"status": "Aucune action nécessaire."}

        elif action == "open_explorer":
            return open_file_explorer()

        elif action == "navigate_to_drive":
            target = step.get("target", "D:")
            return navigate_to_drive(target)

        elif action == "create_text_file":
            filename = step.get("filename", "output.txt")
            content = step.get("content", "")
            return create_file(DEFAULT_SAVE_PATH, filename, content)

        else:
            return {"status": "Action inconnue", "error": f"Action '{action}' non reconnue."}

    except Exception as e:
        log(f"❌ Erreur lors de l'exécution : {str(e)}")
        return {"status": "Échec", "error": str(e)}

# === Actions concrètes ===

def open_file_explorer():
    """
    Ouvre l'explorateur de fichiers.
    """
    try:
        subprocess.Popen("explorer")
        time.sleep(1)
        return {"status": "Explorateur ouvert"}
    except Exception as e:
        return {"status": "Échec", "error": str(e)}

def navigate_to_drive(drive_letter):
    """
    Simule la navigation vers un lecteur (ex: D:) dans l'explorateur.
    """
    try:
        pyautogui.write(drive_letter)
        pyautogui.press("enter")
        time.sleep(1)
        return {"status": f"Navigué vers {drive_letter}"}
    except Exception as e:
        return {"status": "Échec navigation", "error": str(e)}

def create_file(path, filename, content):
    """
    Crée un fichier texte avec contenu.
    """
    try:
        full_path = create_text_file(path, filename, content)
        return {"status": f"Fichier créé : {full_path}"}
    except Exception as e:
        return {"status": "Échec création fichier", "error": str(e)}
