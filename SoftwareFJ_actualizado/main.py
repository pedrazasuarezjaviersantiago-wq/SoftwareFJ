from modelos.cliente import Cliente
from modelos.sala import ReservaSala
from modelos.equipo import AlquilerEquipo
from modelos.asesoria import AsesoriaEspecializada
from modelos.reserva import Reserva
from modelos.excepciones import ClienteInvalidoError, ReservaError
from utils.logger import registrar_log


print("===== SOFTWARE FJ =====")

clientes = []
reservas = []


# CLIENTE VÁLIDO
try:
    cliente1 = Cliente(1, "Javier", "javier@gmail.com", 19)
    clientes.append(cliente1)
    registrar_log("Cliente registrado correctamente")

except ClienteInvalidoError as e:
    registrar_log(f"ERROR: {e}")


# CLIENTE INVÁLIDO
try:
    cliente2 = Cliente(2, "Pedro", "correo_malo", -5)
    clientes.append(cliente2)

except ClienteInvalidoError as e:
    registrar_log(f"ERROR CLIENTE: {e}")


# SERVICIOS
sala = ReservaSala(1, "Sala Premium", 50000, 3)
equipo = AlquilerEquipo(2, "Portátil", 40000, 2)
asesoria = AsesoriaEspecializada(3, "Python", 80000, 4)


# RESERVA EXITOSA
try:
    reserva1 = Reserva(cliente1, sala, 3)
    reserva1.confirmar()
    reservas.append(reserva1)

    print(reserva1.mostrar_reserva())

    registrar_log("Reserva confirmada correctamente")

except ReservaError as e:
    registrar_log(f"ERROR RESERVA: {e}")


# RESERVA FALLIDA
try:
    reserva2 = Reserva(cliente1, equipo, -1)
    reserva2.confirmar()

except ReservaError as e:
    registrar_log(f"ERROR RESERVA FALLIDA: {e}")


# POLIMORFISMO
servicios = [sala, equipo, asesoria]

for servicio in servicios:
    print(servicio.descripcion())
    print(f"Costo: {servicio.calcular_costo(0.19, 5000)}")


print("\nSistema ejecutado correctamente")

input("\nPresiona Enter para salir...")
