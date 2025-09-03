"""
ASGI config for Health project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/asgi/
"""

# Importation des modules nécessaires
import os

# Importation de la fonction ASGI de Django
from django.core.asgi import get_asgi_application

# Configuration du module de paramètres Django
# Ceci permet à l'application de trouver ses paramètres de configuration
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')

# Création de l'application ASGI
# Cette variable sera utilisée par le serveur ASGI pour communiquer avec notre application
application = get_asgi_application()
