# Integrantes del grupo: Amanda Nicole Bonilla Loor, Anahi Odalys Genin Calva, Ronaldo Lionel Marin Herrera, Jordi José Tumbaco Orrala
# Reservas de Hotel - Clase HabitacionIndividual

from habitacion import Habitacion


class HabitacionIndividual(Habitacion):
    def __init__(self, numero: int, tarifa: float = 35.00):
        super().__init__(numero, tarifa)

    def tipo(self) -> str:
        return "Habitación Individual"