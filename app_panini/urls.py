from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_paises, name='lista_paises'),
    path('pais/<int:id>/', views.detalle_pais, name='detalle_pais'),
]