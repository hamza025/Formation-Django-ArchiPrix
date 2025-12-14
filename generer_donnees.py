import os
import django
import random
from django.utils import timezone
from datetime import date

# Configuration de l'environnement (si exécuté hors du shell)
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'archiprix.settings')
django.setup()

from django.contrib.auth.models import User, Group
from concours.models import Architecte, Conception, Evaluation

def run():
    print("--- Démarrage de la génération de données ---")

    # 1. Nettoyage
    print("Nettoyage des anciennes données...")
    Evaluation.objects.all().delete()
    Conception.objects.all().delete()
    Architecte.objects.all().delete()
    # Attention : on supprime les users non-admin pour ne pas casser votre superuser
    User.objects.filter(is_superuser=False).delete()

    # 2. Création des Experts (Jury)
    print("Création des experts...")
    experts = []
    for i in range(1, 4):
        user = User.objects.create_user(
            username=f'expert{i}',
            email=f'expert{i}@dtp.dz',
            password='pass',
            first_name='Expert',
            last_name=f'Jury {i}'
        )
        experts.append(user)

    # 3. Création des Architectes (1 par Wilaya demandée)
    print("Création des architectes...")
    data_archis = [
        ('amine', 'Amine', 'Zarouri', 'Constantine', '25001'),
        ('nora', 'Nora', 'Mebarki', 'Sétif', '19001'),
        ('karim', 'Karim', 'Benaissa', 'Oran', '31001'),
        ('sofiane', 'Sofiane', 'Djerad', 'Ouargla', '30001'),
        ('lydia', 'Lydia', 'Cherifi', 'Alger', '16001'),
    ]
    
    architectes_objs = []
    
    for username, prenom, nom, wilaya, nin in data_archis:
        user = User.objects.create_user(
            username=username,
            email=f'{username}@archi.dz',
            password='pass',
            first_name=prenom,
            last_name=nom
        )
        archi = Architecte.objects.create(
            user=user,
            nin=nin,
            diplome="Architecte d'État",
            wilaya_exercice=wilaya,
            telephone="0550123456",
            date_naissance=date(1985, 1, 15)  # AJOUT : Date obligatoire
        )
        architectes_objs.append(archi)

    # 4. Création des Conceptions (Projets localisés)
    print("Création des conceptions...")
    projets_data = [
        ("Clinique Spécialisée El-Bey", "PUBLIC", "Constantine", "Une structure de santé moderne sur le plateau Mansourah, intégrant des espaces verts pour le bien-être des patients."),
        ("Centre Commercial Park Mall", "URBAIN", "Sétif", "Un complexe multifonctionnel alliant commerce, loisirs et bureaux au cœur de la ville de Sétif."),
        ("Résidence Vue sur Mer", "HABITAT", "Oran", "Ensemble résidentiel haut standing avec une conception bioclimatique face à la baie d'Oran."),
        ("Ksar Touristique des Dunes", "PATRIMOINE", "Ouargla", "Projet de valorisation de l'architecture de terre avec des techniques de construction ancestrales du sud."),
        ("Musée d'Art Contemporain", "PUBLIC", "Alger", "Réhabilitation d'une friche industrielle en espace d'exposition et de création artistique aux Sablettes.")
    ]

    conceptions_objs = []

    for i, (titre, secteur, lieu, desc) in enumerate(projets_data):
        archi = architectes_objs[i % len(architectes_objs)]
        
        projet = Conception.objects.create(
            architecte=archi,
            intitule=titre,
            secteur=secteur,
            lieu_realisation=lieu,
            description=desc,
            # AJOUT : Chemins fictifs pour éviter l'erreur NOT NULL sur les fichiers
            # Note : Les fichiers n'existeront pas physiquement sur le disque,
            # donc l'affichage de l'image sera cassé dans le template (ce qui est normal pour un test de données)
            image_principale="conceptions/images/placeholder.jpg",
            fichier_motivation="conceptions/dossiers/motivation.pdf"
        )
        conceptions_objs.append(projet)

    # 5. Création des Évaluations (Notes)
    print("Notation des projets par les experts...")
    for projet in conceptions_objs:
        for expert in random.sample(experts, 2):
            note = random.randint(12, 19)
            Evaluation.objects.create(
                conception=projet,
                expert=expert,
                note=note,
                remarque="Conception intéressante, respecte bien le cahier des charges." if note > 15 else "Bonne initiative mais manque de détails techniques."
            )

    print("--- Terminée avec succès ! ---")
    print(f"Créé : {len(architectes_objs)} Architectes, {len(conceptions_objs)} Projets, {Evaluation.objects.count()} Évaluations.")
    print("Mots de passe par défaut : 'pass'")

# Appel direct
run()
