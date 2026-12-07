# Partie C : jeu complet du Morpion
from tp2_partie_A import Grille
from tp2_partie_B import JoueurHumain, JoueurIA


def jouer_partie(joueur_x, joueur_o, avec_affichage=True):
    grille = Grille()
    joueur = joueur_x                               # X commence
    symbole = "X"

    while True:                                     # la boucle s'arrête avec un return (victoire ou nul)
        if avec_affichage:
            grille.afficher()

        x, y = joueur.prochain_coup(grille.tab, symbole)

        if grille.jouer(x, y, symbole):             # coup valide
            if grille.est_gagnant(symbole):
                if avec_affichage:
                    grille.afficher()
                    print(f"Le joueur {symbole} a gagné !")
                return symbole
            if grille.est_plein():
                if avec_affichage:
                    grille.afficher()
                    print("Match nul !")
                return "nul"

            if symbole == "X":                      # on passe à l'autre joueur
                joueur = joueur_o
                symbole = "O"
            else:
                joueur = joueur_x
                symbole = "X"
        # coup invalide : jouer() a affiché le message et le même joueur rejoue


# ---------- Programme principal ----------
if __name__ == "__main__":
    scores = {"X": 0, "O": 0, "nul": 0}             # bonus : score sur plusieurs parties
    mode = input("1 = contre l'IA, 2 = deux humains, 3 = IA contre IA (20 parties) : ").strip()

    if mode == "3":
        for i in range(20):
            resultat = jouer_partie(JoueurIA(), JoueurIA(), False)
            scores[resultat] = scores[resultat] + 1
            print(f"Partie {i + 1} : {resultat}")
    else:
        if mode == "2":
            joueur_o = JoueurHumain()               # bonus : mode 2 humains
        else:
            joueur_o = JoueurIA()

        rejouer = "o"
        while rejouer == "o":
            resultat = jouer_partie(JoueurHumain(), joueur_o)
            scores[resultat] = scores[resultat] + 1
            print("Score :", scores)
            rejouer = input("Rejouer ? (o/n) : ").strip().lower()

    print("Score final :", scores)