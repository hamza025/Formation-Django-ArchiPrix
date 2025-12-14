from django.shortcuts import render, get_object_or_404
from .models import Conception

def home(request):
    """
    Page d'accueil du site.
    Affiche les 3 dernières conceptions soumises en vitrine.
    """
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
