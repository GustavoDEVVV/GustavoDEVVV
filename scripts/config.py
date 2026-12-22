from pathlib import Path


ROOT = Path(__file__).parent.parent

GENERATED = ROOT / "generated"

DATA = ROOT / "data"


# ======================
# IDENTIDADE
# ======================

NAME = "Gustavo Domingues"

USERNAME = "GustavoDEVVV"

ROLE = "Full Stack Developer (Focus in Front End and UX)"

# Linha espaçada do hero, no estilo "DESIGN · CODE · CREATE"
TAGLINE = "FULL STACK · FRONT-END · UX"

# Pílulas do hero
HERO_PILLS = ["front-end", "ux design", "dev content"]


# ======================
# BENTO (sobre)
# ======================

ABOUT_TITLE = ["Building interfaces", "that feel alive."]

ABOUT_LINES = [
    "> full stack developer, foco em front-end e UX",
    "> criador do DevQuest e do @gusta_dev0",
]

BENTO_CARDS = [
    {
        "label": "ALWAYS LEARNING",
        "lines": ["aprendendo em público,", "um projeto por vez"],
        "hue": "#7c3aed",
    },
    {
        "label": "CRAFT MATTERS",
        "lines": ["detalhe, movimento e UX", "em cada tela"],
        "hue": "#0ea5e9",
    },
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
        "status": "Active",
        "hue": "#0f766e",
    },
    {
        "name": "CodeMorph",
        "description": ["Converte HTML em", "componentes usando IA"],
        "stack": "React · Flask · AI",
        "status": "Development",
        "hue": "#6d28d9",
    },
    {
        "name": "Dashboard Java",
        "description": ["Dashboard analítico", "com Spring Boot"],
        "stack": "Java · Spring · SQL",
        "status": "Completed",
        "hue": "#991b1b",
    },
]


# ======================
# SOCIAIS
# ======================

SOCIALS = [
    {"id": "linkedin", "label": "LinkedIn", "width": 136},
    {"id": "instagram", "label": "Instagram", "width": 148},
    {"id": "devquest", "label": "DevQuest", "width": 142},
    {"id": "email", "label": "Email", "width": 108},
]
