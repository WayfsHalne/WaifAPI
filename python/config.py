# config.py

import os

# === 🔐 Clés API (à sécuriser en prod) ===
GEMINI_API_KEY = "AIzaSyCLxL6A3eJwBY2060SmfGPgmEWyuAPik6g"
COPILOT_API_KEY = ""

# === 🧠 Choix du moteur IA ===
# True → utilise Copilot ; False → utilise Gemini
USE_COPILOT = False

# === 📁 Chemins par défaut ===
DEFAULT_SAVE_PATH = "D:/"
SCREENSHOT_DIR = os.path.join("assets", "screenshots")
CONTEXT_FILE = "waifapi_context.json"

# === 📸 Options visuelles ===
ENABLE_SCREENSHOTS = True
SCREENSHOT_FORMAT = "png"

# === ⏱️ Délais et timing ===
REQUEST_TIMEOUT = 10  # secondes
STEP_DELAY = 1.5      # délai entre les étapes exécutées

# === 🧾 Interface utilisateur ===
WELCOME_MESSAGE = "🧠 WaifAPI — Assistant IA pour tâches complexes"
EXIT_COMMAND = "exit"

# === 🪵 Journalisation ===
LOGGING_ENABLED = True
LOG_FILE = "waifapi_log.txt"

# === 🌐 Langue et localisation ===
DEFAULT_LANGUAGE = "fr"
USER_REGION = "FR-Normandie"

# === 🧪 Mode debug / simulation ===
DEBUG_MODE = True
SIMULATE_IA = True  # Active le simulateur IA si pas d'API réelle

# === 🧩 Extensions futures ===
MULTI_USER_SUPPORT = False
ENABLE_OCR = False
ENABLE_AUDIO_FEEDBACK = False
