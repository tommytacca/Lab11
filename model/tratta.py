from dataclasses import dataclass
from datetime import date


@dataclass
class Tratta:
    id_tratta : int
    id_stazione2 : int
    id_stazione1 : int
    distanza : float
    tipo: str
    durata: date
    anno : int

    def __str__(self):
        return f"Tratta: {self.id_tratta} - {self.tipo} - {self.id_stazione1} - {self.id_stazione2}"

    def __hash__(self):
        return hash(self.id_tratta)