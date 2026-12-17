import sqlite3

sql = """
INSERT INTO servidores (hostname, ip, os, estado)
VALUES (?, ?, ?, ?)
"""

# datos_servidor = ("web-01", "192.168.1.10", "Linux", "Activo")
datos_servidor = ("db-01", "192.168.1.20", "Windows", "Mantenimiento")

conexion = sqlite3.connect("inventario.db")
try:
    cursor = conexion.cursor()
    cursor.execute(sql, datos_servidor)
    id_servidor = cursor.lastrowid
    conexion.commit()
    print(f"Servidor insertado con ID {id_servidor}")
except sqlite3.IntegrityError as e:
    conexion.rollback()
    print(f"No se cumplen las restricciones de la tabla: {e}")
except sqlite3.Error as e:
    conexion.rollback()
    print(f"Error de base de datos: {e}")
finally:
    conexion.close()