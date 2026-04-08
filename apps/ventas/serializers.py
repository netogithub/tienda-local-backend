from rest_framework import serializers
from django.db import transaction
from .models import Venta, VentaDetalle
from apps.productos.models import Producto


class VentaDetalleSerializer(serializers.ModelSerializer):
    producto_nombre = serializers.CharField(source='producto.nombre', read_only=True)

    class Meta:
        model = VentaDetalle
        fields = ['id', 'producto', 'producto_nombre', 'cantidad', 'precio_unitario', 'subtotal']


class VentaSerializer(serializers.ModelSerializer):
    detalles = VentaDetalleSerializer(many=True)

    class Meta:
        model = Venta
        fields = ['id', 'id_local', 'cliente', 'total', 'metodo_pago',
                  'fecha', 'sincronizado', 'detalles', 'creado_en']
        read_only_fields = ['creado_en']

    @transaction.atomic
    def create(self, validated_data):
        detalles_data = validated_data.pop('detalles')
        venta = Venta.objects.create(**validated_data)

        for detalle in detalles_data:
            VentaDetalle.objects.create(venta=venta, **detalle)
            # Descontar stock
            producto = detalle['producto']
            producto.stock_actual -= detalle['cantidad']
            producto.save(update_fields=['stock_actual'])

        # Incrementar contador del plan
        venta.negocio.ventas_mes_actual += 1
        venta.negocio.save(update_fields=['ventas_mes_actual'])

        return venta
