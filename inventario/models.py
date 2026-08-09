from django.db import models

class Componente(models.Model):
    nombre = models.CharField(max_length=100)
    categoria = models.CharField(max_length=50)
    cantidad = models.IntegerField()
    descripcion = models.CharField(max_length=200)
    imagen = models.CharField(max_length=100, default="default.jpg")

    def __str__(self):
        return self.nombre