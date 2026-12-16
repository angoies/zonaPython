import json

informe = {
    "hostname": "web-01",
    "activo": True,
    "observaciones": "Conexión estable",
    "error": None,
    "latencia_ms": 23.5,
}

texto_json = json.dumps(informe, indent=4, ensure_ascii=False)

print(texto_json)
print(type(texto_json))

print(informe)
print(type(informe))
