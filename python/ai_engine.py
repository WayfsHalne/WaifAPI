# ai_engine.py

import json
import requests
from config import USE_COPILOT, GEMINI_API_KEY, COPILOT_API_KEY
from utils import log, format_instruction
from memory import enrich_with_context
from copilot_web import send_to_copilot_web  # utilisé si Copilot sans clé

# === 🔮 Gemini API ===
def call_gemini_api(prompt, api_key):
    url = "https://generativelanguage.googleapis.com/v1/models/gemini-2.5-pro:generateContent"
    headers = {"Content-Type": "application/json"}
    params = {"key": api_key}
    data = {
        "contents": [{"parts": [{"text": prompt}]}]
    }

    try:
        response = requests.post(url, headers=headers, params=params, json=data)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        log(f"❌ Erreur Gemini API : {str(e)}")
        return None

# === 🧠 Interprétation brute Gemini → étapes ===
def parse_response_to_steps(text):
    """
    Analyse le texte brut de Gemini et extrait des étapes exploitables.
    """
    lines = text.strip().split("\n")
    steps = []

    for line in lines:
        if line:
            steps.append({
                "description": line,
                "action": "noop",  # À améliorer si tu veux détecter des actions
                "requires_visual": False
            })

    return {"steps": steps}

# === 🧪 Simulateur IA local ===
def mock_ai_response(user_input, context):
    log("🧪 Simulation IA en cours...")
    if "fichier" in user_input and "gemini.txt" in user_input:
        return {
            "steps": [
                {"description": "Ouvrir l'explorateur de fichiers", "action": "open_explorer", "requires_visual": False},
                {"description": "Naviguer vers D:", "action": "navigate_to_drive", "target": "D:", "requires_visual": True},
                {"description": "Créer un fichier texte nommé gemini.txt", "action": "create_text_file", "filename": "gemini.txt", "content": "hello world !", "requires_visual": False}
            ]
        }
    else:
        return {
            "steps": [
                {"description": "Instruction non reconnue", "action": "noop", "requires_visual": False}
            ]
        }

# === 🚀 Envoi à l'IA ===
def send_request_to_ai(user_input, context):
    enriched_input = enrich_with_context(user_input, context)
    formatted_input = format_instruction(enriched_input)

    if USE_COPILOT and not COPILOT_API_KEY:
        # Utilise Copilot Web via Selenium
        response_text = send_to_copilot_web(formatted_input)
        return {
            "steps": [
                {
                    "description": response_text,
                    "action": "noop",
                    "requires_visual": False
                }
            ]
        }

    elif USE_COPILOT and COPILOT_API_KEY:
        # 🔒 API OpenAI (à implémenter plus tard)
        # response_text = call_copilot_api(formatted_input, COPILOT_API_KEY)
        # return parse_response_to_steps(response_text)
        return mock_ai_response(formatted_input, context)

    else:
        # Utilise Gemini API
        response_json = call_gemini_api(formatted_input, GEMINI_API_KEY)
        if response_json and "candidates" in response_json:
            response_text = response_json["candidates"][0]["content"]["parts"][0]["text"]
            return parse_response_to_steps(response_text)
        else:
            return {
                "steps": [
                    {"description": "Réponse Gemini vide ou invalide", "action": "noop", "requires_visual": False}
                ]
            }

# === 🧠 Interprétation finale ===
def interpret_ai_response(response):
    if not response or "steps" not in response:
        log("⚠️ Réponse IA vide ou mal formée.")
        return []

    steps = response["steps"]
    interpreted_steps = []

    for step in steps:
        interpreted_steps.append({
            "description": step.get("description", "Étape sans description"),
            "action": step.get("action", "noop"),
            "requires_visual": step.get("requires_visual", False),
            "filename": step.get("filename"),
            "content": step.get("content"),
            "target": step.get("target")
        })

    log(f"🧠 Étapes interprétées : {len(interpreted_steps)}")
    return interpreted_steps
