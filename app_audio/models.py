# app_audio/models.py

from django.db import models

# 1. TABLA Ingenieros_Sonido (Tabla "UNO")
class Ingeniero_Sonido(models.Model):
    ID_Ingeniero = models.AutoField(primary_key=True)
    Nombre_Ingeniero = models.CharField(max_length=100)
    Apellido_Ingeniero = models.CharField(max_length=100)
    Especialidad_Audio = models.CharField(max_length=100, default='Grabación General')
    Anios_Experiencia = models.IntegerField(default=0)
    Equipo_Preferido = models.CharField(max_length=200, blank=True, null=True)
    
    # Campo para una posible foto del ingeniero (opcional)
    Foto_Ingeniero = models.ImageField(
        upload_to='img_ingenieros/',
        blank=True,
        null=True,
        verbose_name='Foto del Ingeniero'
    )

    def __str__(self):
        return f"{self.Nombre_Ingeniero} {self.Apellido_Ingeniero} ({self.Especialidad_Audio})"

    class Meta:
        verbose_name = "Ingeniero de Sonido"
        verbose_name_plural = "Ingenieros de Sonido"

# 2. TABLA Sesiones_Grabacion (Tabla "MUCHOS")
class Sesion_Grabacion(models.Model):
    ID_Sesion = models.AutoField(primary_key=True)
    Nombre_Proyecto = models.CharField(max_length=200)
    Fecha_Sesion = models.DateField()
    Duracion_Horas = models.DecimalField(max_digits=4, decimal_places=2)
    Artista_Principal = models.CharField(max_length=150)
    
    # CLAVE FORÁNEA: Un Ingeniero puede tener muchas Sesiones
    ID_Ingeniero = models.ForeignKey(
        Ingeniero_Sonido,
        on_delete=models.CASCADE,
        related_name='sesiones', # Permite acceder a las sesiones desde Ingeniero.
        verbose_name='Ingeniero Asignado'
    )
    
    def __str__(self):
        return f"Sesión: {self.Nombre_Proyecto} por {self.Artista_Principal}"

    class Meta:
        verbose_name = "Sesión de Grabación"
        verbose_name_plural = "Sesiones de Grabación"