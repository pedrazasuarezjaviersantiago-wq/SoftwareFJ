from abc import ABC, abstractmethod
from modelos.entidad import Entidad


class Servicio(Entidad, ABC):
    def __init__(self, id_servicio, nombre, precio_base):
        super().__init__(id_servicio, nombre)
        self.precio_base = precio_base

    @abstractmethod
    def calcular_costo(self, impuesto=0, descuento=0):
        pass

    @abstractmethod
    def descripcion(self):
        pass
