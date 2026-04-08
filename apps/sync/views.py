from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.db import transaction
from apps.ventas.models import Venta, VentaDetalle
from apps.ventas.serializers import VentaSerializer


class SyncVentasView(APIView):
    """
    Recibe un lote de ventas generadas offline en Flutter.
    Idempotente: si id_local ya existe, lo ignora (no duplica).
    """

    @transaction.atomic
    def post(self, request):
        ventas_data = request.data.get('ventas', [])
        confirmados = []
        omitidos = []

        for venta_data in ventas_data:
            id_local = venta_data.get('id_local')

            # Si ya fue sincronizada antes, omitir
            if id_local and Venta.objects.filter(id_local=id_local).exists():
                omitidos.append(id_local)
                continue

            serializer = VentaSerializer(data=venta_data)
            if serializer.is_valid():
                negocio = request.user.negocio
                if not negocio.puede_registrar_venta():
                    break  # Límite alcanzado, detener el lote
                serializer.save(
                    negocio=negocio,
                    cajero=request.user,
                    sincronizado=False
                )
                confirmados.append(id_local)

        return Response({
            'confirmados': confirmados,
            'omitidos': omitidos,
            'total_procesado': len(confirmados),
        }, status=status.HTTP_200_OK)
