from django.db import models

class Pais(models.Model):
    nombre = models.CharField(max_length=100)
    grupo = models.CharField(max_length=1)
    bandera = models.ImageField(upload_to='banderas/')
    imagen = models.ImageField(upload_to='selecciones/')

    def __str__(self):
        return self.nombre


class Jugador(models.Model):
    pais = models.ForeignKey(
        Pais,
        on_delete=models.CASCADE,
        related_name='jugadores'
    )

    nombre = models.CharField(max_length=100)
    numero = models.PositiveIntegerField()
    posicion = models.CharField(max_length=30)
    club = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    imagen = models.ImageField(upload_to='jugadores/')
    descripcion = models.TextField(blank=True)

    def __str__(self):
        return f"{self.numero} - {self.nombre}"