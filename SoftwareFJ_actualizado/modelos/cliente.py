from modelos.entidad import Entidad
from modelos.excepciones import ClienteInvalidoError


class Cliente(Entidad):
    def __init__(self, id_entidad, nombre, correo, edad):
        super().__init__(id_entidad, nombre)

        self.__correo = None
        self.__edad = None

        self.correo = correo
        self.edad = edad

    @property
    def correo(self):
        return self.__correo

    @correo.setter
    def correo(self, valor):
        if "@" not in valor:
            raise ClienteInvalidoError("Correo inválido")

        self.__correo = valor

    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        if valor <= 0:
            raise ClienteInvalidoError("Edad inválida")

        self.__edad = valor

    def mostrar_datos(self):
        return f"Cliente: {self.nombre} - {self.correo}"
