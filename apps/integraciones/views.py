from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied


class ExportarGoogleSheetsView(APIView):
    """Solo disponible para plan Pro."""

    def post(self, request):
        if request.user.negocio.plan != 'pro':
            raise PermissionDenied("La integración con Google Sheets requiere el plan Pro.")
        # TODO: implementar en Fase 5
        return Response({'mensaje': 'Exportación iniciada.'})
