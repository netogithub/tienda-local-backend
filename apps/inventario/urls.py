from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EntradaInventarioViewSet

router = DefaultRouter()
router.register('entradas', EntradaInventarioViewSet, basename='entrada')
urlpatterns = [path('', include(router.urls))]
