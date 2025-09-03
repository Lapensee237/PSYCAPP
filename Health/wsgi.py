"""
WSGI config for Health project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/5.2/howto/deployment/wsgi/
"""

# Importation des modules nécessaires
import os

# Importation de la fonction WSGI de Django
# WSGI (Web Server Gateway Interface) est le standard Python pour les applications web
from django.core.wsgi import get_wsgi_application

# Configuration du module de paramètres Django
# Cette ligne indique à Django où trouver les paramètres de l'application
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')

# Création de l'application WSGI
# Cette variable sera utilisée par le serveur web (comme Apache ou Nginx)
# pour communiquer avec notre application Django
application = get_wsgi_application()
