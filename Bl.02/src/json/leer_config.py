import json

FICHERO_CONFIG = "config.json"

try:
    with open(FICHERO_CONFIG, "r", encoding="utf-8") as fichero:
        datos = json.load(fichero)

except FileNotFoundError:
    print(f"Error: no se encuentra {FICHERO_CONFIG}")

except json.JSONDecodeError as e:
    print(f"Error: JSON no válido en línea {e.lineno}, columna {e.colno}")

except UnicodeDecodeError:
    print("Error: el fichero no se puede leer como UTF-8")

except OSError as e:
    print(f"Error de acceso al fichero: {e}")

else:
    print(f"Hostname: {datos['hostname']}")
    print(f"IP pública: {datos['ip_publica']}")
    print(f"Puertos: {datos['puertos_abiertos']}")
    print(f"Primer puerto: {datos['puertos_abiertos'][0]}")
    print(f"Email del admin: {datos['admin']['email']}")
