from django.shortcuts import render
from .models import Pais

def lista_paises(request):
    paises = Pais.objects.all()
    return render(request, 'paises.html', {'paises': paises})


def detalle_pais(request, id):
    pais = Pais.objects.get(id=id)
    return render(request, 'detalle_pais.html', {'pais': pais})