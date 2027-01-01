from django.contrib import admin
from .models import (
    Departamento,
    Curso,
    Aluno,
    Servidor,
    Equipamento,
    Evento,
    Iniciativa,
    Horario,
)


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


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'sigla', 'periodo', 'data_inicio', 'data_fim', 'organizador', 'local')
    list_filter = ('periodo', 'organizador')
    search_fields = ('nome', 'sigla', 'descricao')


class HorarioInline(admin.TabularInline):
    model = Horario
    extra = 1


@admin.register(Iniciativa)
class IniciativaAdmin(admin.ModelAdmin):
    list_display = (
        'titulo',
        'tipo',
        'periodo',
        'coordenador',
        'get_curso',
        'evento',
        'total_alunos',
        'mesas_necessarias',
    )
    list_filter = ('periodo', 'tipo', 'evento', 'coordenador')
    search_fields = ('titulo', 'subtitulo', 'curso_outros')
    prepopulated_fields = {'slug': ('titulo',)}
    filter_horizontal = ('servidores_participantes', 'alunos_participantes', 'equipamentos')
    inlines = [HorarioInline]

    def get_curso(self, obj):
        if obj.curso:
            return obj.curso.nome
        if obj.curso_outros:
            return f"{obj.curso_outros} (Externo)"
        return "—"
    get_curso.short_description = "Curso / Entidade"


@admin.register(Horario)
class HorarioAdmin(admin.ModelAdmin):
    list_display = (
        'iniciativa',
        'tipo_alocacao',
        'dia_da_semana',
        'data',
        'turno',
        'hora_inicio',
        'hora_fim',
        'observacao',
    )
    list_filter = ('iniciativa__periodo', 'tipo_alocacao', 'dia_da_semana', 'turno')
    search_fields = ('iniciativa__titulo', 'observacao')