import cv2
import matplotlib.pyplot as plt  # Préparer les affichages de l’exercice.
import numpy as np


def voir(image):  # Définir un affichage réutilisable.
    cv2.imshow("Observation", image)  # Ouvrir la fenêtre.
    cv2.waitKey(0)  # Attendre une touche.
    cv2.destroyAllWindows()  # Fermer les fenêtres.


img = cv2.imread("exam_ultra_hard.png", cv2.IMREAD_GRAYSCALE)

plt.imshow(img, cmap="gray")
plt.axis("off")
plt.show()

step1 = cv2.GaussianBlur(img, (15, 15))
"""binaire = np.zeros((80, 120), np.uint8)  # Créer un fond noir.
binaire[20:60, 30:75] = 255  # Dessiner un grand rectangle blanc.
binaire[8:10, 8:10] = 255  # Ajouter un petit objet blanc de 2 × 2 pixels.
noyau = np.ones((3, 3), np.uint8)  # Choisir un voisinage carré de 3 × 3.
ouvert = cv2.morphologyEx(binaire, cv2.MORPH_OPEN, noyau)  # Éroder puis dilater.
voir(np.hstack((binaire, ouvert)))  # Comparer avant et après."""
