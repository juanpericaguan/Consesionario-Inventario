# 🏎️ Concesionario - Sistema de Gestión de Vehículos

Este proyecto es un sistema de gestión para un concesionario de autos, desarrollado en **Python** con **SQLite3** como base de datos.  
Permite administrar marcas y vehículos, guardarlos en una base de datos y realizar búsquedas fácilmente.

---

## 📌 Características

- 📂 Persistencia de datos con **SQLite3**.  
- 🏷️ Gestión de **marcas** (alta y consulta).  
- 🚗 Gestión de **vehículos** (alta y consulta).  
- 🔍 Búsqueda de autos con JOIN entre tablas.  
- 🖥️ Interfaz por consola clara y sencilla.  

---

## 📂 Estructura del proyecto

concesionario/
│── db.py # Conexión y creación de tablas (marcas y vehículos)
│── gestor.py # Funciones de gestión (guardar y obtener autos)
│── main.py # Menú principal y ejecución del programa
│── README.md # Documentación del proyecto
│── inventario.db # Base de datos SQLite (se genera automáticamente)

---

## ⚙️ Instalación y uso

1. Clonar el repositorio:
   ```bash
   git clone https://github.com/juanpericaguan/concesionario.git
   cd concesionario

2. Ejecutar el programa:

python main.py


🛠️ Tecnologías utilizadas

- Python 3

- SQLite3

🚀 Mejoras futuras

- Agregar interfaz gráfica con Tkinter.

- Implementar filtrado avanzado de autos (por rango de precios, año, marca).

- Exportar datos a CSV/Excel.

👨‍💻 Autor

 -Desarrollado por Juan Pericaguan ✨