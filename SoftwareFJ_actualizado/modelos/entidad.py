from abc import ABC


class Entidad(ABC):
    def __init__(self, id_entidad, nombre):
        self.id_entidad = id_entidad
        self.nombre = nombre
