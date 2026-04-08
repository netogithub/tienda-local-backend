from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ProductoViewSet, CategoriaViewSet

router = DefaultRouter()
router.register('', ProductoViewSet, basename='producto')
router.register('categorias', CategoriaViewSet, basename='categoria')

urlpatterns = [path('', include(router.urls))]
