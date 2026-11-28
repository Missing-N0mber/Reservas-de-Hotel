# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva,Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase Empleado, Recepcionista


class Empleado:
    def __init__(self, nombre: str, sueldo: float):
        if len(cedula) != 10 or not cedula.isdigit():
            raise ValueError("La cédula debe tener 10 dígitos.")
        self.__cedula = cedula
        self.nombre = nombre   
        self.sueldo = sueldo

    @property
    def cedula(self) -> str:
        return self.__cedula

    @property
    def nombre(self) -> str:
        return self.__nombre

    @nombre.setter
    def nombre(self, valor: str):
        if not valor.strip():
            raise ValueError("El nombre no puede estar vacío.")
        self.__nombre = valor.strip()

    @property
    def sueldo(self) -> float:
        return self.__sueldo

    @sueldo.setter
    def sueldo(self, valor: float):
        if valor <= 0:
            raise ValueError("El sueldo debe ser mayor a cero.")
        self.__sueldo = valor

    def calcular_pago(self) -> float:
        return self.sueldo

    def rol(self) -> str:
        return "Empleado"

    def __str__(self) -> str:
        return (f"{self.rol()}: {self.nombre} - Cédula: {self.cedula} - Email: {self.email}"
                f" - Pago mensual: ${self.calcular_pago():.2f}")


class Recepcionista(Empleado):
    bono: float = 40.00

    def calcular_pago(self) -> float:
        return self.sueldo + Recepcionista.bono

    def rol(self) -> str:
        return "Recepcionista"