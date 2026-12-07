nombre_essaie = 10 # Nombre d'essaies autorisés
from random import randint #importation de la fonction randint du module random
def mini_jeux (): #fonction pour le mini-jeu de devinette de nombre
    minimum = int(input("Entrez le minimum: ")) # demande à l'utilisateur d'entrer le minimum pour la plage de nombres
    maximum = int(input("Entrez le maximum: ")) # demande à l'utilisateur d'entrer le maximum pour la plage de nombres
    nombre_aleatoire = randint(minimum, maximum) #  génère un nombre aléatoire entre le minimum et le maximum
    for i in range(nombre_essaie): # boucle pour permettre à l'utilisateur de faire un certain nombre d'essaies
        essai = int(input(f"Essai {i+1}/{nombre_essaie}: Devinez le nombre entre {minimum} et {maximum}: ")) # demande à l'utilisateur de deviner le nombre
        if essai < nombre_aleatoire: # vérifie si l'essai est inférieur au nombre aléatoire
            print("Trop petit!") # indique que l'essai est trop petit
        elif essai > nombre_aleatoire: # vérifie si l'essai est supérieur au nombre aléatoire
            print("Trop grand!") # indique que l'essai est trop grand
        else: # vérifie si l'essai est égal au nombre aléatoire
            print("Félicitations! Vous avez deviné le nombre.") # indique que l'utilisateur a deviné le nombre
            break # quitte la boucle si l'utilisateur a deviné le nombre
    return "tu as dépassé le nombre d'essaies autorisés" # retourne un message si l'utilisateur n'a pas deviné le nombre après le nombre d'essaies autorisés
mini_jeux() # appelle la fonction mini_jeux pour lancer le jeu