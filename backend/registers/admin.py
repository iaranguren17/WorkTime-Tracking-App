from django.contrib import admin

from .models import Ausencia, Fichaje


@admin.register(Fichaje)
class FichajeAdmin(admin.ModelAdmin):
    list_display = ("usuario", "tipo", "momento", "registrado_por")
    list_filter = ("tipo", "momento")
    search_fields = ("usuario__username",)
    date_hierarchy = "momento"


@admin.register(Ausencia)
class AusenciaAdmin(admin.ModelAdmin):
    list_display = ("usuario", "tipo", "fecha_inicio", "fecha_fin", "asignada_por")
    list_filter = ("tipo",)
    search_fields = ("usuario__username",)