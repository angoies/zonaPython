import requests
import json

url = "https://dummyjson.com/products/1"
respuesta = requests.get(url, timeout=10)
respuesta.raise_for_status()

# Opción 1: Obtener el texto JSON y deserializarlo
texto_json = respuesta.text
datos = json.loads(texto_json)

print(type(texto_json))  # <class 'str'>
print(type(datos))       # <class 'dict'>
print(datos["title"])

# Opción 2: Obtener directamente el diccionario
datos = respuesta.json()

print(type(datos))       # <class 'dict'>
print(datos["title"])
