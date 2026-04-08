import uuid
from django.db import models
from apps.accounts.models import Negocio


class Categoria(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='categorias')
    nombre = models.CharField(max_length=80)

    def __str__(self):
        return self.nombre


class Producto(models.Model):
    UNIDADES = [
        ('pieza', 'Pieza'), ('kg', 'Kilogramo'),
        ('litro', 'Litro'), ('gramo', 'Gramo'), ('paquete', 'Paquete'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='productos')
    categoria = models.ForeignKey(Categoria, on_delete=models.SET_NULL, null=True, blank=True)
    nombre = models.CharField(max_length=150)
    codigo_barras = models.CharField(max_length=50, blank=True)
    precio_venta = models.DecimalField(max_digits=10, decimal_places=2)
    precio_costo = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    unidad = models.CharField(max_length=10, choices=UNIDADES, default='pieza')
    stock_actual = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    stock_minimo = models.DecimalField(max_digits=10, decimal_places=3, default=0)
    activo = models.BooleanField(default=True)
    creado_en = models.DateTimeField(auto_now_add=True)
    actualizado_en = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.nombre

    @property
    def bajo_stock(self):
        return self.stock_actual <= self.stock_minimo
