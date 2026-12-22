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
    "Desenvolvedor full stack com foco em front-end e UX.",
    "Crio o DevQuest, um RPG para aprender programação, e",
    "compartilho a jornada como criador de conteúdo dev.",
]

ABOUT_POINTS = [
    "criador do DevQuest",
    "conteúdo dev no @gusta_dev0",
    "Recife — PE",
]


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
    ["React", "JavaScript", "Python", "Java", "Flask"],
    ["Spring", "PostgreSQL", "Docker", "Figma", "Git"],
]

LANGUAGES = []


# ======================
# PROJETOS
# ======================

PROJECTS = [
    {
        "name": "Axis",
        "description": ["Plataforma financeira", "com IA generativa"],
        "stack": "React · Flask · PostgreSQL · Gemini",
        "status": "Ativo",
        "hue": "#0f766e",
    },
    {
        "name": "CodeMorph",
        "description": ["Converte HTML em", "componentes usando IA"],
        "stack": "React · Flask · AI",
        "status": "Em desenvolvimento",
        "hue": "#6d28d9",
    },
    {
        "name": "Dashboard Java",
        "description": ["Dashboard analítico", "com Spring Boot"],
        "stack": "Java · Spring · SQL",
        "status": "Concluído",
        "hue": "#991b1b",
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
