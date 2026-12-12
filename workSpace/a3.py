import cv2
import numpy as np  # Importer NumPy.


def voir(image):  # Définir un affichage réutilisable.
    cv2.imshow("Observation", image)  # Ouvrir la fenêtre.
    cv2.waitKey(0)  # Attendre une touche.
    cv2.destroyAllWindows()  # Fermer les fenêtres.


image = cv2.imread("poivron.png")  # Charger la photographie en BGR.
texte = cv2.imread("Text.jpg")

h, w = texte.shape[:2]
# Lire hauteur et largeur.
M = np.float32([[1, 0, -200], [0, 1, 0]])
# Définir la translation en x.
decale = cv2.warpAffine(texte, M, (w, h))
# Déplacer le contenu du cadre.
# R = cv2.getRotationMatrix2D((w / 2, h / 2), 15, 1)
# Calculer la rotation autour du centre.
# tourne = cv2.warpAffine(decale, R, (w, h))
# Appliquer la rotation.
# miroir = cv2.flip(tourne, 1)
# Inverser gauche et droite.
zone = decale[h // 4 : 2 * h // 4, w // 4 : 3 * w // 4]
# Extraire le quart central en surface.
zoom = cv2.resize(zone, (w, h))
# Agrandir la zone à la taille initiale.
voir(np.hstack((texte, decale, zoom)))
# Comparer les trois étapes.
