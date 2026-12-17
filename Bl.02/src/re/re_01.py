import re

texto = "INFO: Proceso iniciado. ERROR: Fichero no encontrado."
patron = r"ERROR"
# patron = r"error"
match = re.search(patron, texto)

if match:
    print("Se ha encontrado una coincidencia.")
    print(f"Texto encontrado: {match.group()}")
    # print(match)
else:
    print("No se ha encontrado ninguna coincidencia.")