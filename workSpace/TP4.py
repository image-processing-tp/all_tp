import cv2
import numpy as np 

g =cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)  # Convertir la photo du TP 02.
egal = cv2.equalizeHist(g)  # Égaliser les niveaux de gris.
print(np.unique(egal, return_counts=True))  # Compter les pixels de chaque niveau.
voir(np.hstack((g, egal)))  #Comparer avant et après.###

def etalement(g):
    gmin = float(g.min())                 
    gmax = float(g.max())                 
    if gmax == gmin:                      
        return g.copy()                   
    s = 255 * (g.astype(np.float32) - gmin) / (gmax - gmin)   
    return s.astype(np.uint8)             # Conversion en uint8

res = etalement(g)
voir(np.hstack((g, res)))     
