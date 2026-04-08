from django.contrib import admin
from django.urls import path, include
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth/token/', TokenObtainPairView.as_view(), name='token_obtain'),
    path('api/auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('api/auth/', include('apps.accounts.urls')),
    path('api/productos/', include('apps.productos.urls')),
    path('api/ventas/', include('apps.ventas.urls')),
    path('api/inventario/', include('apps.inventario.urls')),
    path('api/clientes/', include('apps.clientes.urls')),
    path('api/sync/', include('apps.sync.urls')),
    path('api/integraciones/', include('apps.integraciones.urls')),
]
