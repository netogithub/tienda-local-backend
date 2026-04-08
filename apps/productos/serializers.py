from rest_framework import serializers
from .models import Producto, Categoria


class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ['id', 'nombre']


class ProductoSerializer(serializers.ModelSerializer):
    categoria_nombre = serializers.CharField(source='categoria.nombre', read_only=True)
    bajo_stock = serializers.BooleanField(read_only=True)

    class Meta:
        model = Producto
        fields = ['id', 'nombre', 'codigo_barras', 'categoria', 'categoria_nombre',
                  'precio_venta', 'precio_costo', 'unidad', 'stock_actual',
                  'stock_minimo', 'bajo_stock', 'activo', 'actualizado_en']
        read_only_fields = ['actualizado_en']
