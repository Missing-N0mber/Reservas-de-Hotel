# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva, Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase base Habitacion


class Habitacion:
    def __init__(self, numero: int, tarifa: float):
        if numero <= 0:
            raise ValueError("El número de habitación debe ser mayor a cero.")
        self.__numero = numero
        self.tarifa = tarifa

    @property
    def numero(self) -> int:
        return self.__numero

    @property
    def tarifa(self) -> float:
        return self.__tarifa

    @tarifa.setter
    def tarifa(self, valor: float):
        if valor <= 0:
            raise ValueError("La tarifa debe ser mayor a cero.")
        self.__tarifa = valor

    def tipo(self) -> str:
        return "Habitación"
        
    def calcular_costo(self, noches: int) -> float:
        if noches <= 0:
            raise ValueError("Las noches deben ser mayores a cero.")
        return self.tarifa * noches

    def __str__(self) -> str:
        return (f"{self.tipo()} N° {self.numero} - Tarifa: ${self.tarifa:.2f} por noche"
                f" - Servicios: {', '.join(self.servicios())}")
