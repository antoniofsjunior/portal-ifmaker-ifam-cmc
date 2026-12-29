from django.shortcuts import render, get_object_or_404
from .models import Projeto, Equipamento, Servidor, Evento


def home(request):
    projetos_destaque = Projeto.objects.all()[:6]
    eventos = Evento.objects.all()[:3]
    return render(request, 'index.html', {
        'projetos': projetos_destaque,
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


def projetos(request):
    todos_projetos = Projeto.objects.all().order_by('-id')
    return render(request, 'projetos.html', {
        'projetos': todos_projetos,
    })


def projeto_detalhe(request, slug):
    projeto = get_object_or_404(Projeto, slug=slug)
    return render(request, 'project_template.html', {
        'projeto': projeto,
    })


def cultura_maker(request):
    return render(request, 'cultura_maker.html')


def noticias(request):
    return render(request, 'noticias.html')


def artigos(request):
    return render(request, 'artigos.html')