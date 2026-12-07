# Partie E : extensions (facultatif)
import json                                         # module pour écrire un fichier JSON
from tp3_partie_A import Livre, Utilisateur
from tp3_partie_B import Bibliotheque

LIMITE_EMPRUNTS = 3                                 # nombre maximum d'emprunts par utilisateur


class BibliothequeEtendue(Bibliotheque):            # hérite de tout ce que sait faire Bibliotheque
    def rechercher_auteur(self, auteur):
        resultats = []
        for livre in self.livres.values():
            if auteur.lower() in livre.auteur.lower():      # sans tenir compte des majuscules
                resultats.append(livre)
        return resultats

    def emprunter(self, nom, titre):                # remplace la méthode emprunter de Bibliotheque
        if nom in self.utilisateurs and len(self.utilisateurs[nom].emprunts) >= LIMITE_EMPRUNTS:
            print(f"{nom} a atteint la limite de {LIMITE_EMPRUNTS} emprunts")
            return False
        return super().emprunter(nom, titre)        # sinon on appelle la méthode de Bibliotheque

    def exporter_json(self, nom_fichier):
        donnees = []
        for livre in self.livres.values():          # un dictionnaire par livre
            donnees.append({"titre": livre.titre, "auteur": livre.auteur, "annee": livre.annee,
                            "disponible": livre.disponible, "emprunteur": livre.emprunteur})
        try:
            with open(nom_fichier, "w", encoding="utf-8") as f:
                json.dump(donnees, f, ensure_ascii=False, indent=4)     # garde les accents, 4 espaces
        except OSError:
            print(f"Erreur lors de l'export dans {nom_fichier}")


# ---------- Jeu d'essai ----------
if __name__ == "__main__":
    b = BibliothequeEtendue()
    b.ajouter_livre(Livre("1984", "Orwell", 1949))
    b.ajouter_livre(Livre("La Ferme des animaux", "Orwell", 1945))
    b.ajouter_livre(Livre("Dune", "Herbert", 1965))
    b.ajouter_livre(Livre("Candide", "Voltaire", 1759))
    b.ajouter_utilisateur(Utilisateur("Ana"))

    for livre in b.rechercher_auteur("orwell"):     # attendu : les 2 livres d'Orwell
        livre.afficher()

    print(b.emprunter("Ana", "1984"))               # attendu : True
    print(b.emprunter("Ana", "Dune"))               # attendu : True
    print(b.emprunter("Ana", "Candide"))            # attendu : True
    print(b.emprunter("Ana", "La Ferme des animaux"))   # attendu : False (limite atteinte)

    b.exporter_json("livres.json")
