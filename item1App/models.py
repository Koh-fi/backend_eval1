from django.db import models

# Create your models here.

class Producto(models.Model):
    nombre: models.CharField = models.CharField(max_length=100)
    precio: models.IntegerField = models.IntegerField()
    disponible: models.BooleanField = models.BooleanField(default=True)
    en_oferta: models.BooleanField = models.BooleanField(null=True, blank=True)