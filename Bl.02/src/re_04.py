import re

texto = "Status: ERROR, Usuario: admin, Fichero: /etc/passwd"
patron = r"Usuario:\s*(\w+)"

match = re.search(patron, texto)

if match:
    print(f"Coincidencia total: {match.group(0)}")
    print(f"Usuario extraído: {match.group(1)}")
else:
    print("No se encontró el usuario.")