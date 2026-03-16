from django.urls import path
from . import views

urlpatterns = [
    path("", views.ingreso, name="login"),
    path("login/", views.ingreso, name="login"),
    path("menu/", views.menu, name="inicio"),
    path("ver_prestamos/", views.ver_prestamos, name="ver_prestamos"),
    path("api/modificar-prestamo/", views.modificar_estado_api, name="modificar_prestamo_api"),
]