import cv2
import numpy as np  # Importer NumPy.


def voir(image):  # Définir un affichage réutilisable.
    cv2.imshow("Observation", image)  # Ouvrir la fenêtre.
    cv2.waitKey(0)  # Attendre une touche.
    cv2.destroyAllWindows()  # Fermer les fenêtres.


image = cv2.imread("poivron.png")  # Charger la photographie en BGR.
print(image.shape)
print(image)
if image is None:  # Vérifier le chemin avant tout affichage.
    raise FileNotFoundError("poivron.png")  # Signaler le fichier manquant.
voir(image)  # Afficher la photo avec la fonction du TP 01.

"""gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # Calculer les niveaux de gris.
voir(gris)  # Examiner la même scène en niveaux de gris.
print(gris.shape)  # Lire la hauteur et la largeur.
print(gris)  # Afficher le tableau des intensités."""
