import cv2  # Importer OpenCV.
import numpy as np  # Importer NumPy.


def voir(image):  # Définir un affichage réutilisable.
    cv2.imshow("Observation", image)  # Ouvrir la fenêtre.
    cv2.waitKey(0)  # Attendre une touche.
    cv2.destroyAllWindows()  # Fermer les fenêtres.


temoin = np.zeros((120, 240, 3), np.uint8)  # Créer un tableau noir BGR.
temoin[:, 120:] = (0, 255, 0)  # Colorer la moitié droite en rouge.
cv2.imwrite("temoin.png", temoin)  # Enregistrer le témoin.
voir(temoin)  # Afficher le témoin.
