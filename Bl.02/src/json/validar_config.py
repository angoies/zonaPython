import json


def validar_config(config):
    if not isinstance(config, dict):
        raise ValueError("La configuración debe ser un diccionario")

    hostname = config.get("hostname")
    if not isinstance(hostname, str) or not hostname.strip():
        raise ValueError("El hostname debe ser una cadena no vacía")

    puertos = config.get("puertos_abiertos")
    if not isinstance(puertos, list):
        raise ValueError("Los puertos deben estar en una lista")

    for puerto in puertos:
        if type(puerto) is not int or not 1 <= puerto <= 65535:
            raise ValueError(f"Puerto no válido: {puerto}")


try:
    with open("config.json", "r", encoding="utf-8") as fichero:
        config = json.load(fichero)

    validar_config(config)

except FileNotFoundError:
    print("No se encuentra config.json")

except json.JSONDecodeError as e:
    print(f"Error de sintaxis JSON: {e}")

except UnicodeDecodeError:
    print("Error de codificación UTF-8")

except ValueError as e:
    print(f"Error de validación: {e}")

except OSError as e:
    print(f"Error de acceso al fichero: {e}")

else:
    print("Hostname y lista de puertos válidos")
