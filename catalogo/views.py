from django.shortcuts import render
from inventario.models import Componente

def catalogo(request):
    componentes = Componente.objects.all()

    contexto = {
        'componentes': componentes
    }

    return render(request, 'catalogo/catalogo.html', contexto)