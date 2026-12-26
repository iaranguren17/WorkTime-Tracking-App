from django.conf import settings
from django.db import models
from django.utils import timezone


class Fichaje(models.Model):
    class Tipo(models.TextChoices):
        ENTRADA = "entrada", "Entrada"
        SALIDA = "salida", "Salida"
        INICIO_PAUSA = "inicio_pausa", "Inicio de pausa"
        FIN_PAUSA = "fin_pausa", "Fin de pausa"

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="fichajes",
    )
    tipo = models.CharField(max_length=12, choices=Tipo.choices)
    momento = models.DateTimeField(default=timezone.now)
    latitud = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
    )
    longitud = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True,
    )
    registrado_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="fichajes_registrados",
    )
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("momento",)


class Ausencia(models.Model):
    class Tipo(models.TextChoices):
        VACACIONES = "vacaciones", "Vacaciones"
        BAJA = "baja", "Baja"

    usuario = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="ausencias",
    )
    tipo = models.CharField(max_length=10, choices=Tipo.choices)
    fecha_inicio = models.DateField()
    fecha_fin = models.DateField()
    asignada_por = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="ausencias_asignadas",
    )
    creada_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ("fecha_inicio",)
        constraints = [
            models.CheckConstraint(
                condition=models.Q(fecha_fin__gte=models.F("fecha_inicio")),
                name="ausencia_fecha_fin_no_anterior_inicio",
            ),
        ]
