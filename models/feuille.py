from composant_ventes import ComposantVentes
from magasin import enregistrer_vente
from registre_ventes import RegistreVentes

class Feuille(ComposantVentes):
    pass

class Employe(Feuille):
    def __init__(self, nom: str, ventes: float = 0.0):
        super().__init__(nom)
        self._ventes = ventes
    
    def nombre_transactions(self, registre: RegistreVentes) -> int:
        return registre.transactions_par_employe(self._nom)

    def ventes_totales(self, registre: RegistreVentes) -> float:
        return registre.ventes_par_employe(self._nom)

    def enregistrer_vente(self, montant: float, categorie: str) -> None:
        self._ventes += montant
        enregistrer_vente(self.nom, montant, categorie)
    
    def afficher(self, indent: int = 0) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self.nom} — {self.ventes_totales():.2f} $ ({self.nombre_transactions()} transactions)")