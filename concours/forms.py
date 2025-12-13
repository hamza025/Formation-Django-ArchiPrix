from django import forms
from .models import Conception

class ConceptionForm(forms.ModelForm):
    class Meta:
        model = Conception
        # Liste des champs à afficher à l'utilisateur
        fields = [
            'intitule',
            'secteur',
            'lieu_realisation',
            'description',
            'image_principale',
            'fichier_motivation'
        ]
        
        # Personnalisation de l'affichage (Bootstrap 5)
        widgets = {
            'intitule': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Résidence des Pins'
            }),
            'secteur': forms.Select(attrs={
                'class': 'form-select'
            }),
            'lieu_realisation': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ex: Oran Centre'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Décrivez les points forts de votre projet...'
            }),
            'image_principale': forms.FileInput(attrs={
                'class': 'form-control'
            }),
            'fichier_motivation': forms.FileInput(attrs={
                'class': 'form-control'
            }),
        }
        
        # Libellés personnalisés (Labels)
        labels = {
            'image_principale': 'Photo principale (JPG/PNG)',
            'fichier_motivation': 'Dossier technique & Motivation (PDF)'
        }
