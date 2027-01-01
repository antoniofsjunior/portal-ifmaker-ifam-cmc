from django.db import models
from django.core.exceptions import ValidationError


class Departamento(models.Model):
    nome = models.CharField(max_length=150, verbose_name="Nome do Departamento")
    sigla = models.CharField(max_length=20, blank=True, null=True, verbose_name="Sigla")

    class Meta:
        verbose_name = "Departamento"
        verbose_name_plural = "Departamentos"
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Curso(models.Model):
    nome = models.CharField(max_length=150, verbose_name="Nome do Curso")
    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.CASCADE,
        related_name='cursos',
        verbose_name="Departamento"
    )

    class Meta:
        verbose_name = "Curso"
        verbose_name_plural = "Cursos"
        ordering = ['nome']

    def __str__(self):
        return self.nome


class Aluno(models.Model):
    matricula = models.CharField(max_length=20, unique=True, verbose_name="Matrícula")
    nome = models.CharField(max_length=150, verbose_name="Nome do Aluno")
    foto = models.ImageField(upload_to='alunos/', blank=True, null=True, verbose_name="Foto de Perfil")
    curso = models.ForeignKey(
        Curso,
        on_delete=models.SET_NULL,
        null=True,
        related_name='alunos',
        verbose_name="Curso"
    )

    class Meta:
        verbose_name = "Aluno"
        verbose_name_plural = "Alunos"
        ordering = ['nome']

    def __str__(self):
        return f"{self.nome} ({self.matricula})"


class Servidor(models.Model):
    TITULACAO_CHOICES = [
        ('TEC', 'Técnico'),
        ('GRAD', 'Graduado'),
        ('ESP', 'Especialista'),
        ('MES', 'Mestre'),
        ('DOUT', 'Doutor'),
    ]

    TIPO_SERVIDOR_CHOICES = [
        ('PROFESSOR', 'Professor / Docente'),
        ('TAE', 'Técnico Administrativo (TAE)'),
    ]

    nome = models.CharField(max_length=150, verbose_name="Nome Completo")
    email = models.EmailField(unique=True, verbose_name="E-mail Institucional")
    formacao = models.CharField(max_length=150, verbose_name="Formação Acadêmica")
    titulacao = models.CharField(max_length=10, choices=TITULACAO_CHOICES, verbose_name="Titulação")
    link_lattes = models.URLField(blank=True, null=True, verbose_name="Link do Currículo Lattes")
    tipo = models.CharField(
        max_length=20,
        choices=TIPO_SERVIDOR_CHOICES,
        default='PROFESSOR',
        verbose_name="Tipo de Servidor"
    )
    area_atuacao = models.CharField(
        max_length=150,
        blank=True,
        null=True,
        verbose_name="Área de Atuação (para Professores)"
    )
    foto = models.ImageField(upload_to='servidores/', blank=True, null=True, verbose_name="Foto de Perfil")
    departamento = models.ForeignKey(
        Departamento,
        on_delete=models.SET_NULL,
        null=True,
        related_name='servidores',
        verbose_name="Departamento"
    )

    class Meta:
        verbose_name = "Servidor"
        verbose_name_plural = "Servidores"
        ordering = ['nome']

    def __str__(self):
        return f"{self.get_titulacao_display()} {self.nome}"


class Equipamento(models.Model):
    nome = models.CharField(max_length=150, verbose_name="Nome do Equipamento")
    quantidade = models.CharField(max_length=50, blank=True, null=True, verbose_name="Quantidade")
    imagem = models.ImageField(upload_to='equipamentos/', blank=True, null=True, verbose_name="Foto do Equipamento")

    class Meta:
        verbose_name = "Equipamento"
        verbose_name_plural = "Equipamentos"

    def __str__(self):
        return f"{self.nome} ({self.quantidade})" if self.quantidade else self.nome


class Evento(models.Model):
    nome = models.CharField(max_length=200, verbose_name="Título do Evento")
    sigla = models.CharField(
        max_length=30,
        blank=True,
        null=True,
        verbose_name="Sigla (ex: SNCT, SETA, ENCEPE)"
    )
    periodo = models.CharField(
        max_length=10,
        blank=True,
        null=True,
        verbose_name="Período (ex: 2026/2)"
    )
    data_inicio = models.DateField(blank=True, null=True, verbose_name="Data de Início")
    data_fim = models.DateField(blank=True, null=True, verbose_name="Data de Término")
    organizador = models.ForeignKey(
        Servidor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='eventos_organizados',
        verbose_name="Organizador (Professor ou TAE)"
    )
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")
    local = models.CharField(max_length=150, default="Laboratório IFMaker", verbose_name="Local")

    class Meta:
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"
        ordering = ['-data_inicio', 'nome']

    def clean(self):
        if self.data_inicio and self.data_fim and self.data_fim < self.data_inicio:
            raise ValidationError("A data de término do evento não pode ser anterior à data de início.")

    def __str__(self):
        prefixo = f"{self.sigla} - " if self.sigla else ""
        return f"{prefixo}{self.nome}"


class Iniciativa(models.Model):
    TIPO_CHOICES = [
        ('PROJ_ENSINO', 'Projeto de Ensino'),
        ('PROJ_PESQUISA', 'Projeto de Pesquisa'),
        ('PROJ_EXTENSAO', 'Projeto de Extensão'),
        ('CURSO_FIC', 'Curso FIC (Ensino/Extensão)'),
        ('CURSO', 'Curso'),
        ('MINICURSO', 'Minicurso'),
        ('OFICINA', 'Oficina'),
        ('PALESTRA', 'Palestra'),
        ('MOSTRA', 'Mostra'),
        ('ATIVIDADE', 'Atividade'),
        ('AULA', 'Aula'),
        ('ESTAGIO', 'Estágio'),
    ]

    titulo = models.CharField(max_length=200, verbose_name="Título da Iniciativa")
    slug = models.SlugField(unique=True, help_text="Identificador para URL (ex: portal-ifmaker)")
    tipo = models.CharField(
        max_length=20,
        choices=TIPO_CHOICES,
        default='PROJ_PESQUISA',
        verbose_name="Tipo de Iniciativa"
    )
    periodo = models.CharField(
        max_length=10,
        blank=True,
        null=True,
        verbose_name="Período (ex: 2026/1)"
    )
    data_inicio = models.DateField(blank=True, null=True, verbose_name="Data de Início")
    data_fim = models.DateField(blank=True, null=True, verbose_name="Data de Término")
    total_alunos = models.PositiveIntegerField(
        default=0,
        verbose_name="Total de Alunos"
    )
    mesas_necessarias = models.PositiveSmallIntegerField(
        default=1,
        verbose_name="Mesas Ocupadas (1 a 6)"
    )
    evento = models.ForeignKey(
        Evento,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='iniciativas',
        verbose_name="Evento vinculado (opcional)"
    )
    curso = models.ForeignKey(
        Curso,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='iniciativas',
        verbose_name="Curso do IFAM (opcional)"
    )
    curso_outros = models.CharField(
        max_length=200,
        blank=True,
        null=True,
        verbose_name="Curso / Entidade Externa (se não for do IFAM)"
    )
    subtitulo = models.CharField(max_length=255, blank=True, null=True, verbose_name="Subtítulo / Slogan")
    imagem_capa = models.ImageField(
        upload_to='iniciativas/capas/',
        blank=True,
        null=True,
        verbose_name="Imagem de Capa / Logo"
    )
    descricao_completa = models.TextField(blank=True, null=True, verbose_name="O que é a iniciativa?")
    resultados_esperados = models.TextField(blank=True, null=True, verbose_name="Resultados Esperados")
    resultados_alcancados = models.TextField(blank=True, null=True, verbose_name="Resultados Alcançados")
    coordenador = models.ForeignKey(
        Servidor,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='iniciativas_coordenadas',
        verbose_name="Responsável / Coordenador"
    )
    servidores_participantes = models.ManyToManyField(
        Servidor,
        related_name='iniciativas_participadas',
        blank=True,
        verbose_name="Servidores Participantes"
    )
    alunos_participantes = models.ManyToManyField(
        Aluno,
        related_name='iniciativas_participadas',
        blank=True,
        verbose_name="Alunos Participantes"
    )
    equipamentos = models.ManyToManyField(
        Equipamento,
        related_name='iniciativas',
        blank=True,
        verbose_name="Equipamentos Utilizados"
    )

    class Meta:
        verbose_name = "Iniciativa"
        verbose_name_plural = "Iniciativas"
        ordering = ['-periodo', 'titulo']

    def clean(self):
        if self.data_inicio and self.data_fim and self.data_fim < self.data_inicio:
            raise ValidationError("A data de término não pode ser anterior à data de início.")
        if self.tipo == 'ESTAGIO' and not self.curso and not self.curso_outros:
            raise ValidationError(
                "Para estágios, informe um Curso do IFAM ou preencha o campo 'Curso / Entidade Externa'."
            )

    def __str__(self):
        prefixo = f"[{self.periodo}] " if self.periodo else ""
        return f"{prefixo}{self.titulo}"


class Horario(models.Model):
    DIAS_DA_SEMANA = [
        ('SEG', 'Segunda-feira'),
        ('TER', 'Terça-feira'),
        ('QUA', 'Quarta-feira'),
        ('QUI', 'Quinta-feira'),
        ('SEX', 'Sexta-feira'),
        ('SAB', 'Sábado'),
        ('DOM', 'Domingo'),
    ]

    TURNOS = [
        ('M', 'Manhã'),
        ('T', 'Tarde'),
        ('N', 'Noite'),
    ]

    TIPO_ALOCACAO_CHOICES = [
        ('RECORRENTE', 'Semanal / Recorrente (ex: projetos e cursos)'),
        ('DATA_ESPECIFICA', 'Data Específica (ex: oficinas, minicursos, palestras, mostras)'),
    ]

    iniciativa = models.ForeignKey(
        Iniciativa,
        on_delete=models.CASCADE,
        related_name='horarios',
        verbose_name="Iniciativa"
    )
    tipo_alocacao = models.CharField(
        max_length=20,
        choices=TIPO_ALOCACAO_CHOICES,
        default='RECORRENTE',
        verbose_name="Tipo de Alocação"
    )
    dia_da_semana = models.CharField(
        max_length=3,
        choices=DIAS_DA_SEMANA,
        blank=True,
        null=True,
        verbose_name="Dia da Semana (para alocação semanal)"
    )
    data = models.DateField(
        blank=True,
        null=True,
        verbose_name="Data Específica (para atividades pontuais)"
    )
    turno = models.CharField(
        max_length=1,
        choices=TURNOS,
        blank=True,
        verbose_name="Turno (M/T/N)"
    )
    hora_inicio = models.TimeField(verbose_name="Hora Início")
    hora_fim = models.TimeField(verbose_name="Hora Fim")
    observacao = models.CharField(max_length=255, blank=True, null=True, verbose_name="Observação")

    class Meta:
        verbose_name = "Horário"
        verbose_name_plural = "Horários"
        ordering = ['data', 'dia_da_semana', 'hora_inicio']

    def clean(self):
        if self.hora_inicio and self.hora_fim and self.hora_fim <= self.hora_inicio:
            raise ValidationError("A hora final deve ser maior que a hora inicial.")
        if self.tipo_alocacao == 'RECORRENTE' and not self.dia_da_semana:
            raise ValidationError("Para alocações semanais, selecione o Dia da Semana.")
        if self.tipo_alocacao == 'DATA_ESPECIFICA' and not self.data:
            raise ValidationError("Para alocações pontuais, informe a Data Específica.")

    def save(self, *args, **kwargs):
        if self.data and not self.dia_da_semana:
            mapa_dias = ['SEG', 'TER', 'QUA', 'QUI', 'SEX', 'SAB', 'DOM']
            self.dia_da_semana = mapa_dias[self.data.weekday()]

        if not self.turno and self.hora_inicio:
            if self.hora_inicio.hour < 12:
                self.turno = 'M'
            elif self.hora_inicio.hour < 18:
                self.turno = 'T'
            else:
                self.turno = 'N'

        super().save(*args, **kwargs)

    def __str__(self):
        if self.tipo_alocacao == 'DATA_ESPECIFICA' and self.data:
            quando = f"{self.data.strftime('%d/%m/%Y')} ({self.get_dia_da_semana_display()})"
        else:
            quando = f"Toda {self.get_dia_da_semana_display()}"
        return (
            f"{self.iniciativa.titulo} — {quando} "
            f"[{self.turno}]: {self.hora_inicio.strftime('%H:%M')} às {self.hora_fim.strftime('%H:%M')}"
        )