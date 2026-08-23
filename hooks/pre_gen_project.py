import os
import sys

project_slug = "{{ cookiecutter.project_slug }}"

ERROR_COLOR = "\033[91m"
MESSAGE_COLOR = "\033[93m"
RESET_COLOR = "\033[0m"

if project_slug != project_slug.lower():
    print(
        f"{ERROR_COLOR}Error: {RESET_COLOR}El nombre del proyecto debe estar en minúsculas. "
        f"Por favor, utiliza solo letras minúsculas, números y guiones bajos."
    )
    sys.exit(1)

print(f"{MESSAGE_COLOR}Nombre del proyecto: {RESET_COLOR}{project_slug}")
print(f"Creando el proyecto en la ruta: {os.getcwd()}/{project_slug}")