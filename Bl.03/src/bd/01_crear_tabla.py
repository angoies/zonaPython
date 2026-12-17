import sqlite3

sql = """
CREATE TABLE IF NOT EXISTS servidores (
    id INTEGER PRIMARY KEY,
    hostname TEXT NOT NULL UNIQUE,
    ip TEXT NOT NULL,
    os TEXT NOT NULL,
    estado TEXT NOT NULL DEFAULT 'Activo'
        CHECK (estado IN ('Activo', 'Mantenimiento', 'Inactivo'))
)
"""

conexion = sqlite3.connect("inventario.db")
try:
    cursor = conexion.cursor()
    cursor.execute(sql)
    conexion.commit()
    print("Tabla 'servidores' comprobada/creada correctamente")
finally:
    conexion.close()