# memory.py

import json
import os
from utils import log

CONTEXT_FILE = "waifapi_context.json"

def load_context():
    """
    Charge le contexte depuis le fichier local.
    """
    if not os.path.exists(CONTEXT_FILE):
        log("📂 Aucun contexte trouvé, initialisation...")
        return {}

    try:
        with open(CONTEXT_FILE, "r", encoding="utf-8") as f:
            context = json.load(f)
            log("📥 Contexte chargé.")
            return context
    except Exception as e:
        log(f"⚠️ Erreur de chargement du contexte : {str(e)}")
        return {}

def save_context(context):
    """
    Sauvegarde le contexte dans le fichier local.
    """
    try:
        with open(CONTEXT_FILE, "w", encoding="utf-8") as f:
            json.dump(context, f, indent=2, ensure_ascii=False)
            log("💾 Contexte sauvegardé.")
    except Exception as e:
        log(f"⚠️ Erreur de sauvegarde du contexte : {str(e)}")

def update_context(step, result):
    """
    Met à jour le contexte avec une nouvelle étape et son résultat.
    """
    context = load_context()
    history = context.get("history", [])
    history.append({
        "description": step.get("description"),
        "action": step.get("action"),
        "status": result.get("status"),
        "error": result.get("error")
    })
    context["history"] = history
    save_context(context)

def enrich_with_context(user_input, context):
    """
    Ajoute des éléments de contexte à la requête utilisateur.
    """
    history = context.get("history", [])
    if not history:
        return user_input

    last_action = history[-1].get("action", "")
    last_status = history[-1].get("status", "")
    enriched = f"{user_input} (dernière action : {last_action}, statut : {last_status})"
    return enriched

def reset_context():
    """
    Réinitialise le contexte.
    """
    if os.path.exists(CONTEXT_FILE):
        os.remove(CONTEXT_FILE)
        log("🧹 Contexte réinitialisé.")
