from pathlib import Path


ROOT = Path(__file__).parent.parent

GENERATED = ROOT / "generated"

DATA = ROOT / "data"


# ======================
# IDENTIDADE
# ======================

NAME = "Gustavo Domingues"

USERNAME = "GustavoDEVVV"

ROLE = "Desenvolvedor Full Stack (foco em Front-End e UX)"

# Pílulas do hero
HERO_PILLS = ["Full Stack", "Criador de conteúdo dev"]


# ======================
# SOBRE
# ======================

ABOUT_LINES = [
    "Desenvolvedor Full Stack Júnior — React & Python.",
    "Construo aplicações web completas: da interface e UX",
    "às APIs, banco de dados e deploy.",
]

ABOUT_POINTS = [
    "buscando a primeira oportunidade full stack júnior",
    "criador do DevQuest e de conteúdo dev no @gusta_dev0",
    "inglês intermediário — leitura e documentação técnica",
    "Recife — PE",
]


# ======================
# TRAJETÓRIA (currículo)
# ======================

TRAJETORIA = [
    {
        "periodo": "2025",
        "titulo": "Banco do Brasil / Embarque Digital",
        "descricao": "Pipeline de OCR em Python e NLP para documentos",
    },
    {
        "periodo": "2024",
        "titulo": "ONG Instituto Solidários",
        "descricao": "Front-end & UX voluntário — site institucional em produção",
    },
    {
        "periodo": "2022 — 2025",
        "titulo": "Análise e Desenvolvimento de Sistemas",
        "descricao": "Faculdade Católica Imaculada Conceição do Recife (FICR)",
    },
    {
        "periodo": "até 2027",
        "titulo": "Design de Artefatos Digitais",
        "descricao": "Cesar School — em andamento",
    },
]

CERTIFICACOES = "Certificações: ReactJS e Python (Rocketseat) · UI/UX & Figma (Tera) · Java e Cloud (Accenture e DIO)"


# ======================
# CORES (aurora)
# ======================

BG = "#05070a"

CARD = "#0b0e13"

BORDER = "rgba(255,255,255,0.08)"

TEXT = "#f5f7fa"

DIM = "#9aa4b2"

PRIMARY = "#58a6ff"

GREEN = "#3fb950"

# Tons das auroras de fundo
AURORA = ["#0f766e", "#16a34a", "#6d28d9", "#991b1b", "#1d4ed8"]


# ======================
# STACK
# ======================

STACK = [
    ["React", "JavaScript", "Python", "Flask", "Java"],
    ["Spring Boot", "PostgreSQL", "SQLAlchemy", "Docker", "Git"],
    ["Vite", "GSAP", "APIs REST", "Figma", "Vercel"],
]

LANGUAGES = []


# ======================
# PROJETOS
# ======================

PROJECTS = [
    {
        "name": "Axis",
        "description": ["Educação financeira com IA e mercado em tempo real"],
        "stack": "React · Flask · PostgreSQL · Gemini",
        "link": "axis-azure.vercel.app",
    },
    {
        "name": "CodeMorph",
        "description": ["Converte HTML em componentes React, Vue e Angular com IA"],
        "stack": "React · Flask · IA Generativa · Lighthouse 95",
        "link": "code-morph-wine.vercel.app",
    },
    {
        "name": "Movimente",
        "description": ["Jogos com detecção de movimento e gestos no navegador"],
        "stack": "React · Vite · MediaPipe.js · GSAP",
        "link": "movimente-ruddy.vercel.app",
    },
    {
        "name": "Dashboard Java",
        "description": ["CRUD completo com API REST e validação no back-end"],
        "stack": "Java · Spring Boot · SQL · Docker",
        "link": "dash-board-java.vercel.app",
    },
]


# ======================
# SOCIAIS
# ======================

SOCIALS = [
    {"id": "linkedin", "label": "LinkedIn", "width": 136},
    {"id": "instagram", "label": "Instagram", "width": 148},
    {"id": "portfolio", "label": "Portfólio", "width": 140},
    {"id": "devquest", "label": "DevQuest", "width": 142},
    {"id": "email", "label": "Email", "width": 108},
]
