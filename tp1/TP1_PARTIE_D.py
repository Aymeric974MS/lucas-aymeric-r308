import random #importation de la fonction choice du module random

MOTS = ["PYTHON", "JAVA", "SOURIS", "HTML", "CSS", "SQL", "C++", "ORDINATEUR", "CLAVIER", "PHP"] #liste de mots à deviner

# le r avant les guillemets permet de dire à Python que c'est une chaîne de caractères brute (raw string), ce qui signifie que les caractères d'échappement comme \n ou \t ne seront pas interprétés. Cela est utile pour dessiner des figures ASCII où les barres obliques inverses sont utilisées pour créer des lignes et des formes.
DESSINS = [
r"""
    +---+
    |   |
        |
        |
        |
        |
""",
r"""
    +---+
    |   |
    O   |
        |
        |
        |
""",
r"""
    +---+
    |   |
    O   |
    |   |
        |
        |
""",
r"""
    +---+
    |   |
    O   |
   /|   |
        |
        |
""",
r"""
    +---+
    |   |
    O   |
   /|\  |
        |
        |
""",
r"""
    +---+
    |   |
    O   |
   /|\  |
   /    |
        |
""",
r"""
    +---+
    |   |
    O   |
   /|\  |
   / \  |
        |
""",
]
def choisir_mot(mots): #fonction pour choisir un mot aléatoire dans la liste des mots
    return random.choice(mots) #retourne un mot aléatoire choisi dans la liste des mots 

def masquer_mot(mot): #fonction pour masquer un mot en remplaçant les lettres par des underscores
    mot_masquer = [] #création d'une liste vide pour stocker le mot masqué
    for lettre in mot: #parcourt chaque lettre du mot
        mot_masquer.append('_') #ajoute un underscore pour chaque lettre du mot
    return mot_masquer #retourne le mot masqué sous forme de liste d'underscores

def pendue(mot_masquer, mot): #fonction pour jouer au jeu du pendu
    mot_masquer = list(mot_masquer) #convertit le mot masqué en liste
    print(" ".join(mot_masquer)) #affiche le mot masqué avec des espaces entre les lettres
    lettres_trouvees = [] #création d'une liste vide pour stocker les lettres trouvées
    lettres_ratees = [] #création d'une liste vide pour stocker les lettres ratées
    erreur = 7 #nombre d'essais autorisés
    while erreur > 0 and '_' in mot_masquer: #tant qu'il reste des essais et que le mot n'est pas trouvé
        print(DESSINS[7-erreur]) #affiche le dessin correspondant au nombre d'erreurs restantes
        lettre = input("Proposez une lettre : ").upper() #demande à l'utilisateur de proposer une lettre
        if len(lettre) != 1 or not lettre.isalpha(): #si la lettre n'est pas valide
            print("Veuillez entrer une seule lettre.") #affiche un message d'erreur
            continue #passe à l'itération suivante
        if lettre in lettres_trouvees or lettre in lettres_ratees: #si la lettre a déjà été proposée
            print("Vous avez déjà proposé cette lettre.") #affiche un message d'erreur
            continue #passe à l'itération suivante
        if lettre in mot: #si la lettre est dans le mot
            lettres_trouvees.append(lettre) #ajoute la lettre à la liste des lettres trouvées
            for i in range(len(mot)): #parcourt chaque lettre du mot
                if mot[i] == lettre: #si la lettre correspond à celle du mot
                    mot_masquer[i] = lettre #remplace l'underscore par la lettre trouvée
            print("Bien joué !") #affiche un message de réussite
        else: #si la lettre n'est pas dans le mot
            lettres_ratees.append(lettre) #ajoute la lettre à la liste des lettres ratées
            erreur -= 1 #diminue le nombre d'erreurs restants
            print(f"Raté ! Vous avez dépassé le nombre d'erreur autorisé.") #affiche un message d'échec
        print(" ".join(mot_masquer)) #affiche le mot masqué avec des espaces entre les lettres

    if '_' not in mot_masquer: #si
        print("Félicitations ! Vous avez trouvé le mot.") #affiche un message de succès
    else:
        print(f"Perdu ! Le mot était {mot}.") #affiche un message d'échec avec le mot à trouver

mot = choisir_mot(MOTS) #choisit un mot aléatoire dans la liste des mots
pendue(masquer_mot(mot), mot) #appelle la fonction pendue avec le mot masqué et le mot à trouver