from modelos.servicio import Servicio


class AlquilerEquipo(Servicio):
    def __init__(self, id_servicio, nombre, precio_base, dias):
        super().__init__(id_servicio, nombre, precio_base)
        self.dias = dias

    def calcular_costo(self, impuesto=0, descuento=0):
        total = self.precio_base * self.dias
        total += total * impuesto
        total -= descuento
        return total

    def descripcion(self):
        return f"Alquiler de equipo por {self.dias} días"
