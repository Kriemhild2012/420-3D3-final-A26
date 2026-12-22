from models.composant_ventes import ComposantVentes
from models.registre_ventes import RegistreVentes

class Feuille(ComposantVentes):
    pass

class Employe(Feuille):
    def __init__(self, nom: str, ventes: float = 0.0):
        super().__init__(nom)
        self._ventes = ventes
    
    def nombre_transactions(self, registre: RegistreVentes) -> int:
        return registre.transactions_par_employe(self.nom)

    def ventes_totales(self, registre: RegistreVentes) -> float:
        return registre.ventes_par_employe(self.nom)

    def enregistrer_vente(self, montant: float, categorie: str, registre: RegistreVentes) -> None:
        self._ventes += montant
        registre.enregistrer(self.nom, montant, categorie)

    def afficher(self, indent: int = 0, registre: RegistreVentes = None) -> None:
        prefix = "  " * indent
        print(f"{prefix}👤 {self.nom} — {self.ventes_totales(registre):.2f} $ ({self.nombre_transactions(registre)} transactions)")