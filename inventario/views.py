from django.shortcuts import render
from .models import Componente

def lista_componentes(request):
    componentes = Componente.objects.all()

    contexto = {
        'componentes': componentes
    }

    return render(request, 'inventario/lista_componentes.html', contexto)