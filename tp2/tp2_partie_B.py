# Partie B : classes JoueurHumain et JoueurIA
# les deux classes ont la même méthode prochain_coup(tab, symbole) qui renvoie (x, y)
import random                                       # module pour choisir une case au hasard


class JoueurHumain:
    def demander_entier(self, message):
        while True:                                 # on redemande tant que la saisie n'est pas un nombre
            saisie = input(message)
            try:
                return int(saisie)                  # si la conversion marche, on renvoie le nombre
            except ValueError:
                print("Ce n'est pas un nombre entier, recommence.")

    def prochain_coup(self, tab, symbole):
        print(f"Joueur {symbole}, à toi de jouer.")
        x = self.demander_entier("Ligne (0, 1 ou 2) : ")
        y = self.demander_entier("Colonne (0, 1 ou 2) : ")
        return x, y                                 # la Grille vérifiera si le coup est valide


class JoueurIA:
    def cases_libres(self, tab):
        libres = []
        for x in range(3):
            for y in range(3):
                if tab[x][y] == " ":                # case libre : on garde ses coordonnées
                    libres.append((x, y))
        return libres

    def prochain_coup(self, tab, symbole):
        return random.choice(self.cases_libres(tab))    # une case libre au hasard


# ---------- Jeu d'essai ----------
if __name__ == "__main__":
    tab = [["X", "O", " "],
           [" ", "X", " "],
           [" ", " ", " "]]
    print("Coup de l'IA :", JoueurIA().prochain_coup(tab, "O"))
    print("Coup de l'humain :", JoueurHumain().prochain_coup(tab, "O"))