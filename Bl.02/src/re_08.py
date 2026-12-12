import re

texto = "Error al abrir el fichero"

if re.search(r"ERROR", texto, re.IGNORECASE):
    print("Se encontró un error")