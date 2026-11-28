# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva, Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase Hotel

from datetime import date, timedelta

from reserva import Reserva


class Hotel:
    def __init__(self, nombre: str):
        self.nombre = nombre
        self.__habitaciones = {}    
        self.__clientes = {}        
        self.__empleados = {}     
        self.__reservas = {}        

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not valor.strip():
            raise ValueError("El nombre del hotel no puede estar vacío.")
        self.__nombre = valor

    # Se devuelven copias en forma de lista para proteger los datos
    @property
    def habitaciones(self) -> list:
        return list(self.__habitaciones.values())

    @property
    def clientes(self) -> list:
        return list(self.__clientes.values())

    @property
    def empleados(self) -> list:
        return list(self.__empleados.values())

    @property
    def reservas(self) -> list:
        return list(self.__reservas.values())

    def registrar_habitacion(self, habitacion):
        if habitacion.numero in self.__habitaciones:
            raise ValueError("Ya existe una habitación con ese número.")
        self.__habitaciones[habitacion.numero] = habitacion

    def registrar_cliente(self, cliente):
        if cliente.cedula in self.__clientes:
            raise ValueError("El cliente ya está registrado.")
        for registrado in self.clientes:
            if registrado.id_cliente == cliente.id_cliente:
                raise ValueError("Ya existe un cliente con ese ID.")
        self.__clientes[cliente.cedula] = cliente

    def registrar_empleado(self, empleado):
        if empleado.cedula in self.__empleados:
            raise ValueError("El empleado ya está registrado.")
        self.__empleados[empleado.cedula] = empleado

    def reservar(self, cedula_cliente: str, cedula_empleado: str, numero: int,
                 fecha_ingreso: date) -> Reserva:
        if cedula_cliente not in self.__clientes:
            raise ValueError("Cliente no registrado.")
        if cedula_empleado not in self.__empleados:
            raise ValueError("Empleado no registrado.")
        if numero not in self.__habitaciones:
            raise ValueError("Habitación no registrada.")
        dias = self.__clientes[cedula_cliente].dias_estadia
        fecha_salida = fecha_ingreso + timedelta(days=dias)
        for reserva in self.reservas:
            if reserva.habitacion.numero == numero and reserva.se_cruza(fecha_ingreso,
                                                                        fecha_salida):
                raise ValueError("La habitación ya está reservada en esas fechas.")

        codigo = f"R{len(self.__reservas) + 1:03d}"
        nueva = Reserva(codigo, self.__clientes[cedula_cliente],
                        self.__empleados[cedula_empleado],
                        self.__habitaciones[numero], fecha_ingreso)
        self.__reservas[codigo] = nueva
        return nueva

    def buscar_reserva(self, codigo: str) -> Reserva:
        if codigo not in self.__reservas:
            raise ValueError("No existe una reserva con ese código.")
        return self.__reservas[codigo]
