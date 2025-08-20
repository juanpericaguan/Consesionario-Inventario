import db

def agregar_auto(marca_id, modelo, año, precio):
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        INSERT INTO vehiculos (marca_id, modelo, año, precio)
        VALUES (?, ?, ?, ?)""", (marca_id, modelo, año, precio))
    conexion.commit()
    conexion.close()


def obtener_autos():
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT m.nombre, v.modelo, v.año, v.precio 
        FROM vehiculos v
        JOIN marcas m ON v.marca_id = m.id
    """)
    autos = cursor.fetchall()
    conexion.close()
    return autos


def mostrar_autos():
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT m.nombre, v.modelo, v.año, v.precio 
        FROM vehiculos v
        JOIN marcas m ON v.marca_id = m.id
    """)
    autos = cursor.fetchall()
    if autos:
        for marca, modelo, año, precio in autos:
            print(f"Auto: {marca.capitalize()} {modelo.capitalize()} ({año}), Precio: ${precio}")
    conexion.close()


def buscar_auto_por_modelo(modelo):
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT m.nombre, v.modelo, v.año, v.precio 
        FROM vehiculos v
        JOIN marcas m ON v.marca_id = m.id
        WHERE v.modelo LIKE ?
    """, (f"%{modelo}%",))
    resultados = cursor.fetchall()
    conexion.close()
    return resultados

def buscar_autos_por_precio(precio_min, precio_max):
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        SELECT m.nombre, v.modelo, v.año, v.precio 
        FROM vehiculos v
        JOIN marcas m ON v.marca_id = m.id
        WHERE v.precio BETWEEN ? AND ?
    """, (precio_min, precio_max))
    
    resultados = cursor.fetchall()
    conexion.close()
    return resultados

def eliminar_autos(marca_nombre, modelo, año):
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("""
        DELETE FROM vehiculos
        WHERE modelo = ? AND año = ? AND marca_id = (
            SELECT id FROM marcas WHERE nombre = ? 
        )
    """, (modelo, año, marca_nombre))
    conexion.commit()
    conexion.close()


def agregar_marcas(nombre):
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("INSERT OR IGNORE INTO marcas (nombre) VALUES (?)", (nombre,))
    conexion.commit()
    conexion.close()


def obtener_marcas():
    conexion = db.conectar()
    cursor = conexion.cursor()
    cursor.execute("SELECT id, nombre FROM marcas")
    marcas = cursor.fetchall()
    conexion.close()
    return marcas