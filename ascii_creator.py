import os
import cv2
import shutil
import numpy as np

caracteres = " .:-=+*#%@"

# je cherche la derniere image du dossier
dossier = os.path.dirname(os.path.abspath(__file__))
images = []
for nom in os.listdir(dossier):
    if nom.lower().endswith((".jpg", ".jpeg", ".png")):
        images.append(os.path.join(dossier, nom))

if len(images) == 0:
    print("pas d'image dans le dossier")
    exit()

fichier = max(images, key=os.path.getmtime)
print("Image affichée :", os.path.basename(fichier))
image = cv2.imread(fichier)
if image is None:
    print("je n'arrive pas a lire l'image")
    exit()

# contraste, luminosite et saturation
image = image.astype(np.float32) / 255
image = np.clip((image - 0.5) * 1.2 + 0.55, 0, 1)
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.2, 0, 1)
image = cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)

# je redimensionne a la largeur du terminal
largeur = shutil.get_terminal_size().columns - 1
h, l = image.shape[:2]
hauteur = max(1, round(h / l * largeur * 0.5))
image = cv2.resize(image, (largeur, hauteur), interpolation=cv2.INTER_AREA)

# le plus sombre devient 0 et le plus clair devient 1
gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
bas, haut = np.percentile(gris, (1, 99))
gris = np.clip((gris - bas) / max(haut - bas, 0.000001), 0, 1)

# affichage
for y in range(hauteur):
    ligne = ""
    for x in range(largeur):
        b, g, r = (image[y, x] * 255).astype(int)
        i = round(float(gris[y, x]) * (len(caracteres) - 1))
        ligne += f"\033[38;2;{r};{g};{b}m{caracteres[i]}"
    print(ligne + "\033[0m")