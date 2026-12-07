import random #importation de la fonction choice du module random

MOTS = ["PYTHON", "JAVA", "SOURIS", "HTML", "CSS", "SQL", "C++", "ORDINATEUR", "CLAVIER", "PHP"] #liste de mots à deviner

def list_mots (fichier): #fonction pour lister les mots d'un fichier
    with open(fichier, 'r', encoding='utf-8') as f: #ouvre le fichier en mode lecture
        contenu = f.read() #lit le contenu du fichier
        mots = contenu.split() #sépare le contenu en mots
        return mots #retourne la liste des mots

def choisir_mot(mots): #fonction pour choisir un mot aléatoire dans la liste des mots
    return random.choice(mots) #retourne un mot aléatoire choisi dans la liste des mots

def masquer_mot(mot): #fonction pour masquer un mot en remplaçant les lettres par des underscores
    mot_masquer = [] #création d'une liste vide pour stocker le mot masqué
    for lettre in mot: #parcourt chaque lettre du mot
        mot_masquer.append('_') #ajoute un underscore pour chaque lettre du mot
    return mot_masquer #retourne le mot masqué sous forme de liste d'underscores

mots = choisir_mot(MOTS) #choisit un mot aléatoire dans la liste des mots
print("Le mot choisi est :", mots) #affiche le mot choisi pour tester la fonction
print(masquer_mot(mots)) #appelle la fonction masquer_mot avec le mot choisi pour tester le masquage
