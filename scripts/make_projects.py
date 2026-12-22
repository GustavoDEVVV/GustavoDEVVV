from config import GENERATED, PROJECTS
from minimal import (
    GREY, MONO, SANS, SERIF, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "projects.svg"
W, H = 1000, 350
X = 64
ROW_H = 76
FIRST_LINE = 92


def build():
    svg = svg_open(W, H, "Projetos em destaque")
    svg += label(X, 58, "03 — PROJETOS")

    for i, project in enumerate(PROJECTS):
        top = FIRST_LINE + i * ROW_H
        base = top + 36
        delay = 0.15 + i * 0.12
        description = " ".join(project["description"])
        svg += hairline(X, W - X, top)
        svg += f"""
<g class="rise" style="animation-delay:{delay}s">
  <text x="{X}" y="{base}" font-family="{SERIF}" font-size="24"
        font-weight="600" fill="{TEXT}">{escape(project['name'])}</text>
  <text x="{X}" y="{base + 24}" font-family="{MONO}" font-size="11"
        fill="{GREY}">{escape(project['stack'])}</text>
  <text x="380" y="{base}" font-family="{SANS}" font-size="15"
        fill="{GREY}">{escape(description)}</text>
  <circle cx="{W - X - len(project['status']) * 7.4 - 16:.0f}" cy="{base - 4}" r="3.5" fill="{TEXT}"/>
  <text x="{W - X}" y="{base}" text-anchor="end" font-family="{MONO}"
        font-size="12" fill="{GREY}">{escape(project['status'])}</text>
</g>"""

    svg += hairline(X, W - X, FIRST_LINE + len(PROJECTS) * ROW_H)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] projects.svg criado")


if __name__ == "__main__":
    main()
