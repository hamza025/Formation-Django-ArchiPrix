from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Conception, Architecte, Evaluation

# --- FORMULAIRE 1 : DEPOT DE CANDIDATURE ---
class ConceptionForm(forms.ModelForm):
    class Meta:
        model = Conception
        fields = [
            'intitule', 'secteur', 'lieu_realisation',
            'description', 'image_principale', 'fichier_motivation'
        ]
        
        widgets = {
            'intitule': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Résidence El-Bahia'}),
            'secteur': forms.Select(attrs={'class': 'form-select'}),
            'lieu_realisation': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4}),
            'image_principale': forms.FileInput(attrs={'class': 'form-control'}),
            'fichier_motivation': forms.FileInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'image_principale': 'Photo de la maquette ou du site (Image)',
            'fichier_motivation': 'Dossier technique complet (PDF)'
        }

# --- FORMULAIRE 2 : INSCRIPTION ARCHITECTE ---
class InscriptionArchitecteForm(UserCreationForm):
    """
    Formulaire hybride qui crée à la fois :
    1. Un User Django (Login/Pass)
    2. Un Architecte (Données métier)
    """
    # Champs User standard
    first_name = forms.CharField(label="Prénom", widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(label="Nom", widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(label="Email", widget=forms.EmailInput(attrs={'class': 'form-control'}))

    # Champs Architecte (Métier)
    nin = forms.CharField(label="N° Ordre (NIN)", widget=forms.TextInput(attrs={'class': 'form-control'}))
    
    # AJOUT : Champ Date de naissance avec widget 'date'
    date_naissance = forms.DateField(
        label="Date de naissance",
        widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'})
    )
    
    diplome = forms.CharField(label="Diplôme obtenu", widget=forms.TextInput(attrs={'class': 'form-control'}))
    wilaya_exercice = forms.CharField(label="Wilaya d'exercice", widget=forms.TextInput(attrs={'class': 'form-control'}))
    telephone = forms.CharField(label="Téléphone", widget=forms.TextInput(attrs={'class': 'form-control'}))

    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + ('first_name', 'last_name', 'email')

    def save(self, commit=True):
        # 1. On sauvegarde l'utilisateur (création en BDD)
        user = super().save(commit=True)
        
        # 2. On crée le profil Architecte lié à cet utilisateur
        architecte = Architecte(
            user=user,
            nin=self.cleaned_data['nin'],
            date_naissance=self.cleaned_data['date_naissance'], # Sauvegarde de la date
            diplome=self.cleaned_data['diplome'],
            wilaya_exercice=self.cleaned_data['wilaya_exercice'],
            telephone=self.cleaned_data['telephone']
        )
        
        if commit:
            architecte.save()
            
        return user

# --- FORMULAIRE 3 : NOTATION EXPERT ---
class EvaluationForm(forms.ModelForm):
    class Meta:
        model = Evaluation
        fields = ['note', 'remarque']
        
        widgets = {
            'note': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'max': 20, 'placeholder': 'Note /20'}),
            'remarque': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Appréciations du jury...'}),
        }
