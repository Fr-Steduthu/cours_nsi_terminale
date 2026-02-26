COULEURS = ["COEUR", "CARREAU", "TREFLE", "PIQUE"]
VALEURS = [2, 3, 4, 5, 6, 7, 8, 9, 10, "VALET", "DAME", "ROI", "As"]

class Carte:
    def __init__(self, valeur, couleur):
        self.valeur = valeur
        self.couleur = couleur
    
    def est_superieure(self, other):
        return VALEURS.index(self.valeur) - VALEURS.index(other.valeur)
    
DECK = [Carte(valeur, couleur) for couleur in COULEURS for valeur in VALEURS]