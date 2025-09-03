import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')
django.setup()
import requests
from bs4 import BeautifulSoup
from django.contrib.auth.models import User
from PSYCAPP.models import Patient, Medecin, RendezVous, DonneesPsychologiques, SuggestionsIA
import datetime

# Configuration
BASE_URL = 'http://127.0.0.1:8000/'
LOGIN_URL = BASE_URL + 'accounts/login/'
API_LIST_URL = BASE_URL + 'scan-quotidien/patient-data/'
API_DETAIL_URL = BASE_URL + 'scan-quotidien/patient-data/{patient_id}/'

# Créer un utilisateur médecin de test
try:
    user_doctor = User.objects.create_user(username='testdoctor', password='password', email='doctor@example.com')
    medecin = Medecin.objects.create(user=user_doctor, specialite='Psychiatrie', telephone='123456789', adresse='Adresse test')
except:
    user_doctor = User.objects.get(username='testdoctor')
    medecin = Medecin.objects.get(user=user_doctor)

# Créer un utilisateur patient de test
try:
    user_patient = User.objects.create_user(username='testpatient', password='password', email='patient@example.com')
    patient = Patient.objects.create(user=user_patient, date_naissance=datetime.date(1990,1,1), telephone='987654321', adresse='Adresse patient')
except:
    user_patient = User.objects.get(username='testpatient')
    patient = Patient.objects.get(user=user_patient)

# Créer un rendez-vous pour assigner le patient au médecin
RendezVous.objects.get_or_create(patient=patient, medecin=medecin, date=datetime.date.today(), heure=datetime.time(10,0), statut='CONFIRME')

# Créer des données psychologiques de test
DonneesPsychologiques.objects.get_or_create(
    patient=patient,
    date=datetime.date.today(),
    anxiete=6, stress=4, depression=3, energie=7, motivation=5, note_additionnelle='Test note'
)

# Session pour maintenir les cookies
session = requests.Session()

# Obtenir le token CSRF de la page de login
response = session.get(LOGIN_URL)
print(f'GET login status: {response.status_code}')

soup = BeautifulSoup(response.text, 'html.parser')
csrf_token = soup.find('input', {'name': 'csrfmiddlewaretoken'})['value']
print(f'CSRF token: {csrf_token}')

# Données de login pour le médecin
login_data = {
    'csrfmiddlewaretoken': csrf_token,
    'username': 'testdoctor',
    'password': 'password'
}

# Effectuer le login
response = session.post(LOGIN_URL, data=login_data, headers={'Referer': LOGIN_URL})
print(f'POST login status: {response.status_code}')

# Vérifier la liste des patients
response = session.get(API_LIST_URL)
print(f'GET patient list status: {response.status_code}')
print(f'Response content: {response.text}')
try:
    print(response.json())
except Exception as e:
    print(f'Error parsing JSON: {e}')

# Vérifier les données détaillées du patient
response = session.get(API_DETAIL_URL.format(patient_id=patient.id))
print(f'GET patient detail status: {response.status_code}')
print(f'Response content: {response.text}')
try:
    print(response.json())
except Exception as e:
    print(f'Error parsing JSON: {e}')

# Test d'accès non autorisé (sans patient_id invalide ou non assigné)
response = session.get(API_DETAIL_URL.format(patient_id=999))
print(f'GET unauthorized patient detail status: {response.status_code}')
print(f'Response content: {response.text}')
try:
    print(response.json())
except Exception as e:
    print(f'Error parsing JSON: {e}')

print(response.json() if response.status_code == 403 else 'Unexpected response')