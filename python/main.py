# main.py

import time
from ai_engine import send_request_to_ai, interpret_ai_response
from executor import execute_instruction
from visual_feedback import capture_screen
from memory import load_context, update_context
from config import ENABLE_SCREENSHOTS, DEFAULT_SAVE_PATH
from utils import log, format_instruction

def display_intro():
    print("=" * 80)
    print("🧠 WaifAPI — Assistant IA pour tâches complexes")
    print("Tapez 'exit' pour quitter à tout moment.")
    print("=" * 80)

def get_user_input():
    return input("\n🗣️ Quelle est votre requête ?\n> ").strip()

def main_loop():
    context = load_context()
    display_intro()

    while True:
        user_input = get_user_input()
        if user_input.lower() == "exit":
            log("Session terminée par l'utilisateur.")
            break

        log(f"Requête reçue : {user_input}")
        formatted_input = format_instruction(user_input)

        # Envoi à l'IA
        ai_response = send_request_to_ai(formatted_input, context)
        log(f"Réponse IA : {ai_response}")

        # Interprétation de la réponse
        steps = interpret_ai_response(ai_response)
        if not steps:
            print("⚠️ L'IA n'a pas pu interpréter la requête.")
            continue

        for i, step in enumerate(steps, 1):
            print(f"\n🔧 Étape {i} : {step['description']}")
            if ENABLE_SCREENSHOTS and step.get("requires_visual"):
                screenshot_path = capture_screen()
                print(f"📸 Capture enregistrée : {screenshot_path}")
                # Optionnel : envoyer à l'IA pour analyse visuelle

            result = execute_instruction(step)
            print(f"✅ Résultat : {result['status']}")
            if result.get("error"):
                print(f"❌ Erreur : {result['error']}")

            update_context(step, result)

        print("\n🎯 Tâche terminée.\n")

if __name__ == "__main__":
    try:
        main_loop()
    except KeyboardInterrupt:
        print("\n👋 Interruption manuelle. À bientôt !")
