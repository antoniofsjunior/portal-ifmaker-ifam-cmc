import shutil
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from django.utils.text import slugify
from core.models import Iniciativa, Servidor


MAPA_EMAIL_SERVIDOR = {
    "Antônio": "antonio@ifam.edu.br",
    "Antônio Lira": "antonio.lira@ifam.edu.br",
    "Benjamin": "benjamin.batista@ifam.edu.br",
    "Carmem": "carmenelimacg@gmail.com",
    "Chamy": "marcelo.chamy@ifam.edu.br",
    "Cirlande": "cirlande.silva@ifam.edu.br",
    "Cristiane": "cristiane.aguiar@ifam.edu.br",
    "Dalmir": "dalmir.pacheco@ifam.edu.br",
    "Eltton": "elton.carneiro@ifam.edu.br",
    "Emmerson": "emmerson.silva@ifam.edu.br",
    "Evangelista": "antonio.evangelista@ifam.edu.br",
    "Fernanda": "fernanda.villani@ifam.edu.br",
    "Fernando": "fernando.santos@ifam.edu.br",
    "Giese": "giese.figueiredo@ifam.edu.br",
    "Juan": "delloso.juan@ifam.edu.br",
    "Juliana": "juliana.lucena@ifam.edu.br",
    "Lucilene": "lucilene.paes@ifam.edu.br",
    "Luyara": "luyara.cavalcante@ifam.edu.br",
    "Márcio": "marcio.gomes@ifam.edu.br",
    "Mirlem": "mirlem.pereira@ifam.edu.br",
    "Queiroga": "alberto.queiroga@ifam.edu.br",
    "Renato": "renato.menabarreto@ifam.edu.br",
    "Sadalla": "elson.sadalla@ifam.edu.br",
    "Viviane": "viviane.silva@ifam.edu.br",
    "Wallace Lira": "wallace.lira@ifam.edu.br",
}


DEMAIS_INICIATIVAS = [
    # --- 2023/1 ---
    {"periodo": "2023/1", "responsavel": "Benjamin", "titulo": "Robótica com Kits Lego", "total_alunos": 36, "tipo": "OFICINA"},
    {"periodo": "2023/1", "responsavel": "Cristiane", "titulo": "Desenvolvimento de modelagem de maquete física e virtual", "total_alunos": 4, "tipo": "PROJ_ENSINO"},
    {"periodo": "2023/1", "responsavel": "Eltton", "titulo": "IF-IDEAÇÃO - Da Ideia à Ação", "total_alunos": 8, "tipo": "PROJ_EXTENSAO"},
    {"periodo": "2023/1", "responsavel": "Fernanda", "titulo": "Tons da Terra e Tingimento Natural", "total_alunos": 24, "tipo": "PROJ_PESQUISA"},
    {"periodo": "2023/1", "responsavel": "Fernando", "titulo": "Estágio de alunos pelo DPI", "total_alunos": 4, "tipo": "ESTAGIO"},
    {"periodo": "2023/1", "responsavel": "Giese", "titulo": "Brincando e Aprendendo na Arrancada Química IFMaker", "total_alunos": 2, "tipo": "PROJ_ENSINO"},
    {"periodo": "2023/1", "responsavel": "Juan", "titulo": "Arduíno: Automação e Robótica", "total_alunos": 12, "tipo": "OFICINA"},
    {"periodo": "2023/1", "responsavel": "Luyara", "titulo": "Articulação Ensino-Pesquisa-Extensão na disciplina de Processos Químicos Orgânicos com a Cultura Maker", "total_alunos": 20, "tipo": "PROJ_ENSINO"},
    {"periodo": "2023/1", "responsavel": "Sadalla", "titulo": "Ecologia: uma abordagem colaborativa no ensino multidisciplinar", "total_alunos": 2, "tipo": "PROJ_ENSINO"},
    {"periodo": "2023/1", "responsavel": "Wallace Lira", "titulo": "Festival da pipoca", "total_alunos": 24, "tipo": "ATIVIDADE"},

    # --- 2023/2 ---
    {"periodo": "2023/2", "responsavel": "Carmem", "titulo": "Arduino como pretexto no ensino de forças", "total_alunos": 1, "tipo": "PROJ_ENSINO"},
    {"periodo": "2023/2", "responsavel": "Cristiane", "titulo": "Estágio em Engenharia Civil (aluna Silvana)", "total_alunos": 1, "tipo": "ESTAGIO"},
    {"periodo": "2023/2", "responsavel": "Evangelista", "titulo": "Metodologia de ensino da matemática financeira, utilizando banco imobiliário como material didático.", "total_alunos": 1, "tipo": "PROJ_ENSINO"},
    {"periodo": "2023/2", "responsavel": "Fernando", "titulo": "Estágio de alunos pelo DPI", "total_alunos": 3, "tipo": "ESTAGIO"},
    {"periodo": "2023/2", "responsavel": "Márcio", "titulo": "Fundamentos de Robótica", "total_alunos": 24, "tipo": "CURSO"},
    {"periodo": "2023/2", "responsavel": "Queiroga", "titulo": "OBR - Olimpíada Brasileira de Robótica 2023", "total_alunos": 3, "tipo": "ATIVIDADE"},

    # --- 2025/2 ---
    {"periodo": "2025/2", "responsavel": "Fernanda", "titulo": "Tons da Terra e Tingimento Natural", "total_alunos": 20, "tipo": "PROJ_PESQUISA"},
    {"periodo": "2025/2", "responsavel": "Juliana", "titulo": "Jardim Sensorial", "total_alunos": 24, "tipo": "PROJ_EXTENSAO"},
    {"periodo": "2025/2", "responsavel": "Queiroga", "titulo": "Protótipos de Sistemas mecânicos", "total_alunos": 24, "tipo": "PROJ_ENSINO"},
    {"periodo": "2025/2", "responsavel": "Viviane", "titulo": "Oficinas de Robótica", "total_alunos": 34, "tipo": "OFICINA"},

    # --- 2026/1 ---
    {"periodo": "2026/1", "responsavel": "Cirlande", "titulo": "Curso Fundamentos de Biologia e Ecologia da Amazônia (projeto Ecologia Interativa)", "total_alunos": 10, "tipo": "CURSO"},
    {"periodo": "2026/1", "responsavel": "Dalmir", "titulo": "Curso Fundamentos em Educação Inclusiva com ênfase em saberes e práticas para a convivência com pessoas com deficiência (projeto Educação Inclusiva)", "total_alunos": 24, "tipo": "CURSO"},
    {"periodo": "2026/1", "responsavel": "Emmerson", "titulo": "Desenvolvimento de Aplicativos para Celular com Android/Flutter e TensorFlow (Projeto Ecologia Interativa)", "total_alunos": 24, "tipo": "CURSO"},
    {"periodo": "2026/1", "responsavel": "Fernanda", "titulo": "Tons da terra - Filmagens", "total_alunos": 24, "tipo": "ATIVIDADE"},
    {"periodo": "2026/1", "responsavel": "Fernando", "titulo": "Curso Modelagem com Blender e Impressão 3D (projeto Ecologia interativa)", "total_alunos": 24, "tipo": "CURSO"},
    {"periodo": "2026/1", "responsavel": "Juliana", "titulo": "Intervenção de Mestrado do Jander", "total_alunos": 25, "tipo": "ATIVIDADE"},
    {"periodo": "2026/1", "responsavel": "Mirlem", "titulo": "Projetos para a Mostra Nacional de Robótica - MNR", "total_alunos": 4, "tipo": "PROJ_PESQUISA"},

    # --- 2026/1, 2026/2 ---
    {"periodo": "2026/1, 2026/2", "responsavel": "Chamy", "titulo": "Curso Fundamentos de Visão Computacional com Aprendizado Profundo (projeto Educação Inclusiva)", "total_alunos": 10, "tipo": "CURSO"},
    {"periodo": "2026/1, 2026/2", "responsavel": "Emmerson", "titulo": "Robótica em Análise e Técnica de Programação", "total_alunos": 10, "tipo": "PROJ_ENSINO"},
    {"periodo": "2026/1, 2026/2", "responsavel": "Fernanda", "titulo": "Tinta vegetal", "total_alunos": 24, "tipo": "PROJ_PESQUISA"},
    {"periodo": "2026/1, 2026/2", "responsavel": "Renato", "titulo": "Coletores de dados", "total_alunos": 3, "tipo": "PROJ_PESQUISA"},

    # --- 2026/2 ---
    {"periodo": "2026/2", "responsavel": "Antônio", "titulo": "Projeto Educação Inclusiva", "total_alunos": 6, "tipo": "PROJ_EXTENSAO"},
    {"periodo": "2026/2", "responsavel": "Lucilene", "titulo": "PETBIO - Interconexões promovendo ações de reciclagem", "total_alunos": 24, "tipo": "PROJ_EXTENSAO"},
    {"periodo": "2026/2", "responsavel": "Sadalla", "titulo": "Projeto Ecologia Interativa", "total_alunos": 6, "tipo": "PROJ_ENSINO"},
    {"periodo": "2026/2", "responsavel": "Viviane", "titulo": "Oficinas práticas de Robótica Educacional com os Kits Lego Mindstorm EV3", "total_alunos": 24, "tipo": "OFICINA"},
]


class Command(BaseCommand):
    help = "Importa o restante das iniciativas (2023 a 2026) vinculando aos servidores já cadastrados."

    def obter_ou_criar_professor(self, nome_responsavel):
        email_real = MAPA_EMAIL_SERVIDOR.get(nome_responsavel)
        if email_real:
            existente = Servidor.objects.filter(email=email_real).first()
            if existente:
                return existente, False

        email_provisorio = f"{slugify(nome_responsavel)}@ifmaker.provisorio"
        servidor, criado = Servidor.objects.get_or_create(
            email=email_provisorio,
            defaults={
                "nome": nome_responsavel,
                "formacao": "A atualizar",
                "titulacao": "MES",
                "tipo": "PROFESSOR",
            },
        )
        return servidor, criado

    def handle(self, *args, **options):
        base_dir = Path(settings.BASE_DIR)
        origem_logo = base_dir / "static" / "images" / "testelogo.png"
        media_capas_dir = Path(settings.MEDIA_ROOT) / "iniciativas" / "capas"
        media_capas_dir.mkdir(parents=True, exist_ok=True)

        caminho_relativo = "iniciativas/capas/testelogo.png"
        if origem_logo.exists():
            shutil.copy2(origem_logo, media_capas_dir / "testelogo.png")
        else:
            self.stdout.write(self.style.WARNING(f"Logotipo não encontrado em: {origem_logo}"))

        for item in DEMAIS_INICIATIVAS:
            professor, prof_criado = self.obter_ou_criar_professor(item["responsavel"])
            if prof_criado:
                self.stdout.write(self.style.WARNING(
                    f"Professor '{professor.nome}' não encontrado no banco; criado com e-mail provisório: {professor.email}"
                ))

            base_slug = slugify(f"{item['titulo']}-{item['periodo']}")
            slug = base_slug[:50].rstrip("-")

            descricao = (
                f"Iniciativa realizada no Laboratório IFMaker (IFAM Campus Manaus Centro) "
                f"no período {item['periodo']}, sob responsabilidade do(a) professor(a) {professor.nome}."
            )

            iniciativa, criada = Iniciativa.objects.update_or_create(
                slug=slug,
                defaults={
                    "titulo": item["titulo"],
                    "tipo": item["tipo"],
                    "periodo": item["periodo"],
                    "total_alunos": item["total_alunos"],
                    "coordenador": professor,
                    "subtitulo": f"Responsável: {professor.nome}",
                    "imagem_capa": caminho_relativo,
                    "descricao_completa": descricao,
                },
            )
            status = "criada" if criada else "atualizada"
            self.stdout.write(self.style.SUCCESS(
                f"[{item['periodo']}] '{iniciativa.titulo}' {status} (coord.: {professor.nome})."
            ))