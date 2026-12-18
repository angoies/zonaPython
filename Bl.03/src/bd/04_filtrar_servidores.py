import sqlite3

filtro_os = input("Sistema operativo [Linux/Windows]: ").strip()

conexion = sqlite3.connect("inventario.db")
try:
    cursor = conexion.cursor()
    sql = """
    SELECT hostname, ip, estado FROM servidores
    WHERE os = ?
    ORDER BY hostname
    """
    cursor.execute(sql, (filtro_os,))
    servidores = cursor.fetchall()
finally:
    conexion.close()

if servidores:
    for hostname, ip, estado in servidores:
        print(f"{hostname:15} {ip:15} {estado}")
else:
    print("No se han encontrado servidores")