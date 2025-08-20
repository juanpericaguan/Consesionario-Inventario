"""
Consigna:
Crear una clase Empleado con:

Nombre

Edad

Salario

Un método mostrar_info() que imprima todos los datos del empleado.

Un método aumentar_salario(porcentaje) que incremente el salario en base a un porcentaje recibido.

Crea dos o tres objetos Empleado y prueba:

Mostrar sus datos

Aplicar un aumento de salario

Mostrar los datos actualizados

Bonus opcional:
Agrega un método que clasifique al empleado en:

Junior: si tiene menos de 25 años

Semi-Senior: entre 25 y 40

Senior: más de 40 años
"""

"""class Empleado:
    def __init__(self, nombre: str, edad: int, salario: float):
        self.nombre = nombre
        self.edad = edad
        self.salario = salario

    def mostrar_info(self):
        print(f"Se trata de una persona llamada {self.nombre}, con {self.edad} años de edad y un salario de ${self.salario} pesos.")
    
    def aumentar_salario(self, porcentaje):

        if porcentaje < 0:
            print("El porcentaje de aumento no puede ser negativo.")
            return
        aumento = self.salario * (porcentaje / 100)
        self.salario += aumento
        print(f"Salario aumentado en {porcentaje:.1f}%. Nuevo salario: ${self.salario:.2f}")
        

    def clasificar_empleado(self):
        if self.edad < 25:
            return "Junior"
        elif 25 <= self.edad < 40:
            return "Semi-Senior"
        else:
            return "Senior"
    

persona1 = Empleado("Manuel", 25, 10000)
persona2 = Empleado("Miranda", 21, 30000)
persona3 = Empleado("Raul", 35, 15000)

persona2.mostrar_info()
categoria = persona2.clasificar_empleado()
print(f"El empleado {persona2.nombre} es {categoria}")
persona2.aumentar_salario(20)
persona2.mostrar_info()
"""

# class Animal:
#     def __init__(self, nombre: str):
#         self.nombre = nombre

#     def presentarse(self):
#         print(f"Hola, soy un animal y me llamo {self.nombre}")

# class Perro(Animal):
#     def __init__(self, nombre):
#         super().__init__(nombre)

#     def ladrar(self):
#         print("¡Guau guau!")

# firulais = Perro("firulais")

# firulais.presentarse()
# firulais.ladrar()

"""class Empleado:
    def __init__(self, nombre: str, salario: float):
        self.nombre = nombre
        self.salario = salario

    def mostrar_info(self):
        print(f"Empleado: {self.nombre}, Salario: {self.salario:.2f}")

class Gerente(Empleado):
    def __init__(self, nombre, salario, departamento):
        super().__init__(nombre, salario)
        self.departamento = departamento

    def mostrar_info(self):
        print(f"Gerente: {self.nombre}, Departamento: {self.departamento}, Salario: {self.salario:.2f}")

persona1 = Empleado("Fernando", 5000)
persona2 = Gerente("Miguel", 25000, "Departamento de Sistemas")

persona1.mostrar_info()
persona2.mostrar_info()
"""

# class Usuario:
#     def __init__(self, nombre: str, mail: str):
#         self.nombre = nombre
#         self.mail = mail

#     def presentarse(self):
#         print(f"Hola, soy {self.nombre}. Puedes contactarme en {self.mail}")


# class Administrador(Usuario):
#     def __init__(self, nombre, mail, nivel_acceso):
#         super().__init__(nombre, mail)
#         self.nivel_acceso = nivel_acceso

#     def presentarse(self):
#         print(f"Soy el administrador {self.nombre} con acceso nivel {self.nivel_acceso}")

#     def verificar_acceso(self, requerido: int):
#         if requerido < self.nivel_acceso:
#             print("Acceso denegado")
#             return False
#         else:
#             print("Acceso Permitido.")
#             return True
        
# persona1 = Usuario("Julian", "julian11@gmail.com")
# persona2 = Administrador("Pedro", "pedroramirez@gmail.com", 3)

# persona1.presentarse()
# persona2.presentarse()

# persona2.verificar_acceso(3)

"""personas = []

class Usuario:
    def __init__(self, nombre: str, mail: str):
        self.nombre = nombre
        self.mail = mail

    def presentarse(self):
        print(f"Hola, soy {self.nombre}. Puedes contactarme en {self.mail}")

    def __str__(self):
        return f"Usuario: {self.nombre} ({self.mail})"
    
    def __eq__(self, other):
        return self.mail == other.mail


class Administrador(Usuario):
    def __init__(self, nombre, mail, nivel_acceso: int):
        super().__init__(nombre, mail)
        self.nivel_acceso = nivel_acceso

    def presentarse(self):
        print(f"Soy el Administrador {self.nombre} con acceso nivel {self.nivel_acceso}")

    def verificar_acceso(self, requerido):
        if self.nivel_acceso < requerido:
            print("Acceso denegado")
            return False

        else:
            print("Acceso permitido")
            return True
        
class Moderador(Usuario):
    def __init__(self, nombre, mail, seccion_moderada: str):
        super().__init__(nombre, mail)
        self.seccion_moderada = seccion_moderada

    def presentarse(self):
        print(f"Soy moderador {self.nombre} responsable de la sección de {self.seccion_moderada}")


individuo1 = Usuario("Laura", "laura@email.com")
individuo2 = Administrador("Pedro", "pedrog@email.com", 3)
individuo3 = Moderador("Carla", "carlam@email.com", "Noticias")
individuo4 = Usuario("Laurita", "laura@email.com")

personas.append(individuo1)
personas.append(individuo2)
personas.append(individuo3)
personas.append(individuo4)

for persona in personas:
    print(persona)
    persona.presentarse()
    
    if isinstance(persona, Administrador):
        persona.verificar_acceso(2)
        print()
    elif isinstance(persona, Moderador):
        print(f"Modera la sección: {persona.seccion_moderada}")
    print("-" *40)"""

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
