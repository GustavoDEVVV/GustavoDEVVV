import json
import math

from config import DATA, GENERATED, STACK
from minimal import (
    GREY, MONO, SANS, TEXT, hairline, label, pill_row_left, svg_close,
    svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "stack.svg"
W, H = 1000, 320
X = 64

# Tons de cinza do gráfico, do maior para o menor
SHADES = ["#ededed", "#bdbdbd", "#8a8a8a", "#5c5c5c", "#3d3d3d", "#2a2a2a"]


def load_languages():
    """Linguagens reais dos repos (data/languages.json, atualizado
    todo dia pelo workflow a partir da API do GitHub)."""
    path = DATA / "languages.json"
    if not path.exists():
        return []
    try:
        return json.loads(path.read_text(encoding="utf-8"))[:6]
    except (ValueError, OSError):
        return []


def donut(langs):
    cx, cy, r, stroke = 732, 182, 55, 23
    circ = 2 * math.pi * r
    total = sum(lang["percent"] for lang in langs) or 100
    out = ['<g class="rise" style="animation-delay:0.5s">']
    out.append(
        f'<text x="664" y="86" font-family="{MONO}" font-size="11" '
        f'letter-spacing="2" fill="{GREY}">LINGUAGENS NOS REPOS</text>')
    offset = 0.0
    for i, lang in enumerate(langs):
        seg = circ * lang["percent"] / total
        out.append(
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" '
            f'stroke="{SHADES[i % len(SHADES)]}" stroke-width="{stroke}" '
            f'stroke-dasharray="{max(seg - 2, 1):.1f} {circ:.1f}" '
            f'stroke-dashoffset="{-offset:.1f}" '
            f'transform="rotate(-90 {cx} {cy})"/>')
        offset += seg
    top = langs[0]
    out.append(
        f'<text x="{cx}" y="{cy - 2}" text-anchor="middle" '
        f'font-family="{SANS}" font-size="21" font-weight="700" '
        f'fill="{TEXT}">{top["percent"]}%</text>')
    out.append(
        f'<text x="{cx}" y="{cy + 20}" text-anchor="middle" '
        f'font-family="{MONO}" font-size="11" letter-spacing="2" '
        f'fill="{GREY}">{escape(top["name"].upper())}</text>')

    # Legenda à direita do gráfico
    for i, lang in enumerate(langs):
        y = 118 + i * 28
        out.append(
            f'<circle cx="820" cy="{y - 4}" r="5" '
            f'fill="{SHADES[i % len(SHADES)]}"/>')
        out.append(
            f'<text x="832" y="{y}" font-family="{SANS}" font-size="12.5" '
            f'fill="{TEXT}">{escape(lang["name"])}</text>')
        out.append(
            f'<text x="{W - X}" y="{y}" text-anchor="end" '
            f'font-family="{MONO}" font-size="11" fill="{GREY}">'
            f'{lang["percent"]}%</text>')
    out.append("</g>")
    return "\n".join(out)


def build():
    svg = svg_open(W, H, "Tecnologias — " + ", ".join(sum(STACK, [])))
    svg += label(X, 58, "02 — TECNOLOGIAS")
    index = 0
    for i, row in enumerate(STACK):
        svg += pill_row_left(X, 112 + i * 52, row,
                             delay=0.15 + i * 0.18, hi_start=index)
        index += len(row)
    langs = load_languages()
    if langs:
        svg += donut(langs)
    svg += hairline(X, W - X, H - 1)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] stack.svg criado")


if __name__ == "__main__":
    main()
