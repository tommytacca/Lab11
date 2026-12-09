from dataclasses import dataclass


@dataclass
class Stazione:
    id : int
    nome : str
    localita : str
    altitudine : int
    binari : int
    attiva : int

    def __str__(self):
        return f"Stazione: {self.id} - {self.nome}"

    def __hash__(self):
        return hash(self.id)