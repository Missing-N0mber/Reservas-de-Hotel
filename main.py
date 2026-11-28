# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva, Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Programa de demostración

from datetime import date

from cliente import Cliente
from empleado import Recepcionista, Camarero
from habitacion_doble import HabitacionDoble
from habitacion_individual import HabitacionIndividual
from hotel import Hotel
from suite import Suite

if __name__ == "__main__":
    print(" RESERVAS DE HOTEL ".center(60, "*"))
    hotel = Hotel("Hotel Pacífico")

    hotel.registrar_habitacion(HabitacionIndividual(numero=101))
    hotel.registrar_habitacion(HabitacionDoble(numero=201))
    hotel.registrar_habitacion(Suite(numero=301))

    cliente1 = Cliente("C001", "0928374651", "Liam Castillo", "liam.castillo@email.com",
                       "0991234567", dias_estadia=3)
    cliente2 = Cliente("C002", "0948236500", "Javier Mero", "mero.javier@email.com",
                       "0987654321", dias_estadia=2)
    hotel.registrar_cliente(cliente1)
    hotel.registrar_cliente(cliente2)

    recepcionista = Recepcionista("0911111111", "Ana Vera", "ana.vera@email.com", 500)
    camarero = Camarero("0922222222", "Luis Paz", "luis.paz@email.com", 482, propinas=35)
    hotel.registrar_empleado(recepcionista)
    hotel.registrar_empleado(camarero)

    print("\n--- HABITACIONES ---")
    for habitacion in hotel.habitaciones:
        print(habitacion)

    print("\n--- PERSONAS ---")
    for persona in hotel.clientes + hotel.empleados:
        print(persona)    # polimorfismo: cada una muestra su rol

    print("\n--- COSTO DE 3 NOCHES SEGÚN EL TIPO ---")
    for habitacion in hotel.habitaciones:
        print(f"{habitacion.tipo()}: ${habitacion.calcular_costo(3):.2f}")

    print("\n--- RESERVAS ---")
    reserva1 = hotel.reservar(cliente1.cedula, recepcionista.cedula, 301,
                              date(2026, 12, 12))
    reserva2 = hotel.reservar(cliente2.cedula, recepcionista.cedula, 201,
                              date(2026, 12, 20))
    print(reserva1)
    print(reserva2)

    print("\n--- PRUEBA DE VALIDACIONES ---")
    try:
        hotel.reservar(cliente2.cedula, recepcionista.cedula, 301,
                       date(2026, 12, 13))
    except ValueError as e:
        print(f"Reserva cruzada -> ValueError: {e}")
    try:
        hotel.habitaciones[0].tarifa = -10
    except ValueError as e:
        print(f"Tarifa negativa -> ValueError: {e}")

    print("\n--- FINALIZAR Y CANCELAR ---")
    reserva1.finalizar()
    reserva2.cancelar()
    print(reserva1)
    print(reserva2)

    print("\n--- ESTADO FINAL ---")
    for elemento in hotel.reservas + hotel.clientes:
        print(elemento)
