# app_audio/urls.py

from django.urls import path
from . import views

app_name = 'app_audio'

urlpatterns = [
    # Ingenieros (Home)
    path('', views.listar_ingenieros, name='listar_ingenieros'),
    path('ingeniero/crear/', views.crear_ingeniero, name='crear_ingeniero'),
    path('ingeniero/<int:ingeniero_id>/', views.detalle_ingeniero, name='detalle_ingeniero'),
    
    # Borrado de Ingeniero
    path('ingeniero/<int:ingeniero_id>/confirmar_borrar/',
        views.confirmar_borrado_ingeniero,
        name='confirmar_borrado_ingeniero'),
    path('ingeniero/<int:ingeniero_id>/borrar/',
        views.borrar_ingeniero,
        name='borrar_ingeniero'),
        
    # Sesiones
    path('sesion/crear/', views.crear_sesion, name='crear_sesion'),
]