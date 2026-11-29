#!/usr/bin/env python3
import pygame

from src import mario_tools, environnement
from src.config import charger_config


def gerer_evenements():
    """Gère les événements du jeu."""

    for evenement in pygame.event.get():
        if evenement.type == pygame.QUIT:
            return False

    return True


def main():
    # Chargement de la configuration
    config = charger_config()

    # Sélection de la map
    nom_map = environnement.choisir_map(config)

    print("Map sélectionnée :", config["maps"][nom_map]["nom"])

    # Initialisation de Pygame
    pygame.init()

    largeur = config["fenetre"]["largeur"]
    hauteur = config["fenetre"]["hauteur"]
    fps = config["fenetre"]["fps"]

    ecran = pygame.display.set_mode((largeur, hauteur))
    pygame.display.set_caption(config["fenetre"]["titre"])

    horloge = pygame.time.Clock()

    # Création des éléments

    en_cours = True
    mario = mario_tools.creer_mario(config)
    sol = environnement.creer_sol(config)
    blocs = environnement.creer_blocs(config, nom_map)
    
    # Toutes les surfaces solides du jeu
    obstacles = [sol] + blocs
    
    # État initial de Mario
    direction = "droite"
    vitesse_y = 0

    
    while en_cours:
    
        # 1. Gestion des événements
        en_cours = gerer_evenements()
    
        if not en_cours:
            break
    
        # 2. Mise à jour du personnage
        direction, vitesse_y = mario_tools.deplacer_mario(
            mario,
            direction,
            vitesse_y,
            obstacles,
            config
        )
    
        # 3. Affichage de l'environnement
        environnement.afficher_environnement(
            ecran, sol, blocs, config
        )
    
        # 4. Affichage de Mario
        mario_tools.afficher_mario(
            ecran, mario,  config
        )
    
        pygame.display.flip()
    
        horloge.tick(fps)


if __name__ == '__main__':
    main()
