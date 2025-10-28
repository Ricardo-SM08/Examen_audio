# app_audio/forms.py

from django import forms
from .models import Ingeniero_Sonido, Sesion_Grabacion

class IngenieroForm(forms.ModelForm):
    class Meta:
        model = Ingeniero_Sonido
        fields = '__all__'
        widgets = {
            'Fecha_Sesion': forms.DateInput(attrs={'type': 'date'}),
        }

class SesionForm(forms.ModelForm):
    class Meta:
        model = Sesion_Grabacion
        fields = '__all__'
        widgets = {
            'Fecha_Sesion': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'Duracion_Horas': forms.NumberInput(attrs={'step': '0.5', 'class': 'form-control'}),
        }