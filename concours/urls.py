from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('projets/', views.liste_projets, name='liste_projets'),
    path('projet/<int:pk>/', views.detail_projet, name='detail_projet'),
    
    # Nouvelles routes Jour 3
    path('candidater/', views.deposer_candidature, name='candidature'),
    path('succes/', views.succes_candidature, name='succes'),
]
