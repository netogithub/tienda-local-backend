from rest_framework import serializers
from .models import EntradaInventario


class EntradaInventarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = EntradaInventario
        fields = ['id', 'producto', 'cantidad', 'costo_total', 'notas', 'fecha']
        read_only_fields = ['fecha']
