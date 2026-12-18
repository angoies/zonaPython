import sqlite3

conexion = sqlite3.connect("inventario.db")

try:
    cursor = conexion.cursor()
    sql = "SELECT id, hostname, ip, os, estado FROM servidores ORDER BY id"
    cursor.execute(sql)
    servidores = cursor.fetchall()
finally:
    conexion.close()

print(f"--- INVENTARIO ({len(servidores)} servidores) ---")
for id_srv, hostname, ip, os_srv, estado in servidores:
    print(f"ID: {id_srv:<2} | Host: {hostname:<8} | IP: {ip:<15} | SO: {os_srv:<10} | {estado}")