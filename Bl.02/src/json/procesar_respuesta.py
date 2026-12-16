import json

respuesta_api = """
{
    "id_peticion": "abc-123",
    "data": {
        "status": "OK",
        "tiempo_ms": 52
    }
}
"""

try:
    datos = json.loads(respuesta_api)

except json.JSONDecodeError as e:
    print(f"Error: la respuesta no es un JSON válido: {e}")

else:
    print(f"ID de petición: {datos['id_peticion']}")
    print(f"Estado: {datos['data']['status']}")
    print(f"Tiempo de respuesta: {datos['data']['tiempo_ms']} ms")
