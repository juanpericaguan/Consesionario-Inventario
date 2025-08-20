import gestor
import db


db.crear_tabla_marcas()
db.crear_tabla_vehiculos()

class Vehiculo:
    def __init__(self, modelo: str, año: int, precio: float):
        
        self.modelo = modelo
        self.año = año
        self.precio = precio

    def __str__(self):
        return f"{self.modelo} ({self.año}) - ${self.precio:.2f}"
    
    def __repr__(self):
        return f"Vehiculo(modelo={repr(self.modelo)}, año={repr(self.año)}, precio={repr(self.precio)})"

    def __eq__(self, other):
        if isinstance(other, Vehiculo):
            return (self.modelo == other.modelo and
                    self.año == other.año)
        return False

class Consesionario:
    def __init__(self, ):
        self.marcas = gestor.obtener_marcas()
        self.vehiculos = {}

    
    def registrar_marcas(self):
        marca = input("Agrega la marca del auto: ").strip()
        
        if any(marca.lower() == m[1].lower() for m in self.marcas):
            print("La marca ya está registrada... Ingrese otra")

        else:
            gestor.agregar_marcas(marca)
            self.marcas = gestor.obtener_marcas()
            print(f"Marca {marca} registrada correctamente.")

    def agregar_autos(self):

        if not self.marcas:
            print("No hay marcas registradas aun... registre una primero.")
            return
        else:
            while True:
        
                modelo = input("Ingresa el modelo(Escriba 'fin' para salir.): ").strip().lower()
                if modelo == "fin":
                    break
                if not modelo:
                    print("No debe haber campos vacios")
                    continue
                try:
                    año = int(input("Ingresa el año del auto: "))
                    precio = float(input("Agrega el precio del auto: "))
                    vehiculo = Vehiculo(modelo, año, precio)

                    print("Marcas registradas actualmente:")
                    for index, (marca_id, marca) in enumerate(self.marcas):
                        print(f"{index + 1}. {marca}")

                    opcion_marca = int(input("Selecciona el número de la marca para asignar al vehículo: ")) - 1
                    if opcion_marca >= 0 and opcion_marca < len(self.marcas):
                        marca_id, marca = self.marcas[opcion_marca]

                        if marca in self.vehiculos and vehiculo in self.vehiculos[marca]:
                            print(f"El vehiculo {modelo.capitalize()} del año {año} ya está ingresado para la marca {marca.capitalize()}.")
                        else:
                            if marca not in self.vehiculos:
                                self.vehiculos[marca] = []

                            self.vehiculos[marca].append(vehiculo)
                            gestor.agregar_auto(marca_id, modelo, año, precio)
                            print(f"El vehiculo {modelo.capitalize()} del año {año} ha sido registrado correctamente en la marca {marca.capitalize()}")


                    else:
                        print("Opción inválida, seleccione otra.")

                except ValueError:
                    print("Los datos deben ser expresados en números.")


    def buscar_auto_modelo(self):
        if not self.vehiculos:
            print("No hay vehículos registrados aún.")
        else:
            modelo_buscado = input("Ingrese el modelo del vehículo que busca: ").strip()
            encontrados = gestor.buscar_auto_por_modelo(modelo_buscado)

            if encontrados:
                print("\nVehículos encontrados:")
                for marca, modelo, año, precio in encontrados:
                    print(f"Marca: {marca.capitalize()} | Modelo: {modelo.capitalize()} | Año: {año} | Precio: {precio}")

            else:
                print("No se encontraron vehículos con este modelo.")

           

    def buscar_auto_por_precio(self):
        if not self.vehiculos:
            print("No hay vehículos registrados aún.")
        else:
            try:
                precio_min = float(input("Indique precio mínimo de busqueda: "))
                precio_max = float(input("Indique el precio máximo de la busqueda: "))
                encontrado = gestor.buscar_autos_por_precio(precio_min, precio_max)

                if encontrado:
                    print("\nVehículos encontrados:")
                    for marca, modelo, año, precio in encontrado:
                        print(f"Marca: {marca.capitalize()} | Modelo: {modelo.capitalize()} | Año: {año} | Precio: {precio}")
                else:
                    print("No se encontraron vehiculos con este rango de precio.")
                        
            except ValueError:
                print("Los valores deben ser expresados en números.")


    def eliminar_auto(self):
        if not self.vehiculos:
            print("No hay vehículos registrados aún. ")
        else:
            modelo_eliminar = input("Ingrese el modelo del auto a eliminar: ").strip().lower()
            try:
                año_eliminar = int(input("Indique el año del modelo: "))
                
                for marca, lista_autos in self.vehiculos.items():
                    for auto in lista_autos:
                        if auto.modelo.lower() == modelo_eliminar and auto.año == año_eliminar:
                            lista_autos.remove(auto)
                            gestor.eliminar_autos(marca, auto.modelo, auto.año)
                            print(f"Vehiculo: {marca.capitalize()} {auto.modelo.capitalize()} ({auto.año}) eliminado con éxito del inventario y de la base de datos.")
                            return
                        
                else:
                    print("No se encontró vehículo en el inventario.")
            except ValueError:
                print("El año debe ser expresado en número.")

    def cargar_desde_bd(self):
        autos = gestor.obtener_autos()
        for marca, modelo, año, precio in autos:
            vehiculo = Vehiculo(modelo, año, precio)
            if marca not in self.vehiculos:
                self.vehiculos[marca] = []
            self.vehiculos[marca].append(vehiculo)

consesionario = Consesionario()
consesionario.cargar_desde_bd()

while True:
    print("\n === INVENTARIO DE VEHICULOS ===")
    print("1- Registrar marcas.")
    print("2- Agregar autos.")
    print("3- Buscar autos por modelo.")
    print("4- Buscar autos por rango de precios.")
    print("5- Eliminar autos.")
    print("6- Mostrar autos.")
    print("7- Salir.")

    opcion = input("Que acción desea realizar?: ").strip()

    match opcion:
        case "1":
            consesionario.registrar_marcas()
            
        case "2":
            consesionario.agregar_autos()

        case "3":
            consesionario.buscar_auto_modelo()

        case "4":
            consesionario.buscar_auto_por_precio()

        case "5":
            consesionario.eliminar_auto()

        case "6":
            gestor.mostrar_autos()

        case "7":
            print("Saliendo del sistema...")
            break

        case _:
            print("Opción inválida. Intente nuevamente.")
