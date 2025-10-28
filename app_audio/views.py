# app_audio/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.urls import reverse
from .models import Ingeniero_Sonido, Sesion_Grabacion
from .forms import IngenieroForm, SesionForm

# VISTAS PARA INGENIEROS (CRUD Básico)

def listar_ingenieros(request):
    """Muestra la lista de todos los ingenieros."""
    ingenieros = Ingeniero_Sonido.objects.all()
    return render(request, 'audio/listar_ingenieros.html', {'ingenieros': ingenieros})

def detalle_ingeniero(request, ingeniero_id):
    """Muestra los detalles del ingeniero y sus sesiones asociadas."""
    ingeniero = get_object_or_404(Ingeniero_Sonido, pk=ingeniero_id)
    sesiones = ingeniero.sesiones.all()
    return render(request, 'audio/detalle_ingeniero.html', {'ingeniero': ingeniero, 'sesiones': sesiones})

def crear_ingeniero(request):
    """Permite crear un nuevo ingeniero (con foto opcional)."""
    if request.method == 'POST':
        form = IngenieroForm(request.POST, request.FILES) # 🟢 Importante: request.FILES
        if form.is_valid():
            form.save()
            return redirect(reverse('app_audio:listar_ingenieros'))
    else:
        form = IngenieroForm()
    
    return render(request, 'audio/formulario.html', {'form': form, 'titulo': 'Registrar Ingeniero de Sonido'})

# VISTAS PARA SESIONES (CREATE)

def crear_sesion(request):
    """Permite crear una nueva sesión de grabación."""
    if request.method == 'POST':
        form = SesionForm(request.POST) 
        if form.is_valid():
            sesion = form.save()
            # Redirigimos al detalle del ingeniero asignado
            return redirect('app_audio:detalle_ingeniero', ingeniero_id=sesion.ID_Ingeniero.pk)
    else:
        form = SesionForm()
        
    return render(request, 'audio/formulario.html', {'form': form, 'titulo': 'Programar Nueva Sesión'})


# VISTAS PARA BORRADO

def confirmar_borrado_ingeniero(request, ingeniero_id):
    """Muestra la página de confirmación para borrar un ingeniero."""
    ingeniero = get_object_or_404(Ingeniero_Sonido, pk=ingeniero_id)
    return render(request, 'audio/confirmar_borrar.html', {'ingeniero': ingeniero})

def borrar_ingeniero(request, ingeniero_id):
    """Ejecuta la acción de borrado."""
    ingeniero = get_object_or_404(Ingeniero_Sonido, pk=ingeniero_id)
    if request.method == 'POST':
        ingeniero.delete()
    return redirect(reverse('app_audio:listar_ingenieros'))