from django.urls import path
from .views import SyncVentasView

urlpatterns = [
    path('ventas/', SyncVentasView.as_view(), name='sync-ventas'),
]
