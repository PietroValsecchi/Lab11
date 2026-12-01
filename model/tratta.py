from dataclasses import dataclass
from model.stazione import Stazione
import datetime


@dataclass
class Tratta:
    id: int
    id_stazione1: Stazione
    id_stazione2: Stazione
    distanza : int
    tipo : str
    durata : datetime.datetime
    anno : int

    def __str__(self):
        return f"{self.id_stazione1.nome} - {self.id_stazione2.nome}"

    def __eq__(self, other):
        return self.id == other.id
