import uuid
from django.db import models
from apps.accounts.models import Negocio, Usuario
from apps.productos.models import Producto
from apps.clientes.models import Cliente


class Venta(models.Model):
    METODOS_PAGO = [
        ('efectivo', 'Efectivo'), ('tarjeta', 'Tarjeta'),
        ('transferencia', 'Transferencia'), ('fiado', 'Fiado'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    id_local = models.UUIDField(unique=True, null=True, blank=True)  # UUID generado en Flutter
    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='ventas')
    cajero = models.ForeignKey(Usuario, on_delete=models.SET_NULL, null=True)
    cliente = models.ForeignKey('clientes.Cliente', on_delete=models.SET_NULL, null=True, blank=True)
    total = models.DecimalField(max_digits=12, decimal_places=2)
    metodo_pago = models.CharField(max_length=15, choices=METODOS_PAGO, default='efectivo')
    fecha = models.DateTimeField()
    sincronizado = models.BooleanField(default=True)  # False = vino de offline
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-fecha']

    def __str__(self):
        return f'Venta {self.id} - ${self.total}'


class VentaDetalle(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    venta = models.ForeignKey(Venta, on_delete=models.CASCADE, related_name='detalles')
    producto = models.ForeignKey(Producto, on_delete=models.PROTECT)
    cantidad = models.DecimalField(max_digits=10, decimal_places=3)
    precio_unitario = models.DecimalField(max_digits=10, decimal_places=2)
    subtotal = models.DecimalField(max_digits=12, decimal_places=2)
