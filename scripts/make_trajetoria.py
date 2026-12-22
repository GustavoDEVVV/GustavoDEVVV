from config import GENERATED, TRAJETORIA
from minimal import (
    GREY, MONO, SANS, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "trajetoria.svg"
W = 1000
X = 64
ROW_H = 72
FIRST_LINE = 92


def build():
    height = FIRST_LINE + len(TRAJETORIA) * ROW_H + 28
    svg = svg_open(W, height, "Formação — " + ", ".join(
        item["titulo"] for item in TRAJETORIA))
    svg += label(X, 58, "04 — FORMAÇÃO")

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

    svg += hairline(X, W - X, FIRST_LINE + len(TRAJETORIA) * ROW_H)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] trajetoria.svg criado")


if __name__ == "__main__":
    main()
