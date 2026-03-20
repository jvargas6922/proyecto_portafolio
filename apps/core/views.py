from django.shortcuts import render

# Create your views here.
def index(request):
    data = {
        'profesional': 'Joffred Vargas',
        'profesion': 'Desarrollador de Software',
        'descripcion': 'Apasionado por la tecnología y el desarrollo de soluciones innovadoras.'
    }
    context = {
        "data" : data
    }
    return render(request, 'core/inicio.html', context)

def nosotros(request):
    professional = {
        'name': 'Joffred',
        'last_name': 'Vargas',
        'age': 39,
        'nacionality': 'Venezolano',
        'frelance': True,
        'adress': 'direccion prueba',
        'phone': '123456789',
        'email': 'prueba@prueba.com',
        'lenguages': 'Español, Inglés',
    }

    experience = {
        'years_experience': 10,
        'happy_clients': 50,
        'projects': 100,
        'awards': 5
    }

    skills = [
        {'nombre':'HTML', 'porcentaje': 90},
        {'nombre':'JavaScript', 'porcentaje': 89},
        {'nombre':'CSS', 'porcentaje': 70},
        {'nombre':'PHP', 'porcentaje': 66},
        {'nombre':'WordPress', 'porcentaje': 80},
        {'nombre':'Jquery', 'porcentaje': 50},
        {'nombre':'Angular', 'porcentaje': 80},
        {'nombre':'React', 'porcentaje': 75},
    ]
    
    context = {
        'professional': professional,
        'experience': experience,
        'skills': skills
    }
    return render(request, 'core/nosotros.html', context)

def portafolio(request):
    return render(request, 'core/portafolio.html')

def contacto(request):
    return render(request, 'core/contacto.html')