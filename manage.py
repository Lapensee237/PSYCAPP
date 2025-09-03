#!/usr/bin/env python
"""Utilitaire en ligne de commande de Django pour les tâches administratives.

Ce script est le point d'entrée principal pour gérer le projet Django.
Il permet d'exécuter diverses commandes comme :
- runserver : démarrer le serveur de développement
- migrate : appliquer les migrations de base de données
- createsuperuser : créer un administrateur
- collectstatic : collecter les fichiers statiques
"""

# Importation des modules système nécessaires
import os  # Pour la gestion des variables d'environnement
import sys  # Pour la gestion des arguments de ligne de commande


def main():
    """Fonction principale pour exécuter les tâches administratives.
    
    Cette fonction :
    1. Configure le module de paramètres Django
    2. Vérifie que Django est correctement installé
    3. Exécute la commande spécifiée en argument
    """
    # Configuration du module de paramètres Django
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')
    
    try:
        # Tentative d'importation du module de gestion des commandes Django
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        # En cas d'échec, affiche un message d'erreur explicatif
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    execute_from_command_line(sys.argv)


# Point d'entrée du script
# N'exécute la fonction main() que si le script est exécuté directement
if __name__ == '__main__':
    main()
