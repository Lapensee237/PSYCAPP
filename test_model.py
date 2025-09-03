import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')
django.setup()
from PSYCAPP.models import Patient, DonneesPsychologiques, SuggestionsIA, Medecin, RendezVous
from django.contrib.auth.models import User
try:
    u = User.objects.get(username='testuser2')
except User.DoesNotExist:
    u = User.objects.create_user(username='testuser2', email='test2@example.com', password='password', first_name='Test', last_name='Patient')
p, created = Patient.objects.get_or_create(user=u, defaults={'date_naissance':'2000-01-01', 'telephone':'1234567890', 'adresse':'Test Addr'})
DonneesPsychologiques.objects.filter(patient=p).delete()
d = DonneesPsychologiques.objects.create(patient=p, date='2024-01-01', anxiete=5, stress=4, depression=3, energie=7, motivation=8, note_additionnelle='Note test')
print(d)
s = SuggestionsIA.objects.create(donnees_psychologiques=d, suggestion='Suggestion test IA')
print(s)
try:
    um = User.objects.get(username='testmedecin')
except User.DoesNotExist:
    um = User.objects.create_user(username='testmedecin', email='medecin@example.com', password='password', first_name='Test', last_name='Medecin')
m, created = Medecin.objects.get_or_create(user=um, defaults={'specialite':'Psychologie', 'telephone':'0987654321', 'adresse':'Adresse Medecin'})
import datetime
rv = RendezVous.objects.create(patient=p, medecin=m, date=datetime.date(2024, 10, 1), heure=datetime.time(14, 0), statut='CONFIRME', note='Note test rendez-vous')
print(rv)