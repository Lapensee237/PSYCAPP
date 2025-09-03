# Importation des modules nécessaires
from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

# Modèle Patient héritant de l'utilisateur Django
class Patient(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    date_naissance = models.DateField(blank=True, null=True)
    telephone = models.CharField(max_length=15, blank=True)
    adresse = models.TextField(blank=True)

    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name}"

# Modèle pour le scan quotidien du patient
class ScanQuotidien(models.Model):
    NIVEAUX_HUMEUR = [
        (1, 'Très mauvaise'),
        (2, 'Mauvaise'),
        (3, 'Moyenne'),
        (4, 'Bonne'),
        (5, 'Très bonne')
    ]

    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='scans')
    date = models.DateField(auto_now_add=True)
    humeur = models.IntegerField(choices=NIVEAUX_HUMEUR)
    motivation = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text='Niveau de motivation sur une échelle de 1 à 10'
    )
    qualite_sommeil = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text='Qualité du sommeil sur une échelle de 1 à 10'
    )
    niveau_stress = models.IntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(10)],
        help_text='Niveau de stress sur une échelle de 1 à 10'
    )
    note_additionnelle = models.TextField(blank=True)
    
    class Meta:
        ordering = ['-date']
        unique_together = ['patient', 'date']

    def __str__(self):
        return f"Scan du {self.date} - {self.patient}"



class DonneesPsychologiques(models.Model):
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='donnees_psychologiques')
    date = models.DateField(auto_now_add=True)
    anxiete = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], help_text='Niveau d\'anxiété sur une échelle de 1 à 10')
    stress = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], help_text='Niveau de stress sur une échelle de 1 à 10')
    depression = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], help_text='Niveau de dépression sur une échelle de 1 à 10')
    energie = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], help_text='Niveau d\'énergie sur une échelle de 1 à 10')
    motivation = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(10)], help_text='Niveau de motivation sur une échelle de 1 à 10')
    note_additionnelle = models.TextField(blank=True)

    class Meta:
        ordering = ['-date']
        unique_together = ['patient', 'date']

    def __str__(self):
        return f"Données psychologiques du {self.date} - {self.patient}"


class SuggestionsIA(models.Model):
    donnees_psychologiques = models.ForeignKey(DonneesPsychologiques, on_delete=models.CASCADE, related_name='suggestions')
    suggestion = models.TextField()
    date = models.DateField(auto_now_add=True)

    def __str__(self):
        return f"Suggestion pour {self.donnees_psychologiques} - {self.date}"


class Medecin(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    specialite = models.CharField(max_length=100, blank=True)
    telephone = models.CharField(max_length=15, blank=True)
    adresse = models.TextField(blank=True)
    numero_ordre = models.CharField(max_length=50, blank=True)
    statut_licence = models.CharField(max_length=50, blank=True)
    diplome = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Dr. {self.user.first_name} {self.user.last_name} - {self.specialite}"

class RendezVous(models.Model):
    STATUTS = [
        ('CONFIRME', 'Confirmé'),
        ('ANNULE', 'Annulé'),
        ('EN_ATTENTE', 'En attente'),
    ]
    patient = models.ForeignKey(Patient, on_delete=models.CASCADE, related_name='rendezvous_patient')
    medecin = models.ForeignKey(Medecin, on_delete=models.CASCADE, related_name='rendezvous_medecin')
    date = models.DateField()
    heure = models.TimeField()
    statut = models.CharField(max_length=20, choices=STATUTS, default='EN_ATTENTE')
    note = models.TextField(blank=True)

    class Meta:
        ordering = ['-date', '-heure']

    def __str__(self):
        return f"Rendez-vous {self.date} {self.heure} - {self.patient} avec {self.medecin}"

class Message(models.Model):
    sender = models.ForeignKey(User, related_name='sent_messages', on_delete=models.CASCADE)
    recipient = models.ForeignKey(User, related_name='received_messages', on_delete=models.CASCADE)
    content = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['timestamp']

    def __str__(self):
        return f"Message de {self.sender} à {self.recipient} le {self.timestamp}"

# TODO: Créer les modèles suivants :
# - DossierMedical: pour stocker les informations médicales des patients
