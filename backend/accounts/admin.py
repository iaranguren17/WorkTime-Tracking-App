from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import Equipo, Usuario, Zona


@admin.register(Zona)
class ZonaAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ("nombre",)


@admin.register(Equipo)
class EquipoAdmin(admin.ModelAdmin):
    list_display = ("nombre",)
    search_fields = ("nombre",)


@admin.register(Usuario)
class UsuarioAdmin(UserAdmin):
    list_display = ("username", "first_name", "last_name", "rol", "zona", "equipo", "is_active")
    list_filter = ("rol", "zona", "equipo", "is_active")
    fieldsets = UserAdmin.fieldsets + (
        ("Datos de la empresa", {"fields": ("rol", "zona", "equipo")}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ("Datos de la empresa", {"fields": ("rol", "zona", "equipo")}),
    )