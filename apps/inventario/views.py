from rest_framework import viewsets
from .models import EntradaInventario
from .serializers import EntradaInventarioSerializer


class EntradaInventarioViewSet(viewsets.ModelViewSet):
    serializer_class = EntradaInventarioSerializer
    http_method_names = ['get', 'post', 'head', 'options']

    def get_queryset(self):
        return EntradaInventario.objects.filter(negocio=self.request.user.negocio)

    def perform_create(self, serializer):
        serializer.save(negocio=self.request.user.negocio)
