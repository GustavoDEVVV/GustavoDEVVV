import re

from config import GENERATED, PROJECTS
from minimal import (
    GREY, MONO, SANS, SERIF, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

W = 1000
X = 64
ROW_H = 76
FIRST_LINE = 92


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def row_content(project, top, delay=0):
    """Conteúdo de uma linha de projeto, desenhado a partir de `top`."""
    base = top + 36
    description = " ".join(project["description"])
    return f"""
<g class="rise" style="animation-delay:{delay}s">
  <text x="{X}" y="{base}" font-family="{SERIF}" font-size="24"
        font-weight="600" fill="{TEXT}">{escape(project['name'])}</text>
  <text x="{X}" y="{base + 24}" font-family="{MONO}" font-size="11"
        fill="{GREY}">{escape(project['stack'])}</text>
  <text x="370" y="{base}" font-family="{SANS}" font-size="15"
        fill="{GREY}">{escape(description)}</text>
  <text x="{W - X}" y="{base}" text-anchor="end" font-family="{SANS}"
        font-size="16" fill="{GREY}">&#8599;</text>
  <text x="{W - X}" y="{base + 24}" text-anchor="end" font-family="{MONO}"
        font-size="11" fill="{GREY}">{escape(project['link'])}</text>
</g>"""


def build_combined():
    """Seção inteira num SVG só (referência/preview)."""
    height = FIRST_LINE + len(PROJECTS) * ROW_H + 30
    svg = svg_open(W, height, "Projetos em destaque")
    svg += label(X, 58, "03 — PROJETOS")
    for i, project in enumerate(PROJECTS):
        top = FIRST_LINE + i * ROW_H
        svg += hairline(X, W - X, top)
        svg += row_content(project, top, delay=0.15 + i * 0.12)
    svg += hairline(X, W - X, FIRST_LINE + len(PROJECTS) * ROW_H)
    svg += svg_close()
    return svg


def build_header():
    svg = svg_open(W, FIRST_LINE, "Projetos em destaque")
    svg += label(X, 58, "03 — PROJETOS")
    svg += hairline(X, W - X, FIRST_LINE - 1)
    svg += svg_close()
    return svg


def build_row(project, index):
    """Uma linha por SVG: no README cada uma vira um link clicável."""
    svg = svg_open(W, ROW_H, f"{project['name']} — {project['link']}")
    svg += row_content(project, 0, delay=0.1 + index * 0.1)
    svg += hairline(X, W - X, ROW_H - 1)
    svg += svg_close()
    return svg


def main():
    save_file(GENERATED / "projects.svg", build_combined())
    save_file(GENERATED / "projects-header.svg", build_header())
    for i, project in enumerate(PROJECTS):
        save_file(GENERATED / f"project-{slug(project['name'])}.svg",
                  build_row(project, i))
    print("[OK] projects.svg + linhas clicáveis criados")


if __name__ == "__main__":
    main()
