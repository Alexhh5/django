from django.db import models
from django.contrib.auth.models import User

class Cliente(models.Model):
    cliente_id = models.AutoField(primary_key=True)
    nombre = models.CharField(max_length=100)
    usuario = models.OneToOneField(User, on_delete=models.CASCADE, null=True, blank=True)

    def __str__(self):
        return self.nombre

class Estado(models.Model):
      id_estado=models.AutoField(primary_key=True)
      nombre_estado=models.CharField(max_length=100)
      def __str__(self):
        return self.nombre_estado


class Prestamo(models.Model):
      prestamo_id=models.AutoField(primary_key=True)
      cliente=models.ForeignKey(Cliente, on_delete=models.CASCADE)
      estado=models.ForeignKey(Estado, on_delete=models.CASCADE)
      monto=models.DecimalField(max_digits=10, decimal_places=2)
      fecha_inicio=models.DateField()
      fecha_vencimiento=models.DateField()
      
      def __str__(self):
        return f"Prestamo {self.prestamo_id}"
      