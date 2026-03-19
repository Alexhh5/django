from django.urls import path
from . import views
from .user_views import ver_prestamos_usuario,menu_usuario

urlpatterns = [
    # --- ACCESO Y AUTENTICACIÓN ---
    path("", views.ingreso, name="login"),
    path("login/", views.ingreso, name="login"),
    
    # --- PANEL DEL ADMINISTRADOR (ALEXIS) ---
    path("menu/", views.menu, name="inicio"),
    path("administrador/ver_prestamos/", views.ver_prestamos, name="ver_prestamos"),
    path("api/modificar-prestamo/", views.modificar_estado_api, name="modificar_prestamo_api"),

    # --- PANEL DEL CLIENTE (LUCÍA) ---
    path("usuario/menu/", menu_usuario, name="menu_usuario"),
    path("usuario/prestamos/", ver_prestamos_usuario, name="usuario_prestamos"),
]
