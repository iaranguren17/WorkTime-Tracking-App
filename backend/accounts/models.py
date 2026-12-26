from django.contrib.auth.models import AbstractUser
from django.db import models


class Zona(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre



class Equipo(models.Model):
    nombre = models.CharField(max_length=100)

    def __str__(self):
        return self.nombre


class Usuario(AbstractUser):
    class Rol(models.TextChoices):
        CORRIENTE = "corriente", "Corriente"
        ADMIN = "admin", "Administrador"

    rol = models.CharField(
        max_length=10,
        choices=Rol.choices,
        default=Rol.CORRIENTE,
    )
    zona = models.ForeignKey(
        Zona,
        on_delete=models.PROTECT,
        unique = True,
        null=True,
        blank=True,
    )
    equipo = models.ForeignKey(
        Equipo,
        on_delete=models.PROTECT,
        unique = True,
        null=True,
        blank=True,
    )
    
    def save(self, *args, **kwargs):
        self.is_staff = self.is_superuser or self.rol == self.Rol.ADMIN
        super().save(*args, **kwargs)
