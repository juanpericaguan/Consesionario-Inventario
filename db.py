import sqlite3

DB_NAME = "inventario.db"

def conectar():
    conexion = sqlite3.connect(DB_NAME)
    conexion.execute("PRAGMA foreign_keys = ON;")
    return conexion

def crear_tabla_marcas():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS marcas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT UNIQUE NOT NULL
        )
    """)
    conexion.commit()
    conexion.close()


def crear_tabla_vehiculos():
    conexion = conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS vehiculos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            marca_id INTEGER NOT NULL,
            modelo TEXT NOT NULL,
            año INTEGER NOT NULL,
            precio REAL NOT NULL,
            FOREIGN KEY (marca_id) REFERENCES marcas (id)
        )
    """)

    conexion.commit()
    conexion.close()

