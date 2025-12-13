from rest_framework import generics, permissions
from .models import Conception
from .serializers import ConceptionSerializer

class ProjetListAPI(generics.ListAPIView):
    """
    API endpoint qui permet de voir la liste des projets publics.
    Accès : Public (Lecture seule)
    URL : /api/projets/
    """
    queryset = Conception.objects.all().order_by('-date_soumission')
    serializer_class = ConceptionSerializer
    permission_classes = [permissions.AllowAny] # Ouvert à tous (Open Data)

class ProjetDetailAPI(generics.RetrieveAPIView):
    """
    API endpoint pour voir le détail d'un projet.
    URL : /api/projets/<int:pk>/
    """
    queryset = Conception.objects.all()
    serializer_class = ConceptionSerializer
    permission_classes = [permissions.AllowAny]
