import os
import sys
import shutil
import cv2
import numpy as np

caracteres = " .:-=+*#%@"

rose = "\033[38;2;255;170;204m"
violet = "\033[38;2;200;170;255m"
normal = "\033[0m"


def afficher_accueil():
    print()
    print(rose + "  ✿ ･ﾟ✧ ascii creator ✧ﾟ･ ✿")
    print(violet + "        by Marie Justine" + normal)
    print()


def choisir_image():
    dossier = os.path.dirname(os.path.abspath(__file__))
    images = []
    for nom in os.listdir(dossier):
        if nom.lower().endswith((".jpg", ".jpeg", ".png")):
            images.append(os.path.join(dossier, nom))

    if len(images) == 0:
        print("pas d'image dans le dossier")
        sys.exit()

    images.sort(key=os.path.getmtime, reverse=True)

    afficher_accueil()

    for numero, chemin in enumerate(images, 1):
        nom = os.path.basename(chemin)
        print(f"     {rose}♡ {violet}{numero}{normal}  {nom}")
    print(f"     {rose}♡ {violet}q{normal}  quitter")
    print()

    choix = input(f"  {rose}✧{normal} Quelle image ? (Entrée = la première) ").strip()
    if choix == "":
        choix = "1"

    if choix.lower() == "q":
        print(f"  {rose}✿{normal} À bientôt !")
        sys.exit()

    if not choix.isdecimal() or not 1 <= int(choix) <= len(images):
        print("ce numéro n'existe pas")
        sys.exit()

    return images[int(choix) - 1]


def lire_image(fichier):
    print("Image affichée :", os.path.basename(fichier))
    image = cv2.imread(fichier)
    if image is None:
        print("je n'arrive pas a lire l'image")
        sys.exit()
    return image


def ameliorer_couleurs(image):
    image = image.astype(np.float32) / 255
    image = np.clip((image - 0.5) * 1.2 + 0.55, 0, 1)

    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    hsv[:, :, 1] = np.clip(hsv[:, :, 1] * 1.2, 0, 1)
    return cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR)


def redimensionner(image):
    largeur = shutil.get_terminal_size().columns - 1

    hauteur_image, largeur_image = image.shape[:2]
    hauteur = max(1, round(hauteur_image / largeur_image * largeur * 0.5))

    return cv2.resize(image, (largeur, hauteur), interpolation=cv2.INTER_AREA)


def mesurer_lumiere(image):
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

    bas, haut = np.percentile(gris, (1, 99))
    return np.clip((gris - bas) / max(haut - bas, 0.000001), 0, 1)


def afficher(image, gris):
    hauteur, largeur = gris.shape

    for y in range(hauteur):
        ligne = ""
        for x in range(largeur):
            bleu, vert, rouge = (image[y, x] * 255).astype(int)

            position = round(float(gris[y, x]) * (len(caracteres) - 1))
            caractere = caracteres[position]

            ligne += f"\033[38;2;{rouge};{vert};{bleu}m{caractere}"

        print(ligne + "\033[0m")


if len(sys.argv) > 1:
    fichier = sys.argv[1]
else:
    fichier = choisir_image()

image = lire_image(fichier)
image = ameliorer_couleurs(image)
image = redimensionner(image)
gris = mesurer_lumiere(image)
afficher(image, gris)
