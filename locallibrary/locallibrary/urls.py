# locallibrary/urls.py

from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView # 1. Importar RedirectView

urlpatterns = [
    # Mantiene la ruta de administración por defecto
    path('admin/', admin.site.urls),
    
    # 2. Añade la ruta de la aplicación 'catalog'
    # Esto le dice a Django que busque patrones de URL adicionales en catalog/urls.py
    path('catalog/', include('catalog.urls')), 
    
    # 3. Redirecciona la raíz del sitio ('/') a '/catalog/'
    path('', RedirectView.as_view(url='catalog/', permanent=True)), 
]