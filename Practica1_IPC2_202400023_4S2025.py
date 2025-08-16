import random
import string
from abc import ABC, abstractmethod

class MaterialBiblioteca(ABC):
    def __init__(self, titulo, autor):
        self.__titulo = titulo
        self.__autor = autor
        self.__codigo = self.__generar_codigo() 
        self.__prestado = False 

    def __generar_codigo(self):
        return ''.join(random.choices(string.ascii_uppercase + string.digits, k=8))

    # getters y setters
    def get_titulo(self):
        return self.__titulo

    def set_titulo(self, titulo):
        self.__titulo = titulo

    def get_autor(self):
        return self.__autor

    def set_autor(self, autor):
        self.__autor = autor

    def get_codigo(self):
        return self.__codigo

    def esta_prestado(self):
        return self.__prestado

    # funcion para prestar material
    def prestar(self):
        if not self.__prestado:
            self.__prestado = True
            print(f"{self.__titulo} ha sido prestado.")
        else:
            print(f"{self.__titulo} ya está prestado.")

    # funcion para devolver material
    def devolver(self):
        if self.__prestado:
            self.__prestado = False
            print(f"{self.__titulo} ha sido devuelto.")
        else:
            print(f"{self.__titulo} no estaba prestado.")

    @abstractmethod
    def mostrar_informacion(self):
        pass

class LibroFisico(MaterialBiblioteca):
    def __init__(self, titulo, autor, numero_ejemplar):
        super().__init__(titulo, autor)
        self.__numero_ejemplar = numero_ejemplar
        self.__dias_prestamo = 7 

    def get_numero_ejemplar(self):
        return self.__numero_ejemplar

    def mostrar_informacion(self):
        print(f"[Libro Físico] {self.get_titulo()} - Autor: {self.get_autor()} - "
              f"Código: {self.get_codigo()} - Ejemplar: {self.__numero_ejemplar} - "
              f"Días máximo de préstamo: {self.__dias_prestamo}")


class LibroDigital(MaterialBiblioteca):
    def __init__(self, titulo, autor, tamano_mb):
        super().__init__(titulo, autor)
        self.__tamano_mb = tamano_mb 
        self.__dias_prestamo = 3 

    def get_tamano_mb(self):
        return self.__tamano_mb

    def mostrar_informacion(self):
        print(f"[Libro Digital] {self.get_titulo()} - Autor: {self.get_autor()} - "
              f"Código: {self.get_codigo()} - Tamaño: {self.__tamano_mb} MB - "
              f"Días máximo de préstamo: {self.__dias_prestamo}")


def menu():
    biblioteca = [] # Aqui se guarda todo lo que se registra

    while True:
        print("\n================Sistema de Biblioteca================")
        print("1. Registrar Libro Físico")
        print("2. Registrar Libro Digital")
        print("3. Prestar Material")
        print("4. Devolver Material")
        print("5. Mostrar Materiales")
        print("6. Salir")
        print("=====================================================")
        opcion = input("Seleccione una opción: ")
        print("=====================================================")

        if opcion == "1":
            # registro de libro fisico
            titulo = input("Título: ")
            autor = input("Autor: ")
            ejemplar = input("Número de ejemplar: ")
            libro = LibroFisico(titulo, autor, ejemplar)
            biblioteca.append(libro)
            print("=====================================================")
            print("Libro Físico registrado.")

        elif opcion == "2":
            # registro de libro digital
            titulo = input("Título: ")
            autor = input("Autor: ")
            tamano = input("Tamaño del archivo (MB): ")
            libro = LibroDigital(titulo, autor, tamano)
            biblioteca.append(libro)
            print("=====================================================")
            print("Libro Digital registrado.")

        elif opcion == "3":
            # prestar un material buscando por codigo
            codigo = input("Ingrese el código del material a prestar: ")
            print("=====================================================")
            encontrado = False
            for material in biblioteca:
                if material.get_codigo() == codigo:
                    material.prestar()
                    encontrado = True
                    break
            if not encontrado:
                print("Material no encontrado.")

        elif opcion == "4":
            # devolver un material buscando por codigo
            codigo = input("Ingrese el código del material a devolver: ")
            print("=====================================================")
            encontrado = False
            for material in biblioteca:
                if material.get_codigo() == codigo:
                    material.devolver()
                    encontrado = True
                    break
            if not encontrado:
                print("Material no encontrado.")

        elif opcion == "5":
            # mostrar todos los materiales registrados
            if biblioteca:
                for material in biblioteca:
                    material.mostrar_informacion()
            else:
                print("No hay materiales registrados.")

        elif opcion == "6":
            # salir del sistema
            print("Gracias por su visita, vuelva pronto.")
            break
        else:
            print("Opcion invalida.")

# ejecutar programa
if __name__ == "__main__":
    menu()
