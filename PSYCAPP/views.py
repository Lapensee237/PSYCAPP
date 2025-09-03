# Importation des modules Django nécessaires
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import ScanQuotidien, Patient, DonneesPsychologiques, SuggestionsIA, Medecin, RendezVous
from .forms import DonneesPsychologiquesForm
from datetime import date
from django.db.models import Q
from .models import Message
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication
from django.views.decorators.csrf import csrf_exempt
from django.utils.decorators import method_decorator

# Définition des vues de l'application PSYCAPP

def landing(request):
    """Vue pour afficher la page de bienvenue initiale.
    Cette page est la première que les utilisateurs voient en arrivant sur le site.
    Elle présente brièvement PSYCAPP et permet d'accéder aux autres pages."""
    return render(request, 'landing.html')

def welcome(request):
    """Vue pour afficher la page d'accueil principale.
    Cette page contient les widgets d'inscription pour les patients et les médecins,
    permettant aux utilisateurs de choisir leur type de compte."""
    return render(request, 'welcome.html')

def features(request):
    """Vue pour afficher la page des fonctionnalités de PSYCAPP.
    Cette page présente en détail les principales fonctionnalités offertes par
    l'application, comme la communication directe, le suivi des patients, etc."""
    return render(request, 'features.html')

@login_required
def scan_quotidien(request):
    # Vérifier si l'utilisateur est un patient
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, "Accès réservé aux patients.")
        return redirect('accueil')
    
    # Vérifier si un scan a déjà été fait aujourd'hui
    scan_aujourdhui = ScanQuotidien.objects.filter(
        patient=patient,
        date=date.today()
    ).first()
    
    if scan_aujourdhui:
        messages.info(request, "Vous avez déjà effectué votre scan quotidien aujourd'hui.")
        return redirect('tableau_bord_patient')
    
    if request.method == 'POST':
        # Créer un nouveau scan
        scan = ScanQuotidien.objects.create(
            patient=patient,
            humeur=request.POST.get('humeur'),
            motivation=request.POST.get('motivation'),
            qualite_sommeil=request.POST.get('qualite_sommeil'),
            niveau_stress=request.POST.get('niveau_stress'),
            note_additionnelle=request.POST.get('note_additionnelle', '')
        )
        
        messages.success(request, "Votre scan quotidien a été enregistré avec succès.")
        return redirect('tableau_bord_patient')
    
    return render(request, 'scan_quotidien.html')

def login_view(request):
    """Vue pour gérer la connexion des patients.
    Traite à la fois l'affichage du formulaire (GET) et la soumission (POST).
    
    Args:
        request: La requête HTTP entrante
    Returns:
        GET: Le formulaire de connexion
        POST: Redirection vers l'accueil après authentification
    """
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('patient_dashboard')
        else:
            messages.error(request, 'Identifiants incorrects.')
    return render(request, 'login.html')

def register_patient(request):
    """Vue pour gérer l'inscription des patients.
    Gère l'affichage du formulaire et le traitement des données d'inscription.
    
    Args:
        request: La requête HTTP entrante
    Returns:
        GET: Le formulaire d'inscription
        POST: Redirection vers la connexion après inscription réussie
    """
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email')
        telephone = request.POST.get('telephone')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm-password')
        if password != confirm_password:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
            return render(request, 'register_patient.html')
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Cet email est déjà utilisé.')
            return render(request, 'register_patient.html')
        user = User.objects.create_user(username=email, email=email, password=password, first_name=prenom, last_name=nom)
        Patient.objects.create(user=user, telephone=telephone)
        messages.success(request, 'Inscription réussie ! Vous pouvez maintenant vous connecter.')
        return redirect('login_view')
    return render(request, 'register_patient.html')

def login_doctor(request):
    """Vue pour gérer la connexion des médecins.
    Traite l'authentification spécifique aux comptes professionnels.
    
    Args:
        request: La requête HTTP entrante
    Returns:
        GET: Le formulaire de connexion médecin
        POST: Redirection vers l'accueil après authentification
    """
    if request.method == 'POST':
        email = request.POST.get('email_pro')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        if user is not None:
            login(request, user)
            return redirect('doctor_dashboard')
        else:
            messages.error(request, 'Identifiants incorrects.')
    return render(request, 'login_doctor.html')

def register_doctor(request):
    """Vue pour gérer l'inscription des médecins.
    Gère le formulaire d'inscription spécifique aux professionnels de santé.
    
    Args:
        request: La requête HTTP entrante
    Returns:
        GET: Le formulaire d'inscription médecin
        POST: Redirection vers la connexion après inscription réussie
    """
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        email = request.POST.get('email_pro')
        telephone = request.POST.get('telephone_pro')
        numero_ordre = request.POST.get('numero_ordre')
        statut_licence = request.POST.get('statut_licence')
        diplome = request.POST.get('diplome')
        specialite = request.POST.get('specialite')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm-password')
        if password != confirm_password:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
            return render(request, 'register_doctor.html')
        if User.objects.filter(username=email).exists():
            messages.error(request, 'Cet email est déjà utilisé.')
            return render(request, 'register_doctor.html')
        user = User.objects.create_user(username=email, email=email, password=password, first_name=prenom, last_name=nom)
        Medecin.objects.create(user=user, specialite=specialite, telephone=telephone)
        messages.success(request, 'Inscription réussie ! Vous pouvez maintenant vous connecter.')
        return redirect('login_doctor')
    return render(request, 'register_doctor.html')

@method_decorator(csrf_exempt, name='post')
class DonneesPsychologiquesAPIView(APIView):
    authentication_classes = [SessionAuthentication]
    # permission_classes = [IsAuthenticated]

    def post(self, request):
        try:
            patient = Patient.objects.get(user=request.user)
        except Patient.DoesNotExist:
            return Response({'error': 'Utilisateur non autorisé'}, status=status.HTTP_403_FORBIDDEN)

        data = request.data
        donnees = DonneesPsychologiques.objects.create(
            patient=patient,
            anxiete=data.get('anxiete'),
            stress=data.get('stress'),
            depression=data.get('depression'),
            energie=data.get('energie'),
            motivation=data.get('motivation'),
            note_additionnelle=data.get('note_additionnelle', '')
        )
        generate_suggestions(donnees)
        return Response({'message': 'Données psychologiques enregistrées avec succès', 'id': donnees.id}, status=status.HTTP_201_CREATED)

def generate_suggestions(donnees):
    suggestions = []
    if donnees.anxiete > 5:
        suggestions.append("Essayez des exercices de respiration profonde pour vous aider à vous détendre.")
    if donnees.stress > 5:
        suggestions.append("Prenez une pause et pratiquez la méditation pour réduire votre stress.")
    if donnees.depression > 5:
        suggestions.append("Parlez à un ami ou un proche pour partager vos sentiments.")
    if donnees.energie < 5:
        suggestions.append("Faites une courte promenade pour booster votre énergie.")
    if donnees.motivation < 5:
        suggestions.append("Fixez-vous un petit objectif réalisable aujourd'hui pour retrouver de la motivation.")
    if not suggestions:
        suggestions.append("Continuez vos bonnes habitudes, vous semblez en forme !")
    suggestion_text = " ".join(suggestions)
    SuggestionsIA.objects.create(
        donnees_psychologiques=donnees,
        suggestion=suggestion_text
    )


class PatientDataAPIView(APIView):
    authentication_classes = [SessionAuthentication]
    permission_classes = [IsAuthenticated]

    def get(self, request, patient_id=None):
        try:
            medecin = Medecin.objects.get(user=request.user)
        except Medecin.DoesNotExist:
            return Response({'error': 'Utilisateur non autorisé en tant que médecin'}, status=status.HTTP_403_FORBIDDEN)

        if patient_id:
            patient = get_object_or_404(Patient, id=patient_id)
            if not RendezVous.objects.filter(medecin=medecin, patient=patient).exists():
                return Response({'error': 'Vous n\'êtes pas assigné à ce patient'}, status=status.HTTP_403_FORBIDDEN)

            donnees = DonneesPsychologiques.objects.filter(patient=patient).order_by('-date')
            data = [
                {
                    'date': d.date,
                    'anxiete': d.anxiete,
                    'stress': d.stress,
                    'depression': d.depression,
                    'energie': d.energie,
                    'motivation': d.motivation,
                    'note_additionnelle': d.note_additionnelle,
                    'suggestions': [s.suggestion for s in d.suggestions.all()]
                } for d in donnees
            ]
            return Response(data)

        else:
            patients = Patient.objects.filter(rendezvous_patient__medecin=medecin).distinct()
            data = [{'id': p.id, 'name': f"{p.user.first_name} {p.user.last_name}"} for p in patients]
            return Response(data)


@login_required
def patient_dashboard(request):
    try:
        patient = Patient.objects.get(user=request.user)
    except Patient.DoesNotExist:
        messages.error(request, "Accès réservé aux patients.")
        return redirect('welcome')
    
    # Vérifier si des données ont déjà été soumises aujourd'hui
    today = date.today()
    already_submitted = DonneesPsychologiques.objects.filter(patient=patient, date__date=today).exists()
    
    if already_submitted:
        messages.info(request, "Vous avez déjà soumis vos données psychologiques aujourd'hui.")
    
    if request.method == 'POST' and not already_submitted:
        form = DonneesPsychologiquesForm(request.POST)
        if form.is_valid():
            donnees = form.save(commit=False)
            donnees.patient = patient
            donnees.save()
            generate_suggestions(donnees)
            messages.success(request, "Vos données psychologiques ont été enregistrées avec succès.")
            return redirect('patient_dashboard')
        else:
            messages.error(request, "Veuillez corriger les erreurs dans le formulaire.")
    else:
        form = DonneesPsychologiquesForm()
    
    # Récupérer les rendez-vous à venir
    appointments = RendezVous.objects.filter(patient=patient, date__gte=date.today()).order_by('date')
    
    # Récupérer les messages récents (assumant un modèle Message avec foreign key vers Patient)
    recent_messages = Message.objects.filter(Q(sender=request.user) | Q(receiver=request.user)).order_by('-timestamp')[:5]
    
    # Récupérer les suggestions récentes
    latest_donnees = DonneesPsychologiques.objects.filter(patient=patient).order_by('-date').first()
    suggestions = []
    if latest_donnees:
        suggestions = SuggestionsIA.objects.filter(donnees_psychologiques=latest_donnees).order_by('-date')
    
    context = {
        'form': form,
        'already_submitted': already_submitted,
        'patient_name': f"{patient.user.first_name} {patient.user.last_name}",
        'appointments': appointments,
        'recent_messages': recent_messages,
        'suggestions': suggestions
    }
    return render(request, 'patient_dashboard.html', context)

def profile(request):
    """Vue pour la page de profil."""
    return render(request, 'profile.html')

def messages(request):
    """Vue pour la page de messagerie."""
    return render(request, 'messages.html')

def appointments(request):
    """Vue pour la page de prise de rendez-vous."""
    return render(request, 'appointments.html')

@login_required
def doctor_dashboard(request):
    try:
        medecin = Medecin.objects.get(user=request.user)
    except Medecin.DoesNotExist:
        messages.error(request, "Accès réservé aux médecins.")
        return redirect('welcome')
    
    # Récupérer les patients assignés via les rendez-vous
    patients = Patient.objects.filter(rendezvous_patient__medecin=medecin).distinct()
    
    context = {
        'patients': patients
    }
    return render(request, 'doctor_dashboard.html', context)

@login_required
def doctor_appointments(request):
    try:
        Medecin.objects.get(user=request.user)
    except Medecin.DoesNotExist:
        messages.error(request, "Accès réservé aux médecins.")
        return redirect('welcome')
    # Logique pour afficher et gérer les RDV
    return render(request, 'doctor_appointments.html')

@login_required
def patient_detail(request, patient_id):
    try:
        medecin = Medecin.objects.get(user=request.user)
    except Medecin.DoesNotExist:
        messages.error(request, "Accès réservé aux médecins.")
        return redirect('welcome')
    
    patient = get_object_or_404(Patient, id=patient_id)
    if not RendezVous.objects.filter(medecin=medecin, patient=patient).exists():
        messages.error(request, "Vous n'êtes pas assigné à ce patient.")
        return redirect('doctor_dashboard')
    
    donnees = DonneesPsychologiques.objects.filter(patient=patient).order_by('-date')
    context = {
        'patient': patient,
        'donnees': donnees
    }
    return render(request, 'patient_detail.html', context)
