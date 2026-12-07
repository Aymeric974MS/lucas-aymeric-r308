# Partie D : programme principal avec un menu texte
from tp3_partie_A import Livre, Utilisateur
from tp3_partie_B import Bibliotheque
from tp3_partie_C import charger_livres, charger_utilisateurs, sauvegarder_livres, sauvegarder_utilisateurs

FICHIER_LIVRES = "livres.csv"
FICHIER_UTILISATEURS = "utilisateurs.txt"


def afficher_menu():
    print()
    print("1 Ajouter un livre")
    print("2 Ajouter un utilisateur")
    print("3 Emprunter un livre")
    print("4 Rendre un livre")
    print("5 Afficher les livres")
    print("6 Quitter et sauvegarder")
    print("7 Statistiques")


def menu_ajouter_livre(bibliotheque):
    titre = input("Titre : ").strip()
    auteur = input("Auteur : ").strip()
    try:
        annee = int(input("Année : "))
    except ValueError:
        print("L'année doit être un nombre, livre non ajouté.")
        return
    if bibliotheque.ajouter_livre(Livre(titre, auteur, annee)):
        print("Livre ajouté.")


def menu_ajouter_utilisateur(bibliotheque):
    nom = input("Nom : ").strip()
    if bibliotheque.ajouter_utilisateur(Utilisateur(nom)):
        print("Utilisateur ajouté.")


def menu_emprunter(bibliotheque):
    nom = input("Nom : ").strip()
    titre = input("Titre : ").strip()
    if bibliotheque.emprunter(nom, titre):
        print("Emprunt enregistré.")


def menu_rendre(bibliotheque):
    nom = input("Nom : ").strip()
    titre = input("Titre : ").strip()
    if bibliotheque.rendre(nom, titre):
        print("Livre rendu.")


# ---------- Programme principal ----------
bibliotheque = Bibliotheque()
charger_utilisateurs(bibliotheque, FICHIER_UTILISATEURS)    # on retrouve l'état de la dernière fois
charger_livres(bibliotheque, FICHIER_LIVRES)

choix = ""
while choix != "6":
    afficher_menu()
    choix = input("Ton choix : ").strip()

    if choix == "1":
        menu_ajouter_livre(bibliotheque)
    elif choix == "2":
        menu_ajouter_utilisateur(bibliotheque)
    elif choix == "3":
        menu_emprunter(bibliotheque)
    elif choix == "4":
        menu_rendre(bibliotheque)
    elif choix == "5":
        bibliotheque.afficher_livres()
    elif choix == "6":
        sauvegarder_livres(bibliotheque, FICHIER_LIVRES)
        sauvegarder_utilisateurs(bibliotheque, FICHIER_UTILISATEURS)
        print("Sauvegarde faite, au revoir !")
    elif choix == "7":
        print(bibliotheque.stats())                 # Défi 1 : option 7 du menu
    else:
        print("Choix invalide")
