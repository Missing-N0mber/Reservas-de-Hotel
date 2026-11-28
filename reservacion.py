# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva,Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase Reserva

from datetime import date


class Reserva:
    def __init__(self, codigo: str, cliente, empleado, habitacion,
                 fecha_ingreso: date, fecha_salida: date):
        if fecha_salida <= fecha_ingreso:
            raise ValueError("La fecha de salida debe ser posterior a la de ingreso.")
        self.__codigo = codigo
        self.__cliente = cliente
        self.__empleado = empleado
        self.__habitacion = habitacion
        self.__fecha_ingreso = fecha_ingreso
        self.__fecha_salida = fecha_salida
        self.estado = "Activa"

    @property
    def codigo(self) -> str:
        return self.__codigo

    @property
    def cliente(self):
        return self.__cliente

    @property
    def habitacion(self):
        return self.__habitacion

    @property
    def estado(self) -> str:
        return self.__estado

    @estado.setter
    def estado(self, valor: str):
        if valor not in ("Activa", "Cancelada", "Finalizada"):
            raise ValueError("Estado de reserva no válido.")
        self.__estado = valor

    @property
    def noches(self) -> int:
        return (self.__fecha_salida - self.__fecha_ingreso).days

    @property
    def total(self) -> float:
        return self.habitacion.calcular_costo(self.noches)

    def se_cruza(self, ingreso: date, salida: date) -> bool:
        return (self.estado == "Activa"
                and ingreso < self.__fecha_salida
                and salida > self.__fecha_ingreso)

    def cancelar(self):
        if self.estado != "Activa":
            raise ValueError("Solo se puede cancelar una reserva activa.")
        self.estado = "Cancelada"

    def finalizar(self) -> int:
        if self.estado != "Activa":
            raise ValueError("Solo se puede finalizar una reserva activa.")
        self.estado = "Finalizada"
        return self.cliente.acumular(self.total)

    def __str__(self) -> str:
        return (f"Reserva {self.codigo} [{self.estado}] - Cliente: {self.cliente.nombre}"
                f" - {self.habitacion.tipo()} N° {self.habitacion.numero}"
                f" - Del {self.__fecha_ingreso} al {self.__fecha_salida}"
                f" ({self.noches} noches) - Total: ${self.total:.2f}"
                f" - Atendido por: {self.__empleado.nombre}")