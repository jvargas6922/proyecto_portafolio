from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'core/inicio.html')

def nosotros(request):
    return render(request, 'core/nosotros.html')

def portafolio(request):
    return render(request, 'core/portafolio.html')

def contacto(request):
    return render(request, 'core/contacto.html')