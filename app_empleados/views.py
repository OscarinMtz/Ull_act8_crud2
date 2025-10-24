# app_empleados/views.py

from django.shortcuts import render, redirect, get_object_or_404
from .models import Empleado 

# 1. LISTAR EMPLEADOS (READ)
def index(request):
    empleados = Empleado.objects.all()
    # Usaremos el template 'listar_empleados.html'
    return render(request, 'listar_empleados.html', {'empleados': empleados})

# 2. AGREGAR EMPLEADO (CREATE)
def agregar_empleado(request):
    if request.method == 'POST':
        Empleado.objects.create(
            nombre=request.POST['nombre'],
            apellido=request.POST['apellido'],
            email=request.POST['email'],
            telefono=request.POST['telefono'],
            cargo=request.POST['cargo']
        )
        return redirect('lista_empleados') 
    return render(request, 'agregar_empleado.html')

# 3. EDITAR EMPLEADO (UPDATE)
def editar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id) 
    if request.method == 'POST':
        empleado.nombre = request.POST['nombre']
        empleado.apellido = request.POST['apellido']
        empleado.email = request.POST['email']
        empleado.telefono = request.POST['telefono']
        empleado.cargo = request.POST['cargo']
        empleado.save()
        return redirect('lista_empleados')
    return render(request, 'editar_empleado.html', {'empleado': empleado})

# 4. BORRAR EMPLEADO (DELETE)
def borrar_empleado(request, id):
    empleado = get_object_or_404(Empleado, id=id)
    if request.method == 'POST':
        empleado.delete()
        return redirect('lista_empleados')
    return render(request, 'borrar_empleado.html', {'empleado': empleado})