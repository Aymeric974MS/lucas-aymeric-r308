# Partie A : classes Livre et Utilisateur


class Livre:
    def __init__(self, titre, auteur, annee):
        self.titre = titre
        self.auteur = auteur
        self.annee = annee
        self.disponible = True                      # un nouveau livre est disponible
        self.emprunteur = ""                        # nom de la personne qui a le livre ("" = personne)

    def afficher(self):
        if self.disponible:
            print(f"{self.titre} de {self.auteur} ({self.annee}) : disponible")
        else:
            print(f"{self.titre} de {self.auteur} ({self.annee}) : emprunté par {self.emprunteur}")

    def emprunter(self, nom):
        if self.disponible:
            self.disponible = False
            self.emprunteur = nom                   # on retient qui a le livre
            return True
        return False                                # déjà emprunté

    def rendre(self):
        if self.disponible:
            return False                            # personne ne l'avait emprunté
        self.disponible = True
        self.emprunteur = ""
        return True


class Utilisateur:
    def __init__(self, nom):
        self.nom = nom
        self.emprunts = []                          # liste d'objets Livre

    def emprunter_livre(self, livre):
        if livre.emprunter(self.nom):               # le livre dit si l'emprunt est possible
            self.emprunts.append(livre)
            return True
        print(f"{livre.titre} est déjà emprunté")
        return False

    def rendre_livre(self, livre):
        if livre in self.emprunts:                  # seul l'emprunteur peut rendre le livre
            livre.rendre()
            self.emprunts.remove(livre)
            return True
        print(f"{self.nom} n'a pas emprunté {livre.titre}")
        return False

    def afficher_emprunts(self):
        if len(self.emprunts) == 0:
            print(f"{self.nom} n'a aucun emprunt")
        else:
            print(f"Emprunts de {self.nom} :")
            for livre in self.emprunts:
                livre.afficher()


# ---------- Jeu d'essai ----------
# ce bloc se lance seulement quand on exécute partie_A.py directement (pas lors d'un import)
if __name__ == "__main__":
    l = Livre("1984", "Orwell", 1949)
    print(l.emprunter("Ana"))                       # attendu : True
    print(l.emprunter("Léo"))                       # attendu : False
    l.afficher()
    print(l.rendre())                               # attendu : True
    print(l.rendre())                               # attendu : False (déjà rendu)

    ana = Utilisateur("Ana")
    leo = Utilisateur("Léo")
    print(ana.emprunter_livre(l))                   # attendu : True
    ana.afficher_emprunts()
    print(leo.rendre_livre(l))                      # attendu : False (ce n'est pas son emprunt)
    print(ana.rendre_livre(l))                      # attendu : True
    ana.afficher_emprunts()