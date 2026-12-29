# -*- coding: utf-8 -*-
"""Gera os currículos em PDF a partir dos dados do site.

Uso:
    npm run cv                 # gera CV geral v2 + CV específico para a IOB
    npm run cv:geral           # gera somente public/cv-daniel-oliveira-v2.pdf
    npm run cv:iob             # gera somente public/cv-daniel-oliveira-iob.pdf
    python3 scripts/gen_cv.py --profile geral|iob|all

Regras ATS: coluna única, texto real, fontes padrão, sem tabelas/imagens,
ordem de leitura linear, títulos de seção simples e metadados preenchidos.
"""
import argparse
import json
from pathlib import Path

from fpdf import FPDF
from fpdf.enums import XPos, YPos

NX = XPos.LMARGIN
NY = YPos.NEXT

BASE = Path(__file__).resolve().parent.parent
DATA = BASE / "src" / "data"
OUT_DIR = BASE / "public"

DARK = (32, 55, 47)
GREEN = (81, 142, 69)
GRAY = (90, 90, 90)
BLACK = (30, 30, 30)

with open(DATA / "publicacoes-ultimos-5-anos.json", encoding="utf-8", errors="replace") as f:
    PUBS = json.load(f)


def clean(s):
    s = str(s)
    for old, new in [
        ("–", "-"), ("—", "-"), ("‘", "'"), ("’", "'"),
        ("“", '"'), ("”", '"'), ("…", "..."), ("\ufffd", ""),
    ]:
        s = s.replace(old, new)
    return s.encode("latin-1", errors="ignore").decode("latin-1")


def find_pub(*terms):
    for p in PUBS:
        title = p.get("titulo", "").lower()
        if all(term.lower() in title for term in terms):
            return p
    raise KeyError(f"Publicação não encontrada: {terms}")


PUB_RAG = find_pub("RAG", "BUSCA VETORIAL")
PUB_NEUROFUZZY = find_pub("NEURO-FUZZY")
PUB_CHATGPT = find_pub("CHATGPT")


class CV(FPDF):
    def __init__(self, compact=False):
        super().__init__()
        self.compact = compact
        self.set_margins(18, 16, 18)
        self.set_auto_page_break(True, margin=17)
        self.body_size = 9.4 if compact else 9.8
        self.body_leading = 4.7 if compact else 5.0

    def section(self, title):
        self.ln(3 if self.compact else 4)
        self.set_font("Helvetica", "B", 11 if self.compact else 11.5)
        self.set_text_color(*GREEN)
        self.cell(0, 6, clean(title).upper(), new_x=NX, new_y=NY)
        self.set_draw_color(*GREEN)
        self.set_line_width(0.35)
        self.line(self.l_margin, self.get_y(), 210 - self.r_margin, self.get_y())
        self.ln(1)

    def body(self, text, bold=False, italic=False, color=None):
        style = "B" if bold else ("I" if italic else "")
        self.set_font("Helvetica", style, self.body_size)
        self.set_text_color(*(color or BLACK))
        self.multi_cell(0, self.body_leading, clean(text), new_x=NX, new_y=NY)
        self.ln(0.8)

    def entry(self, title, subtitle, bullets):
        self.set_font("Helvetica", "B", self.body_size + 0.5)
        self.set_text_color(*BLACK)
        self.multi_cell(0, self.body_leading + 0.3, clean(title), new_x=NX, new_y=NY)
        if subtitle:
            self.set_font("Helvetica", "I", self.body_size)
            self.set_text_color(*GRAY)
            self.multi_cell(0, self.body_leading, clean(subtitle), new_x=NX, new_y=NY)
        self.set_font("Helvetica", "", self.body_size)
        self.set_text_color(*BLACK)
        for bullet in bullets:
            self.multi_cell(0, self.body_leading, "- " + clean(bullet), new_x=NX, new_y=NY)
        self.ln(1.8 if self.compact else 2.4)

    def publication(self, p, include_qualis=True):
        self.set_font("Helvetica", "B", self.body_size)
        self.set_text_color(*BLACK)
        self.multi_cell(0, self.body_leading, clean(p["titulo"]), new_x=NX, new_y=NY)
        self.set_font("Helvetica", "", self.body_size)
        self.multi_cell(0, self.body_leading, clean(p["autores"]), new_x=NX, new_y=NY)
        self.set_font("Helvetica", "I", self.body_size)
        self.set_text_color(*GRAY)
        qualis = p.get("qualis", "N/A")
        suffix = f". Qualis {qualis}" if include_qualis and qualis != "N/A" else ""
        self.multi_cell(
            0,
            self.body_leading,
            f"{clean(p['veiculo'])}, {p['ano']}{suffix}.",
            new_x=NX,
            new_y=NY,
        )
        self.set_text_color(*BLACK)
        self.ln(1.8 if self.compact else 2.4)


def header(pdf, title, subtitle, subject, keywords):
    pdf.set_title(f"Daniel de Oliveira - {title}")
    pdf.set_author("Daniel de Oliveira")
    pdf.set_subject(subject)
    pdf.set_keywords(keywords)
    pdf.add_page()

    pdf.set_font("Helvetica", "B", 19 if pdf.compact else 21)
    pdf.set_text_color(*DARK)
    pdf.cell(0, 9, "Daniel de Oliveira", new_x=NX, new_y=NY)

    pdf.set_font("Helvetica", "B", 10.5 if pdf.compact else 11.2)
    pdf.set_text_color(*GREEN)
    pdf.multi_cell(0, 5.6, clean(title), new_x=NX, new_y=NY)

    pdf.set_font("Helvetica", "", 9.2 if pdf.compact else 9.8)
    pdf.set_text_color(*GRAY)
    pdf.multi_cell(0, 5.0, clean(subtitle), new_x=NX, new_y=NY)
    pdf.ln(1.5)

    pdf.set_font("Helvetica", "", 8.8 if pdf.compact else 9.2)
    pdf.set_text_color(*BLACK)
    pdf.cell(0, 4.7, "E-mail: daniel.tech.edu@gmail.com  |  WhatsApp: +55 21 98330-1312", new_x=NX, new_y=NY)
    pdf.cell(0, 4.7, "LinkedIn: linkedin.com/in/daniel-oliveira-dr", new_x=NX, new_y=NY,
             link="https://www.linkedin.com/in/daniel-oliveira-dr/")
    pdf.cell(0, 4.7, "Portfólio: oliveira-daniel.github.io/portfolio/", new_x=NX, new_y=NY,
             link="https://oliveira-daniel.github.io/portfolio/")
    pdf.cell(0, 4.7, "GitHub: github.com/oliveira-daniel  |  Lattes: lattes.cnpq.br/0984344989835257", new_x=NX, new_y=NY)


def resumo_geral(pdf):
    pdf.section("Resumo")
    pdf.body(
        "Desenvolvedor e pesquisador com atuação desde 1998 em engenharia de software, IA aplicada "
        "e integração entre tecnologia e negócio. Experiência em P&D, arquitetura e implementação de "
        "plataformas com agentes multiagentes, RAG, LLMs, embeddings, PostgreSQL e APIs REST. Projetei "
        "soluções como o Radar de Mercado, para CRM, prospecção e propostas de consultoria, e o Radar "
        "de Concessões Públicas, para inteligência regulatória com RAG e Qdrant. Também desenvolve um "
        "sistema spec-driven de geração de artefatos para licitações, com FastAPI, PostgreSQL, Agno e "
        "geração seção a seção. Doutor em Engenharia de Produção e Sistemas pela UFSC, com doutorado-sanduíche "
        "no INSA-Rouen, França, e projeto de pós-doutorado em Engenharia e Gestão do Conhecimento. Disponível para oportunidades PJ ou CLT."
    )


def resumo_iob(pdf):
    pdf.section("Resumo")
    pdf.body(
        "Engenheiro de IA e desenvolvedor com experiência em agentes em produção, RAG, bancos vetoriais, "
        "APIs de LLMs e plataformas corporativas. Atuação desde 1998 em engenharia de software, P&D, "
        "arquitetura e implementação de soluções com Python, FastAPI, PostgreSQL, React e Docker. Projetei "
        "o Radar de Concessões Públicas, com RAG multi-coleção em Qdrant, embeddings locais, query rewriting "
        "e respostas com fontes rastreáveis, além de sistemas multiagentes com tool calling e um sistema "
        "spec-driven para geração de artefatos de licitação. Experiência na separação entre regras determinísticas, "
        "contexto direto e decisões baseadas em LLM, com foco em auditabilidade, segurança, custo e validação humana. "
        "Doutor em Engenharia de Produção e Sistemas pela UFSC e projeto de pós-doutorado em Engenharia e Gestão do Conhecimento. "
        "Disponível para CLT ou PJ."
    )


def experiencia_profuzzy(pdf, iob=False):
    pdf.section("Experiência profissional")
    bullets = [
        "Arquitetura e desenvolvimento de plataformas com agentes inteligentes, RAG, automação e integração entre sistemas.",
        "Radar de Mercado: CRM, prospecção e geração de propostas com triagem de editais, briefing multimodal e validação humana.",
        "Radar de Concessões Públicas: inteligência regulatória com chat especializado, busca vetorial multi-coleção em Qdrant e fontes rastreáveis.",
        "Sistema spec-driven para licitações: geração seção a seção com FastAPI, PostgreSQL, Agno, SQL determinístico e Context Engineering.",
    ]
    if iob:
        bullets = [
            "Arquitetura e desenvolvimento de agentes e plataformas de IA em produção, com foco em confiabilidade, rastreabilidade e custo.",
            "RAG multi-coleção em Qdrant, embeddings multilíngues locais, query rewriting e streaming de respostas com fontes em tempo real.",
            "Tool calling e integração com sistemas corporativos via APIs REST, com permissões explícitas e validação humana.",
            "SDD e separação entre regras determinísticas, contexto direto e decisões generativas em fluxos de negócio.",
        ]
    pdf.entry(
        "Sócio-fundador e responsável técnico",
        "ProFuzzy Consultoria e Sistemas Ltda | 1998 - atual",
        bullets,
    )


def projetos_iob(pdf):
    pdf.section("Projetos selecionados em IA")
    pdf.entry(
        "Radar de Concessões Públicas",
        "Inteligência regulatória B2B | Python, FastAPI, React, PostgreSQL, Qdrant e sentence-transformers",
        [
            "Estruturei coleções separadas de legislação, notícias, bibliografia, briefings e jurisprudência, com embeddings multilíngues locais.",
            "Implementei query rewriting pelo histórico da sessão e streaming das respostas com exibição das fontes para auditoria.",
            "Combinei SQL para citações exatas e RAG para consultas exploratórias, preservando precisão, latência e previsibilidade de custo.",
        ],
    )
    pdf.entry(
        "Geração Assistida de Artefatos para Licitações",
        "Sistema spec-driven | Python, FastAPI, Agno, PostgreSQL, React e Docker",
        [
            "Projetei specs versionadas que declaram seções, base legal e entradas, com geração determinística seção a seção.",
            "Adotei lookup exato de artigos por SQL e contexto direto para documentos integrais, evitando RAG indiscriminado no núcleo normativo.",
            "Estruturei validação humana, citações rastreáveis e exportação de documentos editáveis.",
        ],
    )
    pdf.entry(
        "=Plux",
        "Gestão de projetos multiagentes | Python, FastAPI, Agno, React, React Flow e OpenProject",
        [
            "Desenvolvi três agentes com permissões explícitas para projetar, planejar e operar projetos integrados ao OpenProject.",
            "Usei tool calling e a rede de atividades como contrato imutável para preservar o caminho crítico e a auditabilidade.",
        ],
    )


def projetos_geral(pdf):
    pdf.section("Projetos selecionados")
    pdf.entry(
        "Radar de Mercado",
        "CRM, prospecção e propostas de consultoria | Python, FastAPI, React e PostgreSQL",
        [
            "Triagem semântica de editais, briefing multimodal e análise de acervo técnico com validação humana.",
            "Separação entre camada generativa, motor determinístico de aderência e orçamento auditável.",
        ],
    )
    pdf.entry(
        "Radar de Concessões Públicas",
        "Inteligência regulatória B2B | Python, FastAPI, React, PostgreSQL e Qdrant",
        [
            "RAG multi-coleção com embeddings locais, query rewriting e respostas com fontes rastreáveis.",
            "Combinação de SQL para informações exatas e busca vetorial para consultas exploratórias.",
        ],
    )
    pdf.entry(
        "Geração Assistida de Artefatos para Licitações",
        "Sistema spec-driven | Python, FastAPI, Agno, PostgreSQL, React e Docker",
        [
            "Geração assistida de editais, contratos, matrizes de risco e sistemas de fiscalização.",
            "Recuperação normativa determinística por SQL, contexto direto e geração seção a seção com LLMs.",
        ],
    )


def outras_experiencias(pdf, compact=False):
    pdf.section("Outras experiências profissionais e acadêmicas")
    if compact:
        pdf.entry(
            "Pesquisador - GPIAE (IA na Educação)",
            "DEGC/UFSC | 2025 - atual",
            ["Pesquisa multidisciplinar em Inteligência Artificial na Educação."],
        )
        pdf.entry(
            "Docência, coordenação e pesquisa",
            "Unigama, Unigranrio, Fatenp, Descomplica, Infnet e GRAN Cursos | 2015 - 2024",
            [
                "Coordenação de cursos de computação e jogos digitais, inovação, EAD e PPG em Ensino das Ciências.",
                "Autoria de materiais e atuação em pesquisa aplicada, produtos educacionais e orientação acadêmica.",
            ],
        )
        return

    pdf.entry(
        "Pesquisador - GPIAE (IA na Educação)",
        "DEGC/UFSC | 2025 - atual",
        ["Grupo multidisciplinar de pesquisa em Inteligência Artificial na Educação."],
    )
    pdf.entry(
        "Coordenador de Tecnologia e Inovação / Professor EAD / Coordenador de Curso",
        "Unigama | 2022 - 2024",
        ["Coordenação de tecnologia, inovação e cursos, com atuação em EAD."],
    )
    pdf.entry(
        "Professor Adjunto Doutor / Coordenador de Curso",
        "Universidade Unigranrio | 2018 - 2024",
        [
            "Coordenação de curso, Escritório de Inovação e PPG em Ensino das Ciências.",
            "Pesquisa em tecnologias digitais e recursos didáticos no ensino de ciências e matemática.",
        ],
    )
    pdf.entry(
        "Professor autor / Professor",
        "Faculdade Descomplica, Instituto Infnet e GRAN Cursos | 2021 - 2023",
        ["Autoria e docência de conteúdos de computação para ensino superior e concursos."],
    )
    pdf.entry(
        "Professor Adjunto Mestre / Coordenador de Curso",
        "Fatenp | 2015 - 2018",
        ["Coordenação do Curso de Jogos Digitais."],
    )
    pdf.entry(
        "Sócio-gerente",
        "Digipro Informática Ltda, Lages/SC | 2002 - 2014",
        ["Gestão de loja de informática e suprimentos, com oferta de cursos de informática e idiomas."],
    )


def formacao(pdf, compact=False):
    pdf.section("Formação acadêmica")
    if compact:
        pdf.body("Doutorado em Engenharia de Produção e Sistemas - UFSC, 2012-2017; doutorado-sanduíche no INSA-Rouen, França, 2014-2015.")
        pdf.body("Projeto de pós-doutorado em Engenharia e Gestão do Conhecimento - UFSC, 2026.")
        pdf.body("Mestrado em Computação Aplicada - Univali, 2008-2010. Bacharelado em Informática - Universidade do Planalto Catarinense, 2000-2006.")
        return

    pdf.entry(
        "Doutorado em Engenharia de Produção e Sistemas",
        "UFSC | 2012 - 2017 | Doutorado-sanduíche no INSA-Rouen, França, 2014 - 2015",
        ["Tese em otimização e simulação de redes dinâmicas de transporte."],
    )
    pdf.entry("Projeto de pós-doutorado em Engenharia e Gestão do Conhecimento", "UFSC | 2026", [])
    pdf.entry("Mestrado em Computação Aplicada", "Univali | 2008 - 2010", [])
    pdf.entry("Bacharelado em Informática", "Universidade do Planalto Catarinense | 2000 - 2006", [])


def pesquisa(pdf, compact=False):
    pdf.section("Pesquisa e produção")
    text = (
        "35 itens publicados nos últimos 5 anos: 9 artigos em periódicos, 9 capítulos de livro e 17 trabalhos em anais, "
        "com classificação Qualis até A2. Orientações de mestrado concluídas e em andamento. Pesquisa em IA na educação, "
        "logística, acessibilidade, extração de informações da web e inteligência regulatória. Currículo completo no Lattes."
    )
    pdf.body(text)


def habilidades(pdf, iob=False):
    pdf.section("Habilidades técnicas")
    if iob:
        pdf.body("IA e agentes: APIs de LLMs, agentes em produção, RAG, embeddings, Qdrant, pgvector, multiagentes, tool calling, query rewriting, Context Engineering, Prompt Engineering e SDD.")
        pdf.body("Engenharia: Python, FastAPI, APIs REST, PostgreSQL/SQL, React, Git, Docker e arquitetura de serviços.")
        pdf.body("Produção: streaming, validação humana, rastreabilidade, segurança, escalabilidade, latência e controle de custo.")
        pdf.body("Pesquisa aplicada: machine learning, clustering, sistemas neuro-fuzzy e otimização combinatória.")
        return

    pdf.body("IA e automação: Python, APIs de LLMs, Agno, LangChain, n8n, PyTorch, agentes multiagentes, RAG, embeddings, Qdrant, pgvector, tool calling e Context Engineering.")
    pdf.body("Engenharia: FastAPI, APIs REST, PostgreSQL/SQL, React, Vue, Git e Docker.")
    pdf.body("Dados e otimização: machine learning, clustering, sistemas neuro-fuzzy, algoritmos genéticos, fluxo em redes e programação matemática.")
    pdf.body("Ensino e pesquisa: docência, coordenação de cursos, orientação, microlearning, gamificação e produtos educacionais.")


def gerar_geral():
    pdf = CV(compact=False)
    header(
        pdf,
        "Desenvolvedor e pesquisador em IA aplicada",
        "Agentes inteligentes, RAG, automação e engenharia de software",
        "Desenvolvedor e pesquisador em IA aplicada, agentes, RAG e engenharia de software",
        "IA aplicada, Python, FastAPI, RAG, agentes, Qdrant, PostgreSQL, React, P&D",
    )
    resumo_geral(pdf)
    experiencia_profuzzy(pdf)
    projetos_geral(pdf)
    outras_experiencias(pdf)
    formacao(pdf)
    pesquisa(pdf)
    pdf.section("Publicações selecionadas")
    pdf.publication(PUB_RAG)
    pdf.publication(PUB_NEUROFUZZY)
    pdf.publication(PUB_CHATGPT)
    habilidades(pdf)
    pdf.section("Idiomas")
    pdf.body("Português (nativo), Inglês e Francês.")
    out = OUT_DIR / "cv-daniel-oliveira-v2.pdf"
    pdf.output(out)
    print(f"OK {out} - {pdf.page_no()} páginas")


def gerar_iob():
    pdf = CV(compact=True)
    header(
        pdf,
        "Engenheiro de IA | Agentes, RAG e plataformas corporativas",
        "Python, FastAPI, PostgreSQL, React, Qdrant e sistemas multiagentes",
        "Currículo direcionado à vaga de Engenheiro(a) de IA Sênior da IOB",
        "Engenharia de IA, agentes, RAG, Qdrant, embeddings, tool calling, Context Engineering, SDD, Python, FastAPI, PostgreSQL, React",
    )
    resumo_iob(pdf)
    experiencia_profuzzy(pdf, iob=True)
    projetos_iob(pdf)
    outras_experiencias(pdf, compact=True)
    formacao(pdf, compact=True)
    pdf.section("Publicações selecionadas")
    pdf.publication(PUB_RAG)
    pdf.publication(PUB_NEUROFUZZY)
    habilidades(pdf, iob=True)
    pdf.section("Idiomas")
    pdf.body("Português (nativo), Inglês e Francês.")
    out = OUT_DIR / "cv-daniel-oliveira-iob.pdf"
    pdf.output(out)
    print(f"OK {out} - {pdf.page_no()} páginas")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--profile", choices=["geral", "iob", "all"], default="all")
    args = parser.parse_args()
    if args.profile in ("geral", "all"):
        gerar_geral()
    if args.profile in ("iob", "all"):
        gerar_iob()


if __name__ == "__main__":
    main()
