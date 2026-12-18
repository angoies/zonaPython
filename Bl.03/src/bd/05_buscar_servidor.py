import sqlite3

hostname = input("Nombre del servidor: ").strip()

conexion = sqlite3.connect("inventario.db")
try:
    cursor = conexion.cursor()
    cursor.execute(
        "SELECT hostname, ip, estado FROM servidores WHERE hostname = ?",
        (hostname,)
    )
    servidor = cursor.fetchone()
finally:
    conexion.close()

if servidor is None:
    print("Servidor no encontrado")
else:
    nombre, ip, estado = servidor
    print(f"{nombre}: {ip} ({estado})")