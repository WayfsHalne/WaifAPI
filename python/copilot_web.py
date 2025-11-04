# copilot_web.py

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
from utils import log

def send_to_copilot_web(prompt):
    """
    Ouvre Copilot Web, envoie une requête, et attend la réponse.
    """
    log("🌐 Lancement de Copilot Web via Selenium...")

    # Lance le navigateur (Edge ou Chrome)
    options = webdriver.ChromeOptions()
    options.add_argument("--start-maximized")
    driver = webdriver.Chrome(options=options)

    try:
        driver.get("https://copilot.microsoft.com")
        time.sleep(5)  # Laisse le temps de charger

        # Trouve la zone de saisie
        input_box = driver.find_element(By.TAG_NAME, "textarea")
        input_box.send_keys(prompt)
        input_box.send_keys(Keys.ENTER)

        log(f"💬 Requête envoyée : {prompt}")
        time.sleep(10)  # Laisse le temps à Copilot de répondre

        # Tu peux ici ajouter du code pour récupérer la réponse si tu veux l’extraire
        return "✅ Requête envoyée à Copilot Web (réponse visible dans le navigateur)"

    except Exception as e:
        log(f"❌ Erreur Copilot Web : {str(e)}")
        return f"Erreur : {str(e)}"

    finally:
        # Ne ferme pas le navigateur pour que tu puisses lire la réponse
        pass
