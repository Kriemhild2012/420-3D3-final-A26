from abc import ABC, abstractmethod
from models.registre_ventes import RegistreVentes

class ComposantVentes(ABC):
    def __init__(self, nom: str):
        self.nom = nom

    @abstractmethod
    def nombre_transactions(self, registre: RegistreVentes) -> int:
        pass

    @abstractmethod
    def ventes_totales(self, registre: RegistreVentes) -> float:
        pass

    @abstractmethod
    def afficher(self, indent: int = 0, registre: RegistreVentes = None) -> None:
        pass