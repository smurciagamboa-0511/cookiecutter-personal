import os
import subprocess

MESSAGE_COLOR = "\033[1;32m"
RESET_ALL = "\033[0m"

print(f"{MESSAGE_COLOR}Casi listo!")
print(f"Instalando un repositorio de Git para el proyecto...{RESET_ALL}")

subprocess.call(["git", "init"])
subprocess.call(["git", "add", "*"])
subprocess.call(["git", "commit", "-m", "Initial commit"])

print(f"{MESSAGE_COLOR}Repositorio de Git inicializado y primer commit realizado.{RESET_ALL}")