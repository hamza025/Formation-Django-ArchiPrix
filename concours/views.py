from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required, user_passes_test
from django.db.models import Avg
from .models import Conception, Architecte, Evaluation
from .forms import ConceptionForm, InscriptionArchitecteForm, EvaluationForm

# --- FONCTIONS UTILITAIRES (Tests de droits) ---
def check_is_expert(user):
    """Vérifie si l'utilisateur est Expert (Groupe) ou Superuser"""
    return user.is_authenticated and (user.groups.filter(name='Experts').exists() or user.is_superuser)

def check_is_president(user):
    """Vérifie si l'utilisateur est Président (Groupe) ou Superuser"""
    return user.is_authenticated and (user.groups.filter(name='President').exists() or user.is_superuser)


# ==========================================
# PARTIE 1 : ACCUEIL & PUBLIQUE
# ==========================================

def home(request):
    """
    Page d'accueil vitrine (Publique).
    Ne montre pas les projets pour respecter la confidentialité demandée.
    """
    return render(request, 'concours/home_public.html')


# ==========================================
# PARTIE 2 : ESPACE ARCHITECTE
# ==========================================

def inscription(request):
    """Inscription d'un nouvel architecte"""
    if request.method == 'POST':
        form = InscriptionArchitecteForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # Connexion auto
            messages.success(request, "Compte créé ! Bienvenue dans votre espace.")
            return redirect('architecte_dashboard')
    else:
        form = InscriptionArchitecteForm()
    return render(request, 'registration/inscription.html', {'form': form})

@login_required
def architecte_dashboard(request):
    """Tableau de bord de l'architecte : voit ses propres projets"""
    try:
        architecte = request.user.architecte
        mes_projets = Conception.objects.filter(architecte=architecte)
    except Architecte.DoesNotExist:
        # Cas d'un admin ou expert connecté qui essaie d'accéder à cette URL
        messages.warning(request, "Aucun profil architecte associé à ce compte.")
        return redirect('home')

    return render(request, 'concours/architecte_dashboard.html', {
        'mes_projets': mes_projets
    })

@login_required
def deposer_candidature(request):
    """Formulaire de dépôt de projet"""
    try:
        architecte = request.user.architecte
    except Architecte.DoesNotExist:
        messages.error(request, "Accès réservé aux architectes.")
        return redirect('home')

    if request.method == 'POST':
        form = ConceptionForm(request.POST, request.FILES)
        if form.is_valid():
            projet = form.save(commit=False)
            projet.architecte = architecte
            projet.save()
            messages.success(request, "Candidature enregistrée avec succès.")
            return redirect('architecte_dashboard')
    else:
        form = ConceptionForm()
    return render(request, 'concours/candidature.html', {'form': form})

def succes_candidature(request):
    return render(request, 'concours/succes.html')


# ==========================================
# PARTIE 3 : ESPACE JURY & PRÉSIDENT
# ==========================================

@user_passes_test(check_is_expert, login_url='home')
def espace_expert(request):
    """Tableau de bord de notation pour les experts"""
    projets = Conception.objects.all().order_by('-date_soumission')
    # On ajoute un attribut temporaire pour savoir si l'expert a déjà noté
    for p in projets:
        p.a_deja_vote = Evaluation.objects.filter(conception=p, expert=request.user).exists()
    
    return render(request, 'concours/expert_dashboard.html', {'projets': projets})

@user_passes_test(check_is_expert, login_url='home')
def evaluer_projet(request, pk):
    """Formulaire de notation"""
    projet = get_object_or_404(Conception, pk=pk)
    
    if Evaluation.objects.filter(conception=projet, expert=request.user).exists():
        messages.info(request, "Vous avez déjà noté ce projet.")
        return redirect('espace_expert')

    if request.method == 'POST':
        form = EvaluationForm(request.POST)
        if form.is_valid():
            note = form.save(commit=False)
            note.conception = projet
            note.expert = request.user
            note.save()
            messages.success(request, "Note enregistrée.")
            return redirect('espace_expert')
    else:
        form = EvaluationForm()
    return render(request, 'concours/evaluer.html', {'form': form, 'projet': projet})

@user_passes_test(check_is_president, login_url='home')
def president_dashboard(request):
    """Vue synthétique pour le président avec les moyennes"""
    # annotate calcule la moyenne SQL direct
    projets = Conception.objects.annotate(moyenne=Avg('evaluations__note')).order_by('-moyenne')
    return render(request, 'concours/president_dashboard.html', {'projets': projets})


# ==========================================
# PARTIE 4 : VUES COMMUNES (Restreintes)
# ==========================================

@login_required
def liste_projets(request):
    """Liste complète visible uniquement par le Jury/Admin"""
    is_jury = check_is_expert(request.user) or check_is_president(request.user)
    
    if not (is_jury or request.user.is_superuser):
        messages.error(request, "Accès non autorisé.")
        return redirect('home')

    projets = Conception.objects.all().order_by('-date_soumission')
    return render(request, 'concours/liste.html', {'projets': projets})

@login_required
def detail_projet(request, pk):
    """
    Détail visible seulement par :
    1. L'auteur du projet (Architecte)
    2. Le Jury (Expert)
    3. Le Président / Admin
    """
    projet = get_object_or_404(Conception, pk=pk)
    
    # Vérification des droits d'accès
    is_owner = hasattr(request.user, 'architecte') and projet.architecte.user == request.user
    is_jury = check_is_expert(request.user) or check_is_president(request.user)
    
    if not (is_owner or is_jury or request.user.is_superuser):
        messages.error(request, "Vous n'avez pas l'autorisation de voir ce projet.")
        return redirect('home')

    return render(request, 'concours/detail.html', {'projet': projet})
