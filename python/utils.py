# utils.py

import os
from datetime import datetime

# === 🪵 Journalisation ===
def log(message):
    """
    Affiche un message avec timestamp.
    Peut être étendu pour écrire dans un fichier.
    """
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"[{timestamp}] {message}")

# === ✍️ Formatage ===
def format_instruction(text):
    """
    Nettoie et formate une instruction utilisateur.
    """
    return text.strip().lower()

# === 📄 Création de fichier texte ===
def create_text_file(path, filename, content):
    """
    Crée un fichier texte avec le contenu donné.
    Retourne le chemin complet.
    """
    if not os.path.exists(path):
        os.makedirs(path)

    full_path = os.path.join(path, filename)
    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)
    log(f"📄 Fichier créé : {full_path}")
    return full_path

# === 🕒 Timestamp brut ===
def get_timestamp():
    """
    Retourne un timestamp brut pour nommage de fichiers.
    """
    return datetime.now().strftime("%Y%m%d_%H%M%S")

# === 🧹 Nettoyage de chaîne ===
def clean_text(text):
    """
    Supprime les caractères spéciaux et espaces inutiles.
    """
    return ''.join(c for c in text if c.isalnum() or c in (' ', '_', '-')).strip()
