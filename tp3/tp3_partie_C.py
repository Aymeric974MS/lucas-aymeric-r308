# Partie C : sauvegarde et chargement
import csv                                          # module pour lire et écrire des fichiers CSV
from tp3_partie_A import Livre, Utilisateur
from tp3_partie_B import Bibliotheque


def sauvegarder_livres(bibliotheque, nom_fichier):
    try:
        with open(nom_fichier, "w", encoding="utf-8", newline="") as f:
            ecrivain = csv.writer(f)
            ecrivain.writerow(["titre", "auteur", "annee", "disponible", "emprunteur"])   # noms des colonnes
            for livre in bibliotheque.livres.values():
                ecrivain.writerow([livre.titre, livre.auteur, livre.annee, livre.disponible, livre.emprunteur])
    except OSError:
        print(f"Erreur lors de la sauvegarde dans {nom_fichier}")


def ajouter_depuis_ligne(bibliotheque, ligne):
    titre, auteur, annee, disponible, emprunteur = ligne    # une variable par colonne
    try:
        annee = int(annee)
    except ValueError:
        print(f"Année invalide, ligne ignorée : {ligne}")
        return

    bibliotheque.ajouter_livre(Livre(titre, auteur, annee))

    if disponible == "False" and emprunteur != "":  # dans le fichier, tout est du texte
        if emprunteur not in bibliotheque.utilisateurs:
            bibliotheque.ajouter_utilisateur(Utilisateur(emprunteur))   # on recrée l'emprunteur
        bibliotheque.emprunter(emprunteur, titre)   # le livre revient dans sa liste d'emprunts


def charger_livres(bibliotheque, nom_fichier):
    try:
        with open(nom_fichier, "r", encoding="utf-8", newline="") as f:
            lecteur = csv.reader(f)
            next(lecteur, None)                     # saute la ligne des noms de colonnes
            for ligne in lecteur:
                if len(ligne) == 5:
                    ajouter_depuis_ligne(bibliotheque, ligne)
                else:
                    print(f"Ligne mal formée ignorée : {ligne}")
    except FileNotFoundError:
        print(f"Pas de fichier {nom_fichier} : on démarre sans livres.")
    except OSError:
        print(f"Erreur lors de la lecture de {nom_fichier}")


# Le CSV des livres ne contient que les emprunteurs.
# Ce deuxième fichier garde aussi les utilisateurs qui n'ont aucun emprunt.
def sauvegarder_utilisateurs(bibliotheque, nom_fichier):
    try:
        with open(nom_fichier, "w", encoding="utf-8") as f:
            for nom in bibliotheque.utilisateurs:
                f.write(f"{nom}\n")                 # un nom par ligne
    except OSError:
        print(f"Erreur lors de la sauvegarde dans {nom_fichier}")


def charger_utilisateurs(bibliotheque, nom_fichier):
    try:
        with open(nom_fichier, "r", encoding="utf-8") as f:
            for ligne in f:
                nom = ligne.strip()
                if nom != "":                       # ignore les lignes vides
                    bibliotheque.ajouter_utilisateur(Utilisateur(nom))
    except FileNotFoundError:
        print(f"Pas de fichier {nom_fichier} : on démarre sans utilisateurs.")
    except OSError:
        print(f"Erreur lors de la lecture de {nom_fichier}")


# ---------- Jeu d'essai ----------
if __name__ == "__main__":
    b = Bibliotheque()
    b.ajouter_livre(Livre("1984", "Orwell", 1949))
    b.ajouter_utilisateur(Utilisateur("Ana"))
    b.emprunter("Ana", "1984")
    sauvegarder_livres(b, "livres_test.csv")

    nouvelle = Bibliotheque()                       # une nouvelle bibliothèque, vide
    charger_livres(nouvelle, "livres_test.csv")
    nouvelle.afficher_livres()                      # attendu : 1984 emprunté par Ana
    print(nouvelle.rendre("Ana", "1984"))           # attendu : True

    charger_livres(Bibliotheque(), "fichier_absent.csv")    # fichier absent -> message, pas de plantage
