import json

from aurora import (
    MONO, aurora_blobs, grain, label, pill_row, svg_close, svg_open,
)
from config import AURORA, DATA, DIM, GENERATED, STACK
from utils import escape, save_file

OUTPUT = GENERATED / "stack.svg"
W, H = 1000, 264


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
<text class="rise" style="animation-delay:0.9s" x="500" y="228"
      text-anchor="middle" font-family="{MONO}" font-size="13"
      fill="{DIM}">{escape(text)}</text>"""


def build():
    svg = svg_open(W, H, "Tecnologias — " + ", ".join(sum(STACK, [])))
    svg += aurora_blobs([
        (500, 320, 460, 190, AURORA[4], "drift-c", 0.45),
        (500, 120, 380, 150, AURORA[1], "drift-a", 0.25),
        (90, -30, 260, 140, AURORA[0], "drift-a", 0.42),
        (920, -20, 260, 140, AURORA[2], "drift-b", 0.40),
    ])
    svg += grain(W, H, seed=31, opacity=0.04)
    svg += label(500, 52, "TECNOLOGIAS", size=13, spacing=6)
    svg += pill_row(500, 102, STACK[0], delay=0.15, size=15, height=40, pad=24)
    svg += pill_row(500, 160, STACK[1], delay=0.4, size=15, height=40, pad=24)
    svg += languages_line()
    svg += svg_close(W, H)
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] stack.svg criado")


if __name__ == "__main__":
    main()
