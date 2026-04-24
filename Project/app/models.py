from django.db import models

class productos(models.Model):
    Codigo = models.IntegerField(primary_key=True)
    Nombre = models.TextField(max_length=20)
    Apellido = models.TextField(max_length=25)
    Edad = models.IntegerField()
    Calle = models.TextField(max_length=30)
    Altura = models.IntegerField()