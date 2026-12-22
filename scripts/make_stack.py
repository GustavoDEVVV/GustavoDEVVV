import json

from config import DATA, GENERATED, STACK
from minimal import (
    GREY, MONO, hairline, label, pill_row_left, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "stack.svg"
W, H = 1000, 300
X = 64


def languages_line():
    """Linha fina com as linguagens reais (atualizada pelo workflow)."""
    path = DATA / "languages.json"
    if not path.exists():
        return ""
    try:
        langs = json.loads(path.read_text(encoding="utf-8"))[:6]
    except (ValueError, OSError):
        return ""
    if not langs:
        return ""
    text = " · ".join(f'{l["name"]} {l["percent"]}%' for l in langs)
    return f"""
<text class="rise" style="animation-delay:0.7s" x="{X}" y="256"
      font-family="{MONO}" font-size="12" fill="{GREY}">{escape(text)}</text>"""


def build():
    svg = svg_open(W, H, "Tecnologias — " + ", ".join(sum(STACK, [])))
    svg += label(X, 58, "02 — TECNOLOGIAS")
    for i, row in enumerate(STACK):
        svg += pill_row_left(X, 104 + i * 48, row, delay=0.15 + i * 0.18)
    svg += languages_line()
    svg += hairline(X, W - X, H - 1)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] stack.svg criado")


if __name__ == "__main__":
    main()
