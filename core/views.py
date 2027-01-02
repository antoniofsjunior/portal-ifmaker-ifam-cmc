from django.shortcuts import render, get_object_or_404
from .models import Iniciativa, Equipamento, Servidor, Evento


def home(request):
    iniciativas_destaque = Iniciativa.objects.all()[:6]
    eventos = Evento.objects.all()[:3]
    return render(request, 'index.html', {
        'iniciativas': iniciativas_destaque,
        'eventos': eventos,
    })


def about(request):
    equipamentos = Equipamento.objects.all()
    professores = Servidor.objects.filter(tipo='PROFESSOR')
    taes = Servidor.objects.filter(tipo='TAE')
    return render(request, 'about_us.html', {
        'equipamentos': equipamentos,
        'professores': professores,
        'taes': taes,
    })


def iniciativas(request):
    todas_iniciativas = Iniciativa.objects.all().order_by('-id')
    return render(request, 'iniciativas.html', {
        'iniciativas': todas_iniciativas,
    })


def iniciativa_detalhe(request, slug):
    iniciativa = get_object_or_404(Iniciativa, slug=slug)
    return render(request, 'iniciativa_detalhe.html', {
        'iniciativa': iniciativa,
    })


def cultura_maker(request):
    return render(request, 'cultura_maker.html')


def noticias(request):
    return render(request, 'noticias.html')


def artigos(request):
    return render(request, 'artigos.html')