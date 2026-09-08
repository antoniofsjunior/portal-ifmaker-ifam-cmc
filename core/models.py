from django.db import models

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
    tipo = models.CharField(max_length=20, choices=TIPO_SERVIDOR_CHOICES, default='PROFESSOR', verbose_name="Tipo de Servidor")
    area_atuacao = models.CharField(max_length=150, blank=True, null=True, verbose_name="Área de Atuação (para Professores)")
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


class Projeto(models.Model):
    titulo = models.CharField(max_length=200, verbose_name="Título do Projeto")
    slug = models.SlugField(unique=True, help_text="Identificador para URL (ex: portal-ifmaker)")
    subtitulo = models.CharField(max_length=255, blank=True, null=True, verbose_name="Subtítulo / Slogan")
    imagem_capa = models.ImageField(upload_to='projetos/capas/', verbose_name="Imagem de Capa / Logo")
    descricao_completa = models.TextField(verbose_name="O que é o projeto?")
    resultados_esperados = models.TextField(blank=True, null=True, verbose_name="Resultados Esperados")
    resultados_alcancados = models.TextField(blank=True, null=True, verbose_name="Resultados Alcançados")
    coordenador = models.ForeignKey(
        Servidor,
        on_delete=models.SET_NULL,
        null=True,
        related_name='projetos_coordenados',
        verbose_name="Coordenador do Projeto"
    )
    servidores_participantes = models.ManyToManyField(
        Servidor, 
        related_name='projetos_participados', 
        blank=True, 
        verbose_name="Servidores Participantes"
    )
    alunos_participantes = models.ManyToManyField(
        Aluno, 
        related_name='projetos_participados', 
        blank=True, 
        verbose_name="Alunos Participantes"
    )
    equipamentos = models.ManyToManyField(
        Equipamento, 
        related_name='projetos', 
        blank=True, 
        verbose_name="Equipamentos Utilizados"
    )

    class Meta:
        verbose_name = "Projeto"
        verbose_name_plural = "Projetos"

    def __str__(self):
        return self.titulo


class Evento(models.Model):
    nome = models.CharField(max_length=200, verbose_name="Nome do Evento")
    descricao = models.TextField(blank=True, null=True, verbose_name="Descrição")
    local = models.CharField(max_length=150, default="Laboratório IFMaker", verbose_name="Local")

    class Meta:
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"

    def __str__(self):
        return self.nome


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

    data_inicio = models.DateField(verbose_name="Data Início")
    data_fim = models.DateField(verbose_name="Data Fim")
    dia_da_semana = models.CharField(max_length=3, choices=DIAS_DA_SEMANA, verbose_name="Dia da Semana")
    hora_inicio = models.TimeField(verbose_name="Hora Início")
    hora_fim = models.TimeField(verbose_name="Hora Fim")

    class Meta:
        verbose_name = "Horário"
        verbose_name_plural = "Horários"

    def __str__(self):
        return f"{self.get_dia_da_semana_display()}: {self.hora_inicio.strftime('%H:%M')} às {self.hora_fim.strftime('%H:%M')}"