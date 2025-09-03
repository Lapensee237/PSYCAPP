import os
import django
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'Health.settings')
django.setup()

from django.contrib.auth.models import User
from PSYCAPP.models import Patient, Medecin, Message

# Créer un utilisateur de test pour le patient
user_patient, created = User.objects.get_or_create(username='testpatient', defaults={'password': 'testpass'})
if created:
    user_patient.set_password('testpass')
    user_patient.save()
patient, created = Patient.objects.get_or_create(user=user_patient, defaults={'date_naissance': '1990-01-01', 'telephone': '123456789', 'adresse': 'Adresse test'})
print("Patient créé ou récupéré")

# Créer un utilisateur de test pour le médecin
user_medecin, created = User.objects.get_or_create(username='testmedecin', defaults={'password': 'testpass'})
if created:
    user_medecin.set_password('testpass')
    user_medecin.save()
medecin, created = Medecin.objects.get_or_create(user=user_medecin, defaults={'specialite': 'Psychologie', 'telephone': '987654321', 'adresse': 'Cabinet test'})
print("Médecin créé ou récupéré")

# Créer un utilisateur pour l'IA
user_ia, created = User.objects.get_or_create(username='ia', defaults={'password': 'iapass'})
if created:
    user_ia.set_password('iapass')
    user_ia.save()
print("Utilisateur IA créé ou récupéré")

# Créer un message de test du patient au médecin
message1 = Message.objects.create(sender=user_patient, recipient=user_medecin, content="Bonjour docteur, j'ai une question.")
print("Message du patient au médecin créé")

# Créer un message de test du médecin à l'IA
message2 = Message.objects.create(sender=user_medecin, recipient=user_ia, content="IA, analyse cette donnée.")
print("Message du médecin à l'IA créé")

# Créer un message de test de l'IA au patient
message3 = Message.objects.create(sender=user_ia, recipient=user_patient, content="Suggestion: Pratiquez la méditation.")
print("Message de l'IA au patient créé")
print("Test du modèle Message terminé avec succès")