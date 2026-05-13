from modelos.servicio import Servicio


class AsesoriaEspecializada(Servicio):
    def __init__(self, id_servicio, nombre, precio_base, horas):
        super().__init__(id_servicio, nombre, precio_base)
        self.horas = horas

    def calcular_costo(self, impuesto=0, descuento=0):
        total = self.precio_base * self.horas
        total += total * impuesto
        total -= descuento
        return total

    def descripcion(self):
        return f"Asesoría especializada por {self.horas} horas"
