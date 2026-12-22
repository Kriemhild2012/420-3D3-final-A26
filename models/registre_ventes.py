import threading

class RegistreVentes:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(RegistreVentes, cls).__new__(cls)
            cls._initiation(cls._instance)
        return cls._instance


    def _initiation(self):
        self.ventes = []
        self._verrou = threading.Lock()

    def enregistrer(self, employe_nom: str, montant: float, categorie: str) -> None:
        with self._verrou:
            vente = {"employe": employe_nom, "montant": montant, "categorie": categorie}
            self.ventes.append(vente)

    def total_par_categorie(self) -> dict:
        totaux = {}
        for vente in self.ventes:
            totaux[vente["categorie"]] = totaux.get(vente["categorie"], 0.0) + vente["montant"]
        return totaux

    def historique(self) -> list:
        return self.ventes

    def ventes_par_employe(self, employe_nom: str) -> float:
        return sum(vente["montant"] for vente in self.ventes if vente["employe"] == employe_nom)

    def transactions_par_employe(self, employe_nom: str) -> int:
        return sum(1 for vente in self.ventes if vente["employe"] == employe_nom)