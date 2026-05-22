# app.py
from config import FEATURES
import datetime

def log(msg):
    if FEATURES.get("logs", False):
        print(f"[{datetime.datetime.now()}] {msg}")

def main():
    log("Iniciando v2.0")
    
    if FEATURES.get("user_input", False):
        nombre = input("Nombre: ")
        print(f"Hola {nombre}")
    else:
        print("Hola Mundo")
    
    log("Fin")

if __name__ == "__main__":
    main()