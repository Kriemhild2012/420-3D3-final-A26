# ============================================================
# magasin.py
# Système de gestion des ventes — GameZone Inc.
# ============================================================
# Ce code a été écrit par un stagiaire. Il fonctionne, mais il
# est difficile à maintenir et à étendre.
# Votre travail : le réusiner en appliquant les patrons appris.
# ============================================================


# ============================================================
# Registre des ventes (liste globale + fonctions libres)
# ============================================================

from composite import Succursale, Region, Compagnie
from feuille import Employe
from registre_ventes import RegistreVentes


# ============================================================
# Programme principal — pour tester
# ============================================================

if __name__ == "__main__":

    # enlever les « models. » des import des fichiers composite.py, feuille.py si vous voulez le lancer

    registre = RegistreVentes()     #Essaie avec une instance et non un appel direct à la classe

    registre.enregistrer("Alice",  59.99, "Jeux vidéo")
    registre.enregistrer("Alice",  24.50, "Cartes à collectionner")
    registre.enregistrer("Bob",    89.99, "Jeux vidéo")
    registre.enregistrer("Carol",  44.00, "Jeux de société")
    registre.enregistrer("Carol",  12.75, "Cartes à collectionner")


    # Employés
    alice = Employe("Alice")
    # alice.enregistrer_vente(59.99, "Jeux vidéo", registre)
    # alice.enregistrer_vente(24.50, "Cartes à collectionner", registre)

    bob   = Employe("Bob")
    # bob.enregistrer_vente(89.99, "Jeux vidéo", registre)

    carol = Employe("Carol")
    # carol.enregistrer_vente(44.00, "Jeux de société", registre)
    # carol.enregistrer_vente(12.75, "Cartes à collectionner", registre)

    # Succursales
    montreal = Succursale("Montréal-Centre")
    montreal.ajouter(alice)
    montreal.ajouter(bob)

    laval = Succursale("Laval")
    laval.ajouter(carol)

    # Région et compagnie
    quebec = Region("Québec")
    quebec.ajouter(montreal)
    quebec.ajouter(laval)

    gamezone = Compagnie("GameZone Inc.")
    gamezone.ajouter(quebec)

    # Affichage
    gamezone.afficher(registre=registre)
    print()
    print(f"Ventes totales : {gamezone.ventes_totales(registre):.2f} $")
    print(f"Nombre de transactions : {gamezone.nombre_transactions(registre)}")
    print(f"Totaux par catégorie : {registre.total_par_categorie()}")
