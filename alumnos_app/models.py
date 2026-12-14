from django.db import models
from decimal import Decimal
from django.core.validators import MinValueValidator, MaxValueValidator


# Create your models here.

class Alumno(models.Model):
    rut = models.CharField(max_length=128, unique=True, null=False)
    nombres = models.CharField(max_length=100, null=False)
    apellidos = models.CharField(max_length=100, null=False)
    email = models.CharField(max_length=100, null=False)
    carrera = models.CharField(max_length=100, null=False)

    class Meta:
        verbose_name_plural = "Alumnos"
        ordering = ['nombres']

    def __str__(self):
        return self.nombres

class Asignatura(models.Model):
    codigo = models.CharField(max_length=10, null=False)
    nombre = models.CharField(max_length=100, null=False)
    semestre = models.CharField(max_length=6, null=False)
    nota_final = models.DecimalField(max_digits=2, decimal_places=1, null=False, validators=[MinValueValidator(Decimal('4.0')),MaxValueValidator(Decimal('7.0'))])
    alumno = models.ForeignKey(Alumno, on_delete=models.CASCADE, null=False)

    class Meta:
        verbose_name_plural = "Asignaturas"
        ordering = ['nombre']

    def __str__(self):
        return self.nombre
