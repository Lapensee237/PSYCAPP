# Importation du module de configuration des applications Django
from django.apps import AppConfig


class PsycappConfig(AppConfig):
    """Configuration de l'application PSYCAPP.
    
    Cette classe définit les paramètres de base de l'application PSYCAPP,
    notamment le type de champ automatique pour les clés primaires et
    le nom de l'application.
    """
    # Définition du type de champ automatique pour les clés primaires
    default_auto_field = 'django.db.models.BigAutoField'
    # Nom de l'application tel qu'il doit être référencé dans le projet
    name = 'PSYCAPP'
