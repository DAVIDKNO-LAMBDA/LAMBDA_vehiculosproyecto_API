from django.db import models
from base.models import BaseModel
from django.utils import timezone


class Vehiculo(BaseModel):

    """Información de los carros disponibles para alquiler."""

    placa = models.CharField(max_length=10, unique=True)   # Ejemplo: ABC123
    marca = models.CharField(max_length=50)                # Toyota, Mazda, etc.
    modelo = models.CharField(max_length=50)               # Corolla, CX-5, etc.
    año = models.PositiveIntegerField()                    # Año de fabricación
    color = models.CharField(max_length=30, blank=True, null=True)

    precio_dia = models.DecimalField(                      # Precio de alquiler
        max_digits=10, 
        decimal_places=2
    )

    soat_vencimiento = models.DateField()                  # Fecha de vencimiento del SOAT
    tecno_vencimiento = models.DateField()                 # Fecha de vencimiento de la técnico-mecánica

    disponible = models.BooleanField(default=True)         # True si está disponible para alquilar



    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.placa})".title()

    @property
    def soat_vencido(self):
        return self.soat_vencimiento < timezone.now().date()

    @property
    def tecno_vencida(self):
        return self.tecno_vencimiento < timezone.now().date()


# Create your models here.
