from abc import ABC, abstractmethod
from composant_ventes import ComposantVentes


class Composite(ABC, ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._enfants : list[ComposantVentes] = []

    @abstractmethod
    def ajouter(self, enfant: ComposantVentes) -> None:
        self._enfants.append(enfant)

    @abstractmethod
    def nombre_transactions(self, ventes: list) -> int:
        return sum(enfant.nombre_transactions(ventes) for enfant in self._enfants)

    @abstractmethod
    def ventes_totales(self) -> float:
        return sum(enfant.ventes_totales() for enfant in self._enfants)

    @abstractmethod
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 {self.nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")
        for enfant in self._enfants:
            enfant.afficher(indent + 1)


class Succursale(Composite):
    pass

class Region(Composite):
    pass

class Compagnie(Composite):
    pass