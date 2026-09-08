from django.contrib import admin
from .models import Departamento, Curso, Aluno, Servidor, Equipamento, Projeto, Evento, Horario

@admin.register(Departamento)
class DepartamentoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sigla')
    search_fields = ('nome', 'sigla')

@admin.register(Curso)
class CursoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'departamento')
    list_filter = ('departamento',)
    search_fields = ('nome',)

@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('matricula', 'nome', 'curso')
    list_filter = ('curso__departamento', 'curso')
    search_fields = ('nome', 'matricula')

@admin.register(Servidor)
class ServidorAdmin(admin.ModelAdmin):
    list_display = ('nome', 'titulacao', 'tipo', 'departamento', 'email')
    list_filter = ('tipo', 'titulacao', 'departamento')
    search_fields = ('nome', 'email', 'formacao', 'area_atuacao')

@admin.register(Equipamento)
class EquipamentoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'quantidade')
    search_fields = ('nome',)

@admin.register(Projeto)
class ProjetoAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'coordenador')
    search_fields = ('titulo', 'subtitulo')
    prepopulated_fields = {'slug': ('titulo',)}
    filter_horizontal = ('servidores_participantes', 'alunos_participantes', 'equipamentos')

@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'local')
    search_fields = ('nome',)

@admin.register(Horario)
class HorarioAdmin(admin.ModelAdmin):
    list_display = ('dia_da_semana', 'hora_inicio', 'hora_fim', 'data_inicio', 'data_fim')
    list_filter = ('dia_da_semana',)