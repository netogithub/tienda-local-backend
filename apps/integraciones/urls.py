from django.urls import path
from .views import ExportarGoogleSheetsView

urlpatterns = [
    path('sheets/exportar/', ExportarGoogleSheetsView.as_view(), name='sheets-exportar'),
]
