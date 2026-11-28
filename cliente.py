# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva,Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase Cliente


class Cliente:
    def __init__(self, id_cliente: str, cedula: str, nombre: str, email: str,
                 telefono: str, dias_estadia: int):
        if len(cedula) != 10 or not cedula.isdigit():
            raise ValueError("La cédula debe tener 10 dígitos.")
        self.__cedula = cedula
        self.nombre = nombre    # usa el setter
        self.email = email      # usa el setter
        if not id_cliente.strip():
            raise ValueError("El ID del cliente no puede estar vacío.")
        self.__id_cliente = id_cliente.strip()
        self.telefono = telefono
        self.dias_estadia = dias_estadia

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
    def email(self) -> str:
        return self.__email

    @email.setter
    def email(self, valor: str):
        if "@" not in valor:
            raise ValueError("El email no es válido.")
        self.__email = valor

    @property
    def id_cliente(self) -> str:
        return self.__id_cliente

    @property
    def telefono(self) -> str:
        return self.__telefono

    @telefono.setter
    def telefono(self, valor: str):
        if not valor.isdigit() or not 7 <= len(valor) <= 15:
            raise ValueError("El teléfono debe tener entre 7 y 15 dígitos.")
        self.__telefono = valor

    @property
    def dias_estadia(self) -> int:
        return self.__dias_estadia

    @dias_estadia.setter
    def dias_estadia(self, valor: int):
        if valor <= 0:
            raise ValueError("Los días de estadía deben ser mayores a cero.")
        self.__dias_estadia = valor

    @property
    def metodo_pago(self) -> str:
        return "Efectivo"

    def rol(self) -> str:
        return "Cliente"

    def __str__(self) -> str:
        return (f"{self.rol()}: {self.nombre} - Cédula: {self.cedula} - Email: {self.email}"
                f" - ID: {self.id_cliente} - Teléfono: {self.telefono}"
                f" - Días de estadía: {self.dias_estadia} - Pago: {self.metodo_pago}")