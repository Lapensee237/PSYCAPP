from django.urls import path
from . import views

# Configuration des URLs de l'application PSYCAPP
urlpatterns = [
    # URL pour le scan quotidien
    path('', views.scan_quotidien, name='scan_quotidien'),
    path('donnees-psychologiques/', views.DonneesPsychologiquesAPIView.as_view(), name='donnees_psychologiques'),
    path('patient-data/', views.PatientDataAPIView.as_view(), name='patient_data_list'),
    path('patient-data/<int:patient_id>/', views.PatientDataAPIView.as_view(), name='patient_data_detail'),
    path('dashboard/', views.patient_dashboard, name='patient_dashboard'),
    path('profile/', views.profile, name='profile'),
    path('messages/', views.messages, name='messages'),
    path('appointments/', views.appointments, name='appointments'),
    path('doctor_dashboard/', views.doctor_dashboard, name='doctor_dashboard'),
    path('doctor_appointments/', views.doctor_appointments, name='doctor_appointments'),
    path('patient/<int:patient_id>/', views.patient_detail, name='patient_detail'),
]