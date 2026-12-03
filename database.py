"""
Gestión de la conexión y de la estructura de la base de datos SQLite.

La base se guarda en el archivo local inventario.db.
"""

import sqlite3

from colores import VERDE, ROJO, RESET

NOMBRE_BD = "inventario.db"


def crear_tabla():
    """
    Crea la tabla 'productos' si todavía no existe.

    Las restricciones NOT NULL y CHECK refuerzan desde SQLite las mismas
    validaciones que luego se realizan en Python.
    """
    conexion = None

    try:
        # Si el archivo no existe, sqlite3 lo crea automáticamente.
        conexion = sqlite3.connect(NOMBRE_BD)
        cursor = conexion.cursor()

        cursor.execute("""
            CREATE TABLE IF NOT EXISTS productos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT,
                cantidad INTEGER NOT NULL CHECK (cantidad >= 0),
                precio REAL NOT NULL CHECK (precio >= 0),
                categoria TEXT
            )
        """)

        conexion.commit()
        print(VERDE + "[ÉXITO] Base de datos y tabla 'productos' listas." + RESET)

    except sqlite3.Error as e:
        print(ROJO + f"[ERROR] No se pudo crear la tabla 'productos': {e}" + RESET)

    finally:
        # Se cierra la conexión siempre, haya error o no.
        if conexion is not None:
            conexion.close()
