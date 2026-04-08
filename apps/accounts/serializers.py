from rest_framework import serializers
from .models import Usuario, Negocio


class NegocioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Negocio
        fields = ['id', 'nombre', 'rfc', 'direccion', 'telefono',
                  'plan', 'ventas_mes_actual', 'creado_en']
        read_only_fields = ['plan', 'ventas_mes_actual', 'creado_en']


class RegistroSerializer(serializers.ModelSerializer):
    negocio_nombre = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = Usuario
        fields = ['username', 'email', 'password', 'negocio_nombre']

    def create(self, validated_data):
        negocio_nombre = validated_data.pop('negocio_nombre')
        negocio = Negocio.objects.create(nombre=negocio_nombre)
        return Usuario.objects.create_user(negocio=negocio, rol='dueno', **validated_data)


class UsuarioSerializer(serializers.ModelSerializer):
    negocio = NegocioSerializer(read_only=True)

    class Meta:
        model = Usuario
        fields = ['id', 'username', 'email', 'rol', 'negocio']
