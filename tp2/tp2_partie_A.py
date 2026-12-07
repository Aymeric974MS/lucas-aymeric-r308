# Partie A : classe Grille
# x = numéro de ligne, y = numéro de colonne (de 0 à 2)


class Grille:
    def __init__(self):
        self.tab = [[" ", " ", " "],                # grille 3x3 : une liste de 3 lignes
                    [" ", " ", " "],                # " " veut dire que la case est libre
                    [" ", " ", " "]]

    def afficher(self):
        for x in range(3):
            print(f" {self.tab[x][0]} | {self.tab[x][1]} | {self.tab[x][2]}")
            if x < 2:                               # pas de trait après la dernière ligne
                print("---------")

    def jouer(self, x, y, joueur):
        if x < 0 or x > 2 or y < 0 or y > 2:        # vérifie que la case existe
            print("Coup refusé : hors grille")
            return False
        if self.tab[x][y] != " ":                   # vérifie que la case est libre
            print("Coup refusé : case occupée")
            return False
        self.tab[x][y] = joueur                     # place le symbole dans la case
        return True

    def est_gagnant(self, j):
        for i in range(3):
            if self.tab[i][0] == j and self.tab[i][1] == j and self.tab[i][2] == j:
                return True                         # ligne i complète
            if self.tab[0][i] == j and self.tab[1][i] == j and self.tab[2][i] == j:
                return True                         # colonne i complète
        if self.tab[0][0] == j and self.tab[1][1] == j and self.tab[2][2] == j:
            return True                             # diagonale de haut à gauche vers bas à droite
        if self.tab[0][2] == j and self.tab[1][1] == j and self.tab[2][0] == j:
            return True                             # diagonale de haut à droite vers bas à gauche
        return False

    def est_plein(self):
        for ligne in self.tab:
            if " " in ligne:                        # une case libre : la grille n'est pas pleine
                return False
        return True


# ---------- Jeu d'essai ----------
# ce bloc se lance seulement quand on exécute partie_A.py directement (pas lors d'un import)
if __name__ == "__main__":
    g = Grille()
    g.jouer(0, 0, "X")
    g.jouer(0, 1, "O")
    g.jouer(1, 1, "X")
    g.afficher()

    print(g.jouer(0, 0, "O"))                       # attendu : refusé (occupée), False
    print(g.jouer(3, 0, "O"))                       # attendu : refusé (hors grille), False
    print(g.jouer(-1, 0, "O"))                      # attendu : refusé (hors grille), False
    print(g.est_gagnant("X"))                       # attendu : False
    g.jouer(2, 2, "X")
    print(g.est_gagnant("X"))                       # attendu : True
    print(g.est_plein())                            # attendu : False