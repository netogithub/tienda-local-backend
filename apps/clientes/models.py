import uuid
from django.db import models
from apps.accounts.models import Negocio


class Cliente(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    negocio = models.ForeignKey(Negocio, on_delete=models.CASCADE, related_name='clientes')
    nombre = models.CharField(max_length=150)
    telefono = models.CharField(max_length=20, blank=True)
    saldo_fiado = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre
