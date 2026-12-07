# Bonus : Jeu 1 (l'IA qui bloque) et Jeu 2 (le championnat contre l'IA)
from tp2_partie_A import Grille
from tp2_partie_B import JoueurHumain, JoueurIA
from tp2_partie_C import jouer_partie


class JoueurIAMalin(JoueurIA):                      # hérite de JoueurIA : récupère cases_libres et le hasard
    def coup_gagnant(self, tab, symbole):
        grille = Grille()
        grille.tab = tab                            # on met le tableau dans une Grille pour utiliser est_gagnant
        for x, y in self.cases_libres(tab):
            tab[x][y] = symbole                     # on essaie le coup...
            gagne = grille.est_gagnant(symbole)
            tab[x][y] = " "                         # ...puis on l'annule
            if gagne:
                return x, y
        return None                                 # aucun coup gagnant

    def prochain_coup(self, tab, symbole):
        if symbole == "X":
            adversaire = "O"
        else:
            adversaire = "X"

        coup = self.coup_gagnant(tab, symbole)      # 1. gagner si c'est possible
        if coup is None:
            coup = self.coup_gagnant(tab, adversaire)   # 2. sinon bloquer l'adversaire
        if coup is None:
            coup = super().prochain_coup(tab, symbole)  # 3. sinon le hasard de JoueurIA
        return coup


# ---------- Programme principal ----------
if __name__ == "__main__":
    ia = JoueurIAMalin()

    # Jeu d'essai du Jeu 1
    tab = [["X", "X", " "],
           [" ", "O", " "],
           [" ", " ", " "]]
    print("Blocage :", ia.prochain_coup(tab, "O"))      # attendu : (0, 2)

    tab = [["O", "O", " "],
           ["X", "X", " "],
           [" ", " ", " "]]
    print("Victoire :", ia.prochain_coup(tab, "O"))     # attendu : (0, 2)

    # Jeu 2 : le championnat, on note victoire, nul ou défaite
    resultats = {"victoire": 0, "nul": 0, "défaite": 0}
    rejouer = "o"
    while rejouer == "o":
        resultat = jouer_partie(JoueurHumain(), ia)     # l'humain joue X, l'IA joue O
        if resultat == "X":
            resultats["victoire"] = resultats["victoire"] + 1
        elif resultat == "O":
            resultats["défaite"] = resultats["défaite"] + 1
        else:
            resultats["nul"] = resultats["nul"] + 1
        print("Championnat :", resultats)
        rejouer = input("Rejouer ? (o/n) : ").strip().lower()