# Importation des modules Django nécessaires
from django.contrib import admin  # Pour l'interface d'administration
from django.urls import path, include  # Pour la définition des routes URL
from django.contrib.auth import views as auth_views  # Pour les vues d'authentification
from PSYCAPP import views  # Import des vues de notre application

# Configuration des URLs du projet
# Chaque URL est associée à une vue spécifique qui gère le traitement de la requête
urlpatterns = [
    # URLs d'authentification Django
    path('accounts/login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(next_page='landing'), name='logout'),
    
    # Interface d'administration Django (réservée aux administrateurs)
    path('admin/', admin.site.urls),

    # Page d'accueil - première page vue par les utilisateurs
    path('', views.landing, name='landing'),

    # Page des fonctionnalités - présentation détaillée de PSYCAPP
    path('features/', views.features, name='features'),

    # Page d'accueil principale après la landing page
    path('home/', views.welcome, name='welcome'),

    # Routes pour l'authentification des patients
    path('login/', views.login_view, name='login_view'),  # Connexion patient
    path('register/patient/', views.register_patient, name='register_patient'),  # Inscription patient

    # Routes pour l'authentification des médecins
    path('login/doctor/', views.login_doctor, name='login_doctor'),  # Connexion médecin
    path('register/doctor/', views.register_doctor, name='register_doctor'),  # Inscription médecin
    
    # Include PSYCAPP URLs
    path('scan-quotidien/', include('PSYCAPP.urls')),
]
