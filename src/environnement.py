
import pygame
import random


def afficher_fond(ecran, config):
    """Affiche le fond du jeu."""

    ecran.fill(config["couleurs"]["bleu_ciel"])


def creer_sol(config):
    """Crée le rectangle représentant le sol."""

    largeur = config["fenetre"]["largeur"]
    hauteur = config["sol"]["hauteur"]

    x = 0
    y = config["fenetre"]["hauteur"] - hauteur

    sol = pygame.Rect(x, y, largeur, hauteur)

    return sol


def afficher_sol(ecran, sol, config):
    """Affiche le sol."""

    couleur = config["couleurs"]["sol"]

    pygame.draw.rect(ecran, couleur, sol)


def creer_blocs(config, nom_map):
    """Crée les blocs de la map sélectionnée."""

    blocs = []

    for bloc in config["maps"][nom_map]["blocs"]:
        x, y, largeur, hauteur = bloc

        rectangle = pygame.Rect(x, y, largeur, hauteur)

        blocs.append(rectangle)

    return blocs


def afficher_blocs(ecran, blocs, config):
    """Affiche tous les blocs de la map."""

    couleur = config["couleurs"]["bloc"]
    bordure = config["couleurs"]["bordure_bloc"]

    for bloc in blocs:
        pygame.draw.rect(ecran, couleur, bloc)
        pygame.draw.rect(ecran, bordure, bloc, 2)



def choisir_map(config):
    """Permet de choisir une map ou une map aléatoire."""

    maps = list(config["maps"].keys())

    print("\n===== CHOIX DE LA MAP =====")
    print("0 - Map aléatoire")

    for i in range(len(maps)):
        nom = config["maps"][maps[i]]["nom"]
        print(f"{i + 1} - {nom}")

    while True:
        choix = input("\nVotre choix : ")

        if choix == "0":
            return random.choice(maps)

        if choix.isdigit():
            numero = int(choix)

            if 1 <= numero <= len(maps):
                return maps[numero - 1]

        print("Choix invalide. Réessayez.")



def afficher_environnement(ecran, sol, blocs, config):
    """Affiche tous les éléments de l'environnement."""

    afficher_fond(ecran, config)
    afficher_sol(ecran, sol, config)
    afficher_blocs(ecran, blocs, config)

