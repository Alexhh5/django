from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from .models import Cliente,Prestamo,Estado
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
    
def ingreso(request):
    if request.method == "POST":
        usuario = request.POST.get("username")
        contraseña = request.POST.get("password")

        user = authenticate(request, username=usuario, password=contraseña)

        if user is not None:
            login(request, user)
            
            if user.is_staff:
                return redirect("inicio") 
            else:
                # CAMBIA ESTO: Usa la URL directa entre comillas
                return redirect('/usuario/prestamos/') 
        else:
            return render(request, "login.html", {"error": "Usuario o contraseña incorrectos"})

    return render(request, "login.html")

def ver_prestamos(request):
    if request.method == "GET":
        nombre_cliente = request.GET.get("nombre")  # ejemplo: ?nombre=Juan
        contexto = {}

        if nombre_cliente:
            try:
                cliente = Cliente.objects.get(nombre=nombre_cliente)
                prestamos_cliente = Prestamo.objects.filter(cliente=cliente)
                contexto["cliente"] = cliente
                contexto["prestamos"] = prestamos_cliente
            except Cliente.DoesNotExist:
                contexto["error"] = "Nombre de cliente incorrecto"

        return render(request, "ver_prestamos.html", contexto)
    
def modificar_estado_api(request):
    contexto = {}

    # --- LÓGICA DE BÚSQUEDA (GET) ---
    if request.method == "GET":
        id_buscado = request.GET.get("buscar_id")
        if id_buscado:
            prestamo = Prestamo.objects.filter(prestamo_id=id_buscado).first()
            if prestamo:
                contexto["prestamo_encontrado"] = prestamo
            else:
                contexto["mensaje_error"] = "El ID no existe en el sistema."
        
        return render(request, "modificar_prestamo.html", contexto)

    # --- LÓGICA DE ACTUALIZACIÓN (POST) ---
    if request.method == "POST":
        # Aquí recibimos el ID oculto y el nuevo estado desde el formulario
        p_id = request.POST.get("prestamo_id")
        nuevo_est = request.POST.get("nuevo_estado")

        prestamo = Prestamo.objects.filter(prestamo_id=p_id).first()
        estado_obj = Estado.objects.filter(nombre_estado=nuevo_est).first()

        if prestamo and estado_obj:
            prestamo.estado = estado_obj
            prestamo.save()
            contexto["mensaje_exito"] = "¡Estado actualizado correctamente!"
        
        return render(request, "modificar_prestamo.html", contexto)
def menu(request):
    if not request.user.is_staff:
        # CAMBIO: Ahora la mandamos al menú intermedio, no a la tabla
        return redirect('menu_usuario') 
    
    return render(request, "menu.html")