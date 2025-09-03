import requests
import json
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')
django.setup()

from django.contrib.auth.models import User
from PSYCAPP.models import Patient

# Configuration
BASE_URL = 'http://127.0.0.1:8000/scan-quotidien/donnees-psychologiques/'
LOGIN_URL = 'http://127.0.0.1:8000/accounts/login/'
USERNAME = 'test@example.com'
PASSWORD = 'testpassword123'

# Créer un utilisateur de test si nécessaire
try:
    user = User.objects.get(username=USERNAME)
except User.DoesNotExist:
    user = User.objects.create_user(USERNAME, USERNAME, PASSWORD)
    user.first_name = 'Test'
    user.last_name = 'Patient'
    user.save()
    Patient.objects.create(user=user, date_naissance='1990-01-01', adresse='Test Address', telephone='123456789')

# Données à envoyer
payload = {
    'anxiete': 5,
    'stress': 3,
    'depression': 2,
    'energie': 7,
    'motivation': 6,
    'note_additionnelle': 'Test note'
}

# Session pour maintenir l'authentification
session = requests.Session()

# Obtenir le token CSRF
response = session.get(LOGIN_URL)
print('GET Login Status:', response.status_code)
print('GET Login Response:', response.text[:500])  # Affiche les 500 premiers caractères pour débogage
import re
csrf_match = re.search(r"name=[\"']csrfmiddlewaretoken[\"'] value=[\"']([^\"']+)[\"']", response.text)
if csrf_match:
    csrf_token = csrf_match.group(1)
else:
    csrf_token = None
print('Extracted CSRF Token:', csrf_token)

# Login
login_data = {
    'username': USERNAME,
    'password': PASSWORD,
    'csrfmiddlewaretoken': csrf_token
}
headers = {'Referer': LOGIN_URL}
response = session.post(LOGIN_URL, data=login_data, headers=headers)
csrf_match = re.search(r"name=[\"']csrfmiddlewaretoken[\"'] value=[\"']([^\"']+)[\"']", response.text)
if csrf_match:
    csrf_token = csrf_match.group(1)
print('Extracted Post-Login CSRF Token:', csrf_token)
print('POST Login Status:', response.status_code)
print('POST Login Response:', response.text[:500])  # Affiche les 500 premiers caractères pour débogage
if response.status_code != 200 and response.status_code != 302:
    print('Échec de la connexion:', response.status_code)
    print(response.text)
    exit(1)

# Envoyer les données psychologiques
headers = {'Content-Type': 'application/json', 'X-CSRFToken': csrf_token, 'Referer': 'http://127.0.0.1:8000/'}
print('Headers for POST:', headers)
response = session.post(BASE_URL, json=payload, headers=headers)
print('POST API Status:', response.status_code)
print('POST API Response:', response.text)
if response.status_code == 201:
    data = response.json()
    donnees_id = data['id']
    from PSYCAPP.models import SuggestionsIA
    try:
        suggestion = SuggestionsIA.objects.get(donnees_psychologiques_id=donnees_id)
        print('Generated Suggestion:', suggestion.suggestion)
    except SuggestionsIA.DoesNotExist:
        print('No suggestion generated for this data entry.')