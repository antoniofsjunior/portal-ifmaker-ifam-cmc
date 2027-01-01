```mermaid
classDiagram
    direction TB

    class Departamento {
        +CharField nome
        +CharField sigla
        +__str__()
    }

    class Curso {
        +CharField nome
        +ForeignKey departamento
        +__str__()
    }

    class Aluno {
        +CharField matricula
        +CharField nome
        +ImageField foto
        +ForeignKey curso
        +__str__()
    }

    class Servidor {
        +CharField nome
        +EmailField email
        +CharField formacao
        +CharField titulacao
        +URLField link_lattes
        +CharField tipo
        +CharField area_atuacao
        +ImageField foto
        +ForeignKey departamento
        +__str__()
    }

    class Equipamento {
        +CharField nome
        +CharField quantidade
        +ImageField imagem
        +__str__()
    }

    class Evento {
        +CharField nome
        +CharField sigla
        +CharField periodo
        +DateField data_inicio
        +DateField data_fim
        +ForeignKey organizador
        +TextField descricao
        +CharField local
        +clean()
        +__str__()
    }

    class Iniciativa {
        +CharField titulo
        +SlugField slug
        +CharField tipo
        +CharField periodo
        +DateField data_inicio
        +DateField data_fim
        +PositiveIntegerField total_alunos
        +PositiveSmallIntegerField mesas_necessarias
        +ForeignKey evento
        +ForeignKey curso
        +CharField curso_outros
        +CharField subtitulo
        +ImageField imagem_capa
        +TextField descricao_completa
        +TextField resultados_esperados
        +TextField resultados_alcancados
        +ForeignKey coordenador
        +ManyToManyField servidores_participantes
        +ManyToManyField alunos_participantes
        +ManyToManyField equipamentos
        +clean()
        +__str__()
    }

    class Horario {
        +ForeignKey iniciativa
        +CharField tipo_alocacao
        +CharField dia_da_semana
        +DateField data
        +CharField turno
        +TimeField hora_inicio
        +TimeField hora_fim
        +CharField observacao
        +clean()
        +save()
        +__str__()
    }

    Departamento "1" --> "*" Curso : oferece
    Departamento "1" --> "*" Servidor : lota
    Curso "1" --> "*" Aluno : matricula
    Servidor "0..1" --> "*" Evento : organiza
    Evento "0..1" --> "*" Iniciativa : agrupa (opcional)
    Curso "0..1" --> "*" Iniciativa : vincula (estágio/aula)
    Servidor "0..1" --> "*" Iniciativa : coordena
    Servidor "*" <--> "*" Iniciativa : participa
    Aluno "*" <--> "*" Iniciativa : participa
    Equipamento "*" <--> "*" Iniciativa : utilizado em
    Iniciativa "1" *-- "*" Horario : possui alocação
```