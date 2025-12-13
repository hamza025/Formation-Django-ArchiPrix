from rest_framework import serializers
from .models import Conception, Architecte

class ArchitecteSerializer(serializers.ModelSerializer):
    """Transforme un Architecte en JSON"""
    nom_complet = serializers.SerializerMethodField()

    class Meta:
        model = Architecte
        fields = ['id', 'nom_complet', 'wilaya_exercice']

    def get_nom_complet(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"

class ConceptionSerializer(serializers.ModelSerializer):
    """Transforme un Projet en JSON"""
    # On imbrique le sérialiseur architecte pour avoir les détails, pas juste l'ID
    architecte = ArchitecteSerializer(read_only=True)
    secteur_libelle = serializers.CharField(source='get_secteur_display', read_only=True)

    class Meta:
        model = Conception
        fields = [
            'id',
            'intitule',
            'secteur_libelle',
            'lieu_realisation',
            'description',
            'image_principale',
            'architecte',
            'date_soumission'
        ]
