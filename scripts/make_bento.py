from config import ABOUT_LINES, ABOUT_POINTS, GENERATED
from minimal import (
    GREY, MONO, SANS, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "bento.svg"
W = 1000
X = 64
LINE_H = 27
POINT_H = 26


def build():
    # Altura calculada a partir do texto: editar o config não quebra o layout
    text_top = 102
    points_top = text_top + len(ABOUT_LINES) * LINE_H + 34
    height = points_top + len(ABOUT_POINTS) * POINT_H + 26

    svg = svg_open(W, height, "Sobre — " + " ".join(ABOUT_LINES))
    svg += label(X, 58, "01 — SOBRE")
    for i, line in enumerate(ABOUT_LINES):
        svg += f"""
<text class="rise" style="animation-delay:{0.15 + i * 0.08}s" x="{X}"
      y="{text_top + i * LINE_H}" font-family="{SANS}" font-size="17"
      fill="{TEXT}">{escape(line)}</text>"""
    for i, point in enumerate(ABOUT_POINTS):
        svg += f"""
<text class="rise" style="animation-delay:{0.6 + i * 0.1}s" x="{X}"
      y="{points_top + i * POINT_H}" font-family="{MONO}" font-size="13"
      fill="{GREY}">— {escape(point)}</text>"""

    # Órbita minimalista à direita
    cx, cy = 815, height // 2
    svg += f"""
<g class="rise" style="animation-delay:0.4s">
  <circle cx="{cx}" cy="{cy}" r="78" fill="none" stroke="#2a2a2a"/>
  <circle cx="{cx}" cy="{cy}" r="46" fill="none" stroke="#2a2a2a"/>
  <circle cx="{cx}" cy="{cy}" r="4" fill="{TEXT}"/>
  <circle r="3.5" fill="{TEXT}">
    <animateMotion dur="16s" repeatCount="indefinite"
      path="M {cx - 78},{cy} a 78,78 0 1,0 156,0 a 78,78 0 1,0 -156,0"/>
  </circle>
  <circle r="2.5" fill="{GREY}">
    <animateMotion dur="10s" repeatCount="indefinite"
      path="M {cx + 46},{cy} a 46,46 0 1,1 -92,0 a 46,46 0 1,1 92,0"/>
  </circle>
  <path d="M {cx + 96} {cy - 84} l 2 6 l 6 2 l -6 2 l -2 6 l -2 -6
           l -6 -2 l 6 -2 Z" fill="{TEXT}"/>
</g>
"""
    svg += hairline(X, W - X, height - 1)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] bento.svg criado")


if __name__ == "__main__":
    main()
