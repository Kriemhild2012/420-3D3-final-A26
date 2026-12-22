from abc import ABC, abstractmethod
from .composant_ventes import ComposantVentes
from magasin import enregistrer_vente

class Feuille(ComposantVentes):
    pass

class Employe(Feuille):
    def __init__(self, nom: str, ventes: float = 0.0):
        super().__init__(nom)
        self._ventes = ventes
    
    def nombre_transactions(self, ventes: list) -> int:
        count = 0
        for v in ventes:
            if v["employe"] == self._nom:
                count += 1
        return count
    
    def ventes_totales(self) -> float:
        return self._ventes

    def enregistrer_vente(self, montant: float, categorie: str) -> None:
        self._ventes += montant
        enregistrer_vente(self.nom, montant, categorie)
    
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self.nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")