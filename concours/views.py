from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages  # Module pour les notifications (Flash messages)
from .models import Conception, Architecte
from .forms import ConceptionForm

# --- VUES PUBLIQUES (Lecture seule - Jour 2) ---

def home(request):
    """
    Page d'accueil du site.
    Affiche les 3 dernières conceptions soumises en vitrine.
    """
    # On récupère les 3 derniers projets par date décroissante
    dernieres_conceptions = Conception.objects.order_by('-date_soumission')[:3]
    
    return render(request, 'concours/home.html', {
        'conceptions': dernieres_conceptions
    })

def liste_projets(request):
    """
    Affiche la liste complète des projets pour que le public puisse naviguer.
    """
    projets = Conception.objects.all().order_by('-date_soumission')
    
    return render(request, 'concours/liste.html', {
        'projets': projets
    })

def detail_projet(request, pk):
    """
    Affiche le détail complet d'un projet spécifique.
    Si l'ID (pk) n'existe pas, renvoie une erreur 404 automatiquement.
    """
    projet = get_object_or_404(Conception, pk=pk)
    
    return render(request, 'concours/detail.html', {
        'projet': projet
    })

# --- VUES INTERACTIVES (Formulaires - Jour 3) ---

def deposer_candidature(request):
    """
    Gère l'affichage (GET) et le traitement (POST) du formulaire de candidature.
    """
    # 1. SÉCURITÉ : L'utilisateur doit être connecté
    if not request.user.is_authenticated:
        messages.error(request, "Vous devez être connecté pour déposer une candidature.")
        # Note : Au Jour 4, nous redirigerons vers la page de login
        return redirect('home')

    # 2. SÉCURITÉ MÉTIER : L'utilisateur connecté DOIT être un Architecte
    # On essaie d'accéder au profil architecte lié à l'utilisateur (relation OneToOne)
    try:
        architecte = request.user.architecte
    except Architecte.DoesNotExist:
        messages.error(request, "Accès refusé : Ce compte n'est pas associé à un profil Architecte.")
        return redirect('home')

    # 3. TRAITEMENT DE LA REQUÊTE
    if request.method == 'POST':
        # L'utilisateur a cliqué sur "Envoyer"
        # On remplit le formulaire avec les données texte (POST) et les fichiers (FILES)
        form = ConceptionForm(request.POST, request.FILES)
        
        if form.is_valid():
            # commit=False crée l'objet en mémoire sans l'écrire en BDD
            # Cela nous permet de modifier l'objet avant de le sauvegarder
            conception = form.save(commit=False)
            
            # On associe automatiquement le projet à l'architecte connecté
            conception.architecte = architecte
            
            # Maintenant on sauvegarde pour de bon
            conception.save()
            
            # Feedback positif
            messages.success(request, f"Bravo ! Le projet '{conception.intitule}' a été soumis au jury.")
            
            # Redirection (Pattern Post/Redirect/Get pour éviter les doubles soumissions)
            return redirect('succes')
        else:
            # Si le formulaire n'est pas valide, Django a rempli form.errors
            messages.error(request, "Le formulaire contient des erreurs. Veuillez vérifier les champs en rouge.")
    
    else:
        # L'utilisateur arrive sur la page (Méthode GET)
        # On affiche un formulaire vide
        form = ConceptionForm()

    return render(request, 'concours/candidature.html', {'form': form})

def succes_candidature(request):
    """
    Page de confirmation simple après une soumission réussie.
    """
    return render(request, 'concours/succes.html')
