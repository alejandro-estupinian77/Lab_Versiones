# app.py - v2.0 con variables de entorno
import os
import datetime

# Leer variables de entorno (con valores por defecto)
USER_INPUT = os.getenv("USER_INPUT", "True").lower() == "true"
SHOW_LOGS = os.getenv("SHOW_LOGS", "True").lower() == "true"
MULTI_LANGUAGE = os.getenv("MULTI_LANGUAGE", "True").lower() == "true"
SHOW_VERSION = os.getenv("SHOW_VERSION", "True").lower() == "true"

def log(message):
    """Muestra logs solo si SHOW_LOGS está activado"""
    if SHOW_LOGS:
        print(f"[{datetime.datetime.now()}] {message}")

def get_greeting(lang="es"):
    """Retorna saludo según idioma"""
    if not MULTI_LANGUAGE:
        return "Hola"
    
    greetings = {
        "es": "Hola",
        "en": "Hello",
        "fr": "Bonjour",
        "it": "Ciao",
        "de": "Hallo"
    }
    return greetings.get(lang, "Hola")

def main():
    if SHOW_VERSION:
        print("=" * 40)
        print("Aplicacion v2.0 - Modo interactivo")
        print("=" * 40)
    
    log("Iniciando aplicacion")
    
    # Comportamiento según USER_INPUT
    if USER_INPUT:
        nombre = input("¿Cómo te llamas? ")
        
        if MULTI_LANGUAGE:
            print("Idiomas disponibles: es, en, fr, it, de")
            lang = input("Elige idioma: ").lower()
            saludo = get_greeting(lang)
        else:
            saludo = get_greeting("es")
        
        print(f"\n{saludo} {nombre}! Bienvenido/a.\n")
    else:
        # Modo automático (similar a v1.0)
        print("\nHola Mundo\n")
    
    log("Finalizando aplicacion")
    
    # Mostrar configuración actual
    if SHOW_LOGS:
        print(f"\n[DEBUG] Config: USER_INPUT={USER_INPUT}, SHOW_LOGS={SHOW_LOGS}, MULTI_LANGUAGE={MULTI_LANGUAGE}")

if __name__ == "__main__":
    main()