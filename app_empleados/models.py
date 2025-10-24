# app_empleados/models.py

from django.db import models

class Empleado(models.Model):
    # 'id_empleado' es la PK que Django crea automáticamente como 'id'
    nombre = models.CharField(max_length=100)
    apellido = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    telefono = models.CharField(max_length=15)
    cargo = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.nombre} {self.apellido} ({self.cargo})'