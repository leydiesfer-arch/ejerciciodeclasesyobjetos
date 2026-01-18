class EquipoDeComputo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

    def mostrar_informacion(self):
        print(f"Marca: {self.marca}, Modelo: {self.modelo}")


class Computadora(EquipoDeComputo):
    def __init__(self, marca, modelo, ram):
        super().__init__(marca, modelo)
        self.__ram = ram

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"RAM: {self.__ram} GB")

    def get_ram(self):
        return self.__ram


class Laptop(Computadora):
    def __init__(self, marca, modelo, ram, almacenamiento, bateria):
        super().__init__(marca, modelo, ram)
        self.almacenamiento = almacenamiento
        self.bateria = bateria

    def mostrar_informacion(self):
        super().mostrar_informacion()
        print(f"Almacenamiento: {self.almacenamiento} GB")
        print(f"Bateria: {self.bateria} horas")


mi_computadora = Computadora("HP", "Omen", 16)
mi_computadora.mostrar_informacion()

mi_laptop = Laptop("Dell", "Inspirion", 8, 256, 10)
mi_laptop.mostrar_informacion()
