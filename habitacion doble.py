# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva, Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase HabitacionDoble

from habitacion import Habitacion


class HabitacionDoble(Habitacion):

    def __init__(self, numero: int, tarifa: float = 55.00):
        super().__init__(numero, tarifa)

    def tipo(self) -> str:
        return "Habitación Doble"

    def calcular_costo(self, noches: int) -> float:
        return super().calcular_costo(noches) 