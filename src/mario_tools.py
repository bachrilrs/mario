import pygame




def creer_mario(config):
    """Crée le rectangle de collision de Mario."""

    largeur = config["mario"]["largeur"]
    hauteur = config["mario"]["hauteur"]

    x = config["mario"]["x_initial"]
    y = config["fenetre"]["hauteur"] - config["sol"]["hauteur"] - hauteur

    return pygame.Rect(x, y, largeur, hauteur)

def afficher_mario(ecran, joueur, config):
    """Dessine Mario en pixel art."""

    # Représentation du personnage
    sprite = [
        "...RRRRR....",
        "..RRRRRRRRR.",
        "..MMMSSKS...",
        ".MSMSSSKSS..",
        ".MSMMSSSKSSS",
        "..SSSSKKKK..",
        "...SSSSSS...",
        "..RRBRRR....",
        ".RRRBRRBRRR.",
        "RRRRBBBBRRRR",
        "SSRBYYBBBRSS",
        "SSSBBBBBBSSS",
        "SSBBBBBBBBSS",
        "..BBB..BBB..",
        ".MMM....MMM.",
        "MMMM....MMMM"
    ]

    # Association des lettres aux couleurs
    couleurs = {
        "R": config["couleurs"]["mario"]["rouge"],
        "B": config["couleurs"]["mario"]["bleu"],
        "S": config["couleurs"]["mario"]["peau"],
        "M": config["couleurs"]["mario"]["marron"],
        "K": config["couleurs"]["mario"]["noir"],
        "Y": config["couleurs"]["mario"]["jaune"]
    }

    # Dimensions d'un pixel du personnage
    largeur_pixel = joueur.width // 12
    hauteur_pixel = joueur.height // 16

    # Parcours des lignes du sprite
    for ligne in range(len(sprite)):

        # Parcours des colonnes
        for colonne in range(len(sprite[ligne])):

            lettre = sprite[ligne][colonne]

            # Les points représentent les pixels transparents
            if lettre != ".":

                x = joueur.x + colonne * largeur_pixel
                y = joueur.y + ligne * hauteur_pixel

                pixel = pygame.Rect(
                    x,
                    y,
                    largeur_pixel,
                    hauteur_pixel
                )

                pygame.draw.rect(
                    ecran,
                    couleurs[lettre],
                    pixel
                )



def deplacer_mario(joueur, direction, vitesse_y, obstacles, config):
    """Gère l'ensemble des mouvements de Mario."""

    touches = pygame.key.get_pressed()
    vitesse = config["mario"]["vitesse"]

    vitesse_x = 0

    # 1. Déplacement horizontal
    if touches[pygame.K_LEFT]:
        vitesse_x = -vitesse
        direction = "gauche"

    elif touches[pygame.K_RIGHT]:
        vitesse_x = vitesse
        direction = "droite"

    joueur.x += vitesse_x

    return direction, vitesse_y
