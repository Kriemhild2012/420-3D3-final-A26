from models.composant_ventes import ComposantVentes
from models.registre_ventes import RegistreVentes


class Composite(ComposantVentes):
    def __init__(self, nom: str):
        super().__init__(nom)
        self._enfants : list[ComposantVentes] = []

    def ajouter(self, enfant: ComposantVentes) -> None:
        self._enfants.append(enfant)

    def nombre_transactions(self, registre: RegistreVentes) -> int:
        return sum(enfant.nombre_transactions(registre) for enfant in self._enfants)

    def ventes_totales(self, registre: RegistreVentes) -> float:
        return sum(enfant.ventes_totales(registre) for enfant in self._enfants)

    def afficher(self, indent: int = 0, registre: RegistreVentes = None) -> None:
        prefix = "  " * indent
        print(f"{prefix}🏢 {self.nom} — {self.ventes_totales(registre):.2f} $ ({self.nombre_transactions(registre)} transactions)")
        for enfant in self._enfants:
            enfant.afficher(indent + 1, registre)


class Succursale(Composite):
    pass

class Region(Composite):
    pass

class Compagnie(Composite):
    pass