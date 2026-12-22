from config import CERTIFICACOES, GENERATED, TRAJETORIA
from minimal import (
    GREY, MONO, SANS, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "trajetoria.svg"
W, H = 1000, 430
X = 64
ROW_H = 72
FIRST_LINE = 92


def build():
    svg = svg_open(W, H, "Trajetória — experiência e formação")
    svg += label(X, 58, "04 — TRAJETÓRIA")

    for i, item in enumerate(TRAJETORIA):
        top = FIRST_LINE + i * ROW_H
        base = top + 34
        delay = 0.15 + i * 0.12
        svg += hairline(X, W - X, top)
        svg += f"""
<g class="rise" style="animation-delay:{delay}s">
  <text x="{X}" y="{base}" font-family="{MONO}" font-size="13"
        fill="{GREY}">{escape(item['periodo'])}</text>
  <text x="240" y="{base}" font-family="{SANS}" font-size="17"
        font-weight="600" fill="{TEXT}">{escape(item['titulo'])}</text>
  <text x="240" y="{base + 24}" font-family="{SANS}" font-size="14"
        fill="{GREY}">{escape(item['descricao'])}</text>
</g>"""

    bottom = FIRST_LINE + len(TRAJETORIA) * ROW_H
    svg += hairline(X, W - X, bottom)
    svg += f"""
<text class="rise" style="animation-delay:0.7s" x="{X}" y="{bottom + 34}"
      font-family="{MONO}" font-size="11.5" fill="{GREY}">{escape(CERTIFICACOES)}</text>
"""
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] trajetoria.svg criado")


if __name__ == "__main__":
    main()
