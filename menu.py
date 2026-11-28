# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva, Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Menú para registrar habitaciones, personas y reservas

from datetime import date

from cliente import Cliente
from empleado import Recepcionista, Camarero
from habitacion_doble import HabitacionDoble
from habitacion_individual import HabitacionIndividual
from hotel import Hotel
from suite import Suite


def registrar_habitacion(hotel):
    tipos = {"1": HabitacionIndividual, "2": HabitacionDoble, "3": Suite}
    opcion = input("Tipo (1. Individual, 2. Doble, 3. Suite): ")
    if opcion not in tipos:
        raise ValueError("Tipo de habitación no válido.")
    numero = int(input("Número de habitación: "))
    tarifa = input("Tarifa por noche (Enter = tarifa del tipo): ")
    if tarifa:
        habitacion = tipos[opcion](numero, float(tarifa))
    else:
        habitacion = tipos[opcion](numero)
    hotel.registrar_habitacion(habitacion)
    print("Registrada:", habitacion)


def pedir_datos_persona():
    cedula = input("Cédula (10 dígitos): ")
    nombre = input("Nombre: ")
    email = input("Email: ")
    return cedula, nombre, email


def registrar_cliente(hotel):
    id_cliente = input("ID del cliente: ")
    cedula, nombre, email = pedir_datos_persona()
    telefono = input("Teléfono: ")
    dias = int(input("Días de estadía: "))
    cliente = Cliente(id_cliente, cedula, nombre, email, telefono, dias)
    hotel.registrar_cliente(cliente)
    print("Registrado:", cliente)


def registrar_empleado(hotel):
    tipos = {"1": Recepcionista, "2": Camarero}
    opcion = input("Cargo (1. Recepcionista, 2. Camarero): ")
    if opcion not in tipos:
        raise ValueError("Cargo no válido.")
    cedula, nombre, email = pedir_datos_persona()
    sueldo = float(input("Sueldo: "))
    empleado = tipos[opcion](cedula, nombre, email, sueldo)
    hotel.registrar_empleado(empleado)
    print("Registrado:", empleado)


def crear_reserva(hotel):
    cliente = input("Cédula del cliente: ")
    empleado = input("Cédula del empleado: ")
    numero = int(input("Número de habitación: "))
    ingreso = date.fromisoformat(input("Fecha de ingreso (AAAA-MM-DD): "))
    print(hotel.reservar(cliente, empleado, numero, ingreso))


def mostrar_todo(hotel):
    elementos = hotel.habitaciones + hotel.clientes + hotel.empleados + hotel.reservas
    if not elementos:
        print("No hay registros.")
    for elemento in elementos:
        print(elemento)


def cancelar_reserva(hotel):
    reserva = hotel.buscar_reserva(input("Código de reserva: ").upper())
    reserva.cancelar()
    print(reserva)


def finalizar_reserva(hotel):
    reserva = hotel.buscar_reserva(input("Código de reserva: ").upper())
    reserva.finalizar()
    print(reserva)


if __name__ == "__main__":
    hotel = Hotel("Hotel Pacífico")
    acciones = {
        "1": registrar_habitacion,
        "2": registrar_cliente,
        "3": registrar_empleado,
        "4": crear_reserva,
        "5": mostrar_todo,
        "6": cancelar_reserva,
        "7": finalizar_reserva,
    }

    while True:
        print("\n" + " RESERVAS DE HOTEL ".center(40, "*"))
        print("1. Registrar habitación\n2. Registrar cliente\n3. Registrar empleado")
        print("4. Crear reserva\n5. Mostrar registros\n6. Cancelar reserva")
        print("7. Finalizar reserva\n0. Salir")
        opcion = input("Opción: ")
        if opcion == "0":
            break
        if opcion not in acciones:
            print("Opción no válida.")
            continue
        try:
            acciones[opcion](hotel)
        except ValueError as e:
            print(f"Error: {e}")
