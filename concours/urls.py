from django.urls import path
from . import views
from . import api  # IMPORTANT : Import des vues API (nécessite le fichier api.py)

urlpatterns = [
    # --- PARTIE SITE WEB (HTML) ---
    path('', views.home, name='home'),
    
    # Espace Architecte
    path('inscription/', views.inscription, name='inscription'),
    path('dashboard/', views.architecte_dashboard, name='architecte_dashboard'),
    path('candidater/', views.deposer_candidature, name='candidature'),
    path('succes/', views.succes_candidature, name='succes'),

    # Espace Expert & Président
    path('expert/', views.espace_expert, name='espace_expert'),
    path('expert/evaluer/<int:pk>/', views.evaluer_projet, name='evaluer_projet'),
    path('president/', views.president_dashboard, name='president_dashboard'),

    # Routes communes (Jury/Admin/Président)
    path('projets/', views.liste_projets, name='liste_projets'),
    path('projet/<int:pk>/', views.detail_projet, name='detail_projet'),

    # --- PARTIE API REST (JSON) ---
    # C'EST ICI : Les routes qui manquaient dans votre message d'erreur
    path('api/projets/', api.ProjetListAPI.as_view(), name='api_projets_list'),
    path('api/projets/<int:pk>/', api.ProjetDetailAPI.as_view(), name='api_projet_detail'),
]
