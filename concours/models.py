from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator, MaxValueValidator

class Architecte(models.Model):
    """
    Profil de l'architecte candidat.
    Lié à un compte utilisateur Django standard pour la connexion.
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, verbose_name="Compte Utilisateur")
    nin = models.CharField(max_length=20, unique=True, verbose_name="Numéro d'Identification Nationale (NIN)")
    date_naissance = models.DateField(verbose_name="Date de naissance")
    diplome = models.CharField(max_length=100, verbose_name="Intitulé du Diplôme")
    wilaya_exercice = models.CharField(max_length=50, verbose_name="Wilaya d'exercice")
    telephone = models.CharField(max_length=15, verbose_name="Téléphone")

    def __str__(self):
        return f"Arch. {self.user.last_name} {self.user.first_name}"

class Conception(models.Model):
    """
    Le dossier de candidature soumis par l'architecte.
    """
    SECTEURS = [
        ('HABITAT', 'Habitat & Logement'),
        ('PUBLIC', 'Équipement Public (École, Hôpital...)'),
        ('URBAIN', 'Aménagement Urbain'),
        ('PATRIMOINE', 'Restauration du Patrimoine'),
    ]

    architecte = models.ForeignKey(Architecte, on_delete=models.CASCADE, related_name="conceptions")
    intitule = models.CharField(max_length=200, verbose_name="Intitulé du projet")
    secteur = models.CharField(max_length=20, choices=SECTEURS, verbose_name="Secteur d'activité")
    lieu_realisation = models.CharField(max_length=200, verbose_name="Lieu de réalisation")
    description = models.TextField(verbose_name="Description détaillée")
    
    # Fichiers joints
    image_principale = models.ImageField(upload_to='conceptions/images/', verbose_name="Image de présentation")
    fichier_motivation = models.FileField(upload_to='conceptions/dossiers/', verbose_name="Lettre de motivation (PDF)")
    
    date_soumission = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.intitule} ({self.secteur})"

class Evaluation(models.Model):
    """
    La note donnée par un expert à une conception.
    """
    conception = models.ForeignKey(Conception, on_delete=models.CASCADE, related_name="evaluations")
    expert = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Expert évaluateur")
    
    # Barème sur 20
    note = models.IntegerField(
        validators=[MinValueValidator(0), MaxValueValidator(20)],
        verbose_name="Note /20"
    )
    remarque = models.TextField(verbose_name="Remarques de l'expert", blank=True)
    date_evaluation = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Note: {self.note}/20 pour {self.conception.intitule}"
