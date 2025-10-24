# app_empleados/urls.py (Crear este archivo)

from django.urls import path
from . import views

urlpatterns = [
    # READ: Lista todos los empleados (Ruta: /empleados/)
    path('', views.index, name='lista_empleados'), 
    # CREATE: Agregar empleado
    path('agregar/', views.agregar_empleado, name='agregar_empleado'),
    # UPDATE: Editar empleado
    path('editar/<int:id>/', views.editar_empleado, name='editar_empleado'),
    # DELETE: Borrar empleado
    path('borrar/<int:id>/', views.borrar_empleado, name='borrar_empleado'),
]