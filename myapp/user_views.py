from django.shortcuts import render 
from django.shortcuts import render, get_object_or_404
from .models import Prestamo,Cliente
from django.contrib.auth.decorators import login_required



@login_required(login_url='login') # <--- Si no está logueado, lo manda al login
def ver_prestamos_usuario(request):
    # PASO CLAVE: Buscamos al Cliente que coincide con el usuario que entró
    cliente = get_object_or_404(Cliente, usuario=request.user)
    
    # PASO CLAVE 2: Filtramos para que SOLO traiga sus préstamos
    prestamos = Prestamo.objects.filter(cliente=cliente)
    
    return render(request, "usuario_verprestamo.html", {"prestamos": prestamos})
def menu_usuario(request):
    return render(request, "menu_usuario.html")