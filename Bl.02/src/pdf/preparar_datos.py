import json
import sqlite3

# 1. Crear inventario.json
inventario = [
    {"hostname": "srv-web-01", "ip": "192.168.1.10", "os": "Ubuntu 24.04 LTS"},
    {"hostname": "srv-db-01", "ip": "192.168.1.20", "os": "Debian 12"},
    {"hostname": "srv-proxy-01", "ip": "192.168.1.30", "os": "Alpine Linux 3.20"},
    {"hostname": "srv-backup-01", "ip": "192.168.1.40", "os": "Rocky Linux 9"},
]
with open("inventario.json", "w", encoding="utf-8") as f:
    json.dump(inventario, f, indent=4, ensure_ascii=False)

# 2. Crear ips.txt
ips = ["8.8.8.8", "1.1.1.1", "10.255.255.1", "127.0.0.1"]
with open("ips.txt", "w", encoding="utf-8") as f:
    f.write("\n".join(ips) + "\n")

# 3. Crear tareas.db (SQLite)
conn = sqlite3.connect("tareas.db")
cursor = conn.cursor()
cursor.execute("""
    CREATE TABLE IF NOT EXISTS tareas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        descripcion TEXT NOT NULL,
        completada INTEGER NOT NULL DEFAULT 0
    )
""")
cursor.execute("DELETE FROM tareas")
tareas_ejemplo = [
    ("Actualizar certificados SSL del servidor web", 0),
    ("Revisar espacio en disco de srv-db-01", 1),
    ("Configurar copia de seguridad incremental", 0),
    ("Auditar reglas del firewall perimetral", 0),
]
cursor.executemany(
    "INSERT INTO tareas (descripcion, completada) VALUES (?, ?)",
    tareas_ejemplo,
)
conn.commit()
conn.close()

print("Datos de ejemplo creados: inventario.json, ips.txt y tareas.db")
