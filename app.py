# app.py - v2.0
import datetime

# Feature flag
VERSION = "2.0"
USE_USER_INPUT = True
USE_LOGS = True
USE_I18N = True

def log(message):
    if USE_LOGS:
        print(f"[{datetime.datetime.now()}] {message}")

def get_greeting(lang="es"):
    if not USE_I18N:
        return "Hola"
    
    greetings = {
        "es": "Hola",
        "en": "Hello",
        "fr": "Bonjour"
    }
    return greetings.get(lang, "Hola")

def main():
    log("Iniciando aplicacion v2.0")
    
    if USE_USER_INPUT:
        nombre = input("¿Cómo te llamas? ")
        lang = input("Idioma (es/en/fr): ").lower()
        saludo = get_greeting(lang)
        print(f"{saludo} {nombre}!")
    else:
        print("Hola Mundo")
    
    log("Finalizando aplicacion")

if __name__ == "__main__":
    main()