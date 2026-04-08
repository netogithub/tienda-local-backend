from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from .models import Venta
from .serializers import VentaSerializer


class VentaViewSet(viewsets.ModelViewSet):
    serializer_class = VentaSerializer
    http_method_names = ['get', 'post', 'head', 'options']  # No editar ni borrar ventas

    def get_queryset(self):
        qs = Venta.objects.filter(negocio=self.request.user.negocio)
        fecha_inicio = self.request.query_params.get('fecha_inicio')
        fecha_fin = self.request.query_params.get('fecha_fin')
        if fecha_inicio:
            qs = qs.filter(fecha__date__gte=fecha_inicio)
        if fecha_fin:
            qs = qs.filter(fecha__date__lte=fecha_fin)
        return qs

    def perform_create(self, serializer):
        negocio = self.request.user.negocio
        if not negocio.puede_registrar_venta():
            raise PermissionDenied(
                f"Límite de {negocio.limite_ventas} ventas/mes alcanzado. Actualiza tu plan."
            )
        serializer.save(negocio=negocio, cajero=self.request.user)
