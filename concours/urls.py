from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),                           # Page d'accueil
    path('projets/', views.liste_projets, name='liste_projets'), # Galerie
    path('projet/<int:pk>/', views.detail_projet, name='detail_projet'), # Page détail
]

