import json

FICHERO_ENTRADA = "config.json"
FICHERO_SALIDA = "config_actualizado.json"

try:
    with open(FICHERO_ENTRADA, "r", encoding="utf-8") as fichero:
        config = json.load(fichero)

    # Modificamos el diccionario en memoria.
    config["admin"]["email"] = "sistemas@empresa.com"

    # Guardamos el documento completo en otro fichero.
    with open(FICHERO_SALIDA, "w", encoding="utf-8") as fichero:
        json.dump(config, fichero, indent=4, ensure_ascii=False)
        fichero.write("\n")

except FileNotFoundError as e:
    print(f"No se encuentra el fichero o directorio: {e.filename}")

except json.JSONDecodeError as e:
    print(f"JSON no válido: línea {e.lineno}, columna {e.colno}")

except UnicodeDecodeError:
    print("El fichero de entrada no está codificado correctamente en UTF-8")

except (KeyError, TypeError) as e:
    print(f"Estructura de datos inesperada: {e}")

except OSError as e:
    print(f"Error de acceso a ficheros: {e}")

else:
    print(f"Configuración actualizada en {FICHERO_SALIDA}")
