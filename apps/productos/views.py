from rest_framework import viewsets, permissions
from rest_framework.exceptions import PermissionDenied
from .models import Producto, Categoria
from .serializers import ProductoSerializer, CategoriaSerializer


class ProductoViewSet(viewsets.ModelViewSet):
    serializer_class = ProductoSerializer

    def get_queryset(self):
        return Producto.objects.filter(negocio=self.request.user.negocio)

    def perform_create(self, serializer):
        negocio = self.request.user.negocio
        total = Producto.objects.filter(negocio=negocio).count()
        if not negocio.puede_agregar_producto(total):
            raise PermissionDenied(
                f"Límite de {negocio.limite_productos} productos alcanzado en el plan {negocio.plan}."
            )
        serializer.save(negocio=negocio)


class CategoriaViewSet(viewsets.ModelViewSet):
    serializer_class = CategoriaSerializer

    def get_queryset(self):
        return Categoria.objects.filter(negocio=self.request.user.negocio)

    def perform_create(self, serializer):
        serializer.save(negocio=self.request.user.negocio)
