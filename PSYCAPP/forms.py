from django import forms
from .models import DonneesPsychologiques

class DonneesPsychologiquesForm(forms.ModelForm):
    class Meta:
        model = DonneesPsychologiques
        fields = ['anxiete', 'stress', 'depression', 'energie', 'motivation', 'note_additionnelle']
        widgets = {
            'anxiete': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'stress': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'depression': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'energie': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'motivation': forms.NumberInput(attrs={'min': 1, 'max': 10}),
            'note_additionnelle': forms.Textarea(attrs={'rows': 3}),
        }