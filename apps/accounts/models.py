import uuid
from django.contrib.auth.models import AbstractUser
from django.db import models


class Negocio(models.Model):
    PLANES = [('free', 'Gratis'), ('basic', 'Básico'), ('pro', 'Pro')]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nombre = models.CharField(max_length=150)
    rfc = models.CharField(max_length=13, blank=True)
    direccion = models.TextField(blank=True)
    telefono = models.CharField(max_length=20, blank=True)
    plan = models.CharField(max_length=10, choices=PLANES, default='free')
    ventas_mes_actual = models.PositiveIntegerField(default=0)
    creado_en = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre

    @property
    def limite_ventas(self):
        return {'free': 50, 'basic': None, 'pro': None}.get(self.plan)

    @property
    def limite_productos(self):
        return {'free': 20, 'basic': 500, 'pro': None}.get(self.plan)

    def puede_registrar_venta(self):
        limite = self.limite_ventas
        return True if limite is None else self.ventas_mes_actual < limite

    def puede_agregar_producto(self, total_actual):
        limite = self.limite_productos
        return True if limite is None else total_actual < limite


class Usuario(AbstractUser):
    ROLES = [('dueno', 'Dueño'), ('cajero', 'Cajero')]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    negocio = models.ForeignKey(
        Negocio, on_delete=models.CASCADE,
        related_name='usuarios', null=True, blank=True
    )
    rol = models.CharField(max_length=10, choices=ROLES, default='dueno')

    def __str__(self):
        return f'{self.username} ({self.negocio})'
