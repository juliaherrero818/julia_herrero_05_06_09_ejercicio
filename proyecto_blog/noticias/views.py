import logging
from django.shortcuts import render
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from .models import Articulo

logging.basicConfig(
    filename = "logs.txt",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s"
)

def inicio(request):
    logging.info("Acceso a la página principal")
    datos = Articulo.objects.all()
    return render(request, 'noticias/index.html', {'datos': datos})


@login_required
def ruta_secreta(request):
    logging.info("Acceso a la ruta secreta")
    return HttpResponse("Acceso Premium Permitido")

