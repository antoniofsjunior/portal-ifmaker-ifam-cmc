import shutil
from pathlib import Path
from django.conf import settings
from django.core.management.base import BaseCommand
from core.models import Iniciativa


INICIATIVAS_ESTATICAS = [
    {
        "titulo": "Portal IFMaker",
        "slug": "portal-ifmaker",
        "tipo": "PROJ_PESQUISA",
        "subtitulo": "Um portal para aprender fazendo.",
        "imagem_origem": "images/imagens-proj/portalifmaker/capasite-teste.png",
        "descricao_completa": (
            "O Portal IFMaker é a plataforma web desenvolvida para concentrar as informações, "
            "ações, equipamentos e projetos realizados no laboratório IFMaker do IFAM Campus Manaus Centro. "
            "Ele funciona como uma vitrine de inovação e um canal de integração com a comunidade "
            "acadêmica e externa."
        ),
        "resultados_esperados": (
            "Oferecer um ambiente digital acessível para divulgação dos projetos, agendamento do espaço, "
            "cadastramento de membros, acompanhamento de atividades e exibição de estatísticas do laboratório."
        ),
        "resultados_alcancados": (
            "Mapeamento completo dos projetos desenvolvidos no laboratório, criação da interface institucional "
            "dinâmica integrada ao Django e disponibilização do acervo digital e de notícias do espaço maker."
        ),
    },
    {
        "titulo": "MakerMática",
        "slug": "makermatica",
        "tipo": "PROJ_ENSINO",
        "subtitulo": "Construção de objetos manipuláveis para o ensino de matemática.",
        "imagem_origem": "images/imagens-proj/makermatica/capa-makermatica2.jpg",
        "descricao_completa": (
            "O projeto MakerMática une os conceitos da Cultura Maker ao ensino da Matemática, "
            "desenvolvendo jogos e materiais concretos manipuláveis criados por meio de corte "
            "a laser, impressão 3D e marcenaria. O objetivo é facilitar o aprendizado de conceitos "
            "abstratos de forma visual e prática."
        ),
        "resultados_esperados": (
            "Desenvolver kits didáticos reutilizáveis para apoio ao ensino fundamental e médio, "
            "estimulando o raciocínio lógico e o interesse dos alunos pela matemática por meio "
            "do \"aprender fazendo\"."
        ),
        "resultados_alcancados": (
            "Produção de sólidos geométricos, jogos de frações e quebra-cabeças lógicos utilizados "
            "em oficinas com estudantes da rede pública de ensino e feiras de conhecimento."
        ),
    },
    {
        "titulo": "Clube do Jardim Sensorial",
        "slug": "clube-do-jardim-sensorial",
        "tipo": "PROJ_EXTENSAO",
        "subtitulo": "Educação ambiental, saúde e qualidade de vida.",
        "imagem_origem": "images/imagens-proj/jardimsens/capacard-jardim2.jpeg",
        "descricao_completa": (
            "O Clube do Jardim Sensorial é uma iniciativa voltada à educação ambiental, "
            "promoção da saúde e qualidade de vida através do contato direto com a natureza "
            "e o estímulo dos cinco sentidos. O projeto desenvolve espaços acessíveis e "
            "interativos para a comunidade acadêmica e externa."
        ),
        "resultados_esperados": (
            "Promover a conscientização ambiental, integrar a comunidade escolar com práticas "
            "sustentáveis e criar um ambiente terapêutico e educativo de aprendizado sensorial "
            "dentro do campus."
        ),
        "resultados_alcancados": (
            "Implantação de canteiros adaptados, realização de oficinas ecológicas e engajamento "
            "ativo dos alunos na manutenção e mediação de visitas guiadas."
        ),
    },
    {
        "titulo": "Tons da Terra",
        "slug": "tons-da-terra",
        "tipo": "PROJ_PESQUISA",
        "subtitulo": "Tintas ecológicas e pigmentos naturais.",
        "imagem_origem": "images/imagens-proj/tonsdaterra/capatons3.jpg",
        "descricao_completa": (
            "O projeto Tons da Terra é uma iniciativa que investiga a produção de tintas e pigmentos "
            "ecológicos a partir de solos, minerais e insumos naturais regionais. Unindo química, arte "
            "e sustentabilidade, o projeto busca alternativas sustentáveis e de baixo custo para pintura "
            "e acabamentos artesanais."
        ),
        "resultados_esperados": (
            "Desenvolver uma paleta de cores sustentáveis a partir de recursos locais, catalogar solos "
            "da região e ministrar oficinas de pintura sustentável para a comunidade e redes de ensino."
        ),
        "resultados_alcancados": (
            "Formulações de tintas ecológicas validadas, apresentação do projeto em veículos de imprensa "
            "regionais e utilização das tintas em intervenções artísticas no campus."
        ),
    },
]


class Command(BaseCommand):
    help = "Importa as iniciativas estáticas para o banco de dados SQLite."

    def handle(self, *args, **options):
        base_dir = Path(settings.BASE_DIR)
        media_capas_dir = Path(settings.MEDIA_ROOT) / "iniciativas" / "capas"
        media_capas_dir.mkdir(parents=True, exist_ok=True)

        for item in INICIATIVAS_ESTATICAS:
            origem = base_dir / "static" / item["imagem_origem"]
            nome_arquivo = origem.name
            caminho_relativo = f"iniciativas/capas/{nome_arquivo}"

            if origem.exists():
                shutil.copy2(origem, media_capas_dir / nome_arquivo)
            else:
                self.stdout.write(self.style.WARNING(f"Imagem não encontrada: {origem}"))

            iniciativa, criada = Iniciativa.objects.update_or_create(
                slug=item["slug"],
                defaults={
                    "titulo": item["titulo"],
                    "tipo": item["tipo"],
                    "subtitulo": item["subtitulo"],
                    "imagem_capa": caminho_relativo,
                    "descricao_completa": item["descricao_completa"],
                    "resultados_esperados": item["resultados_esperados"],
                    "resultados_alcancados": item["resultados_alcancados"],
                },
            )

            status = "criada" if criada else "atualizada"
            self.stdout.write(self.style.SUCCESS(f"Iniciativa '{iniciativa.titulo}' {status} com sucesso."))