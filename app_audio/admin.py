# app_audio/admin.py

from django.contrib import admin
from .models import Ingeniero_Sonido, Sesion_Grabacion

admin.site.register(Ingeniero_Sonido)
admin.site.register(Sesion_Grabacion)