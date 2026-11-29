from pathlib import Path
import yaml


def charger_config():
    """Charge les paramètres du jeu depuis le fichier YAML."""

    chemin = Path(__file__).resolve().parent.parent / "config.yaml"

    with open(chemin, "r", encoding="utf-8") as fichier:
        config = yaml.safe_load(fichier)

    return config

