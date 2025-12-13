from django.contrib import admin
from .models import Architecte, Conception, Evaluation

# --- Branding DTP ---
admin.site.site_header = "Plateforme ArchiPrix DTP"
admin.site.site_title = "Gestion du Prix"
admin.site.index_title = "Administration du Concours"

# --- Inline : Voir les notes directement dans la fiche du projet ---
class EvaluationInline(admin.TabularInline):
    model = Evaluation
    extra = 0 # Pas de ligne vide par défaut
    readonly_fields = ('expert', 'note', 'remarque') # Le président voit mais ne modifie pas les notes des experts
    can_delete = False

@admin.register(Conception)
class ConceptionAdmin(admin.ModelAdmin):
    list_display = ('intitule', 'get_architect_name', 'secteur', 'lieu_realisation', 'date_soumission', 'moyenne_notes')
    list_filter = ['secteur', 'date_soumission']
    search_fields = ['intitule', 'architecte__user__last_name']
    inlines = [EvaluationInline]

    # Afficher le nom de l'architecte (qui est dans une table liée)
    def get_architect_name(self, obj):
        return f"{obj.architecte.user.last_name} {obj.architecte.user.first_name}"
    get_architect_name.short_description = "Architecte"

    # Calculer la moyenne des notes pour l'admin
    def moyenne_notes(self, obj):
        evaluations = obj.evaluations.all()
        if not evaluations:
            return "-"
        moyenne = sum(e.note for e in evaluations) / len(evaluations)
        return f"{moyenne:.2f} / 20"
    moyenne_notes.short_description = "Note Moyenne"

@admin.register(Architecte)
class ArchitecteAdmin(admin.ModelAdmin):
    list_display = ('user', 'nin', 'wilaya_exercice', 'diplome')
    list_filter = ['wilaya_exercice']
    search_fields = ['nin', 'user__last_name']

@admin.register(Evaluation)
class EvaluationAdmin(admin.ModelAdmin):
    list_display = ('conception', 'expert', 'note', 'date_evaluation')
    list_filter = ['expert', 'note']
