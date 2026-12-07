# Partie B : gestionnaire de bibliothèque
from tp3_partie_A import Livre, Utilisateur


class Bibliotheque:
    def __init__(self):
        self.livres = {}                            # dictionnaire titre -> Livre
        self.utilisateurs = {}                      # dictionnaire nom -> Utilisateur

    def ajouter_livre(self, livre):
        if livre.titre in self.livres:              # sinon on écraserait le livre existant
            print(f"Le livre {livre.titre} existe déjà")
            return False
        self.livres[livre.titre] = livre
        return True

    def ajouter_utilisateur(self, utilisateur):
        if utilisateur.nom in self.utilisateurs:    # sinon on perdrait ses emprunts
            print(f"L'utilisateur {utilisateur.nom} existe déjà")
            return False
        self.utilisateurs[utilisateur.nom] = utilisateur
        return True

    def emprunter(self, nom, titre):
        if nom not in self.utilisateurs:
            print(f"Utilisateur inconnu : {nom}")
            return False
        if titre not in self.livres:
            print(f"Livre inconnu : {titre}")
            return False
        return self.utilisateurs[nom].emprunter_livre(self.livres[titre])

    def rendre(self, nom, titre):
        if nom not in self.utilisateurs:
            print(f"Utilisateur inconnu : {nom}")
            return False
        if titre not in self.livres:
            print(f"Livre inconnu : {titre}")
            return False
        return self.utilisateurs[nom].rendre_livre(self.livres[titre])

    def afficher_livres(self):
        print("--- Disponibles ---")
        for livre in self.livres.values():
            if livre.disponible:
                livre.afficher()
        print("--- Empruntés ---")
        for livre in self.livres.values():
            if not livre.disponible:
                livre.afficher()

    def stats(self):                                # Défi 1 : les statistiques
        empruntes = 0
        for livre in self.livres.values():
            if not livre.disponible:
                empruntes = empruntes + 1

        par_utilisateur = {}
        for nom, utilisateur in self.utilisateurs.items():
            par_utilisateur[nom] = len(utilisateur.emprunts)

        return {"total": len(self.livres), "empruntes": empruntes, "par_utilisateur": par_utilisateur}


# ---------- Jeu d'essai ----------
if __name__ == "__main__":
    b = Bibliotheque()
    b.ajouter_livre(Livre("1984", "Orwell", 1949))
    b.ajouter_livre(Livre("Dune", "Herbert", 1965))
    b.ajouter_livre(Livre("Candide", "Voltaire", 1759))
    b.ajouter_utilisateur(Utilisateur("Ana"))
    b.ajouter_utilisateur(Utilisateur("Léo"))

    print(b.emprunter("Ana", "1984"))               # attendu : True
    print(b.emprunter("Léo", "1984"))               # livre déjà emprunté -> False
    print(b.emprunter("Bob", "1984"))               # nom inconnu -> False
    print(b.emprunter("Ana", "Inconnu"))            # titre inconnu -> False
    print(b.rendre("Léo", "1984"))                  # rendu par un autre que l'emprunteur -> False
    b.afficher_livres()

    b.emprunter("Ana", "Dune")
    print(b.stats())                                # attendu : total 3, empruntes 2, Ana 2, Léo 0
