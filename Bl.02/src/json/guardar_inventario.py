import json

inventario = [
    {
        "hostname": "web-02",
        "ip": "192.168.1.50",
        "os": "Linux",
    },
    {
        "hostname": "sql-01",
        "ip": "192.168.1.60",
        "os": "Windows",
    },
]

FICHERO_SALIDA = "inventario.json"

try:
    with open(FICHERO_SALIDA, "w", encoding="utf-8") as fichero:
        json.dump(inventario, fichero, indent=4, ensure_ascii=False)
        fichero.write("\n")

except OSError as e:
    print(f"Error al escribir el fichero: {e}")

else:
    print(f"Inventario guardado en {FICHERO_SALIDA}")
