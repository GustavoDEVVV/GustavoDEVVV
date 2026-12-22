from aurora import (
    SANS, SERIF, aurora_fill, aurora_gradient, grain, label, stars,
    svg_close, svg_open,
)
from config import ABOUT_LINES, ABOUT_TITLE, BENTO_CARDS, DIM, GENERATED, TEXT
from utils import escape, save_file

OUTPUT = GENERATED / "bento.svg"
W, H = 1000, 356

# Cartão principal à esquerda, dois menores empilhados à direita
MAIN = (12, 12, 624, 332)
SIDE_X, SIDE_W, SIDE_H = 652, 336, 158


def card(x, y, w, h, hue, delay, seed):
    return f"""
<g class="rise" style="animation-delay:{delay}s">
  <clipPath id="clip{seed}">
    <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20"/>
  </clipPath>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="#0b0e13"/>
  <defs>{aurora_gradient(hue)}</defs>
  <g clip-path="url(#clip{seed})">
    <ellipse class="drift-a" cx="{x + w * 0.25:.0f}" cy="{y + h * 0.95:.0f}"
             rx="{w * 0.65:.0f}" ry="{h * 0.9:.0f}" fill="{aurora_fill(hue)}"
             opacity="0.75"/>
    <ellipse class="drift-b" cx="{x + w * 0.9:.0f}" cy="{y - 10}"
             rx="{w * 0.5:.0f}" ry="{h * 0.7:.0f}" fill="{aurora_fill(hue)}"
             opacity="0.5"/>
  </g>
  <rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="none"
        stroke="rgba(255,255,255,0.09)"/>
</g>"""


def build():
    svg = svg_open(W, H, "Sobre — " + " ".join(ABOUT_TITLE))
    svg += grain(W, H, seed=23, opacity=0.04)

    # --- cartão principal (about) ---
    x, y, w, h = MAIN
    svg += card(x, y, w, h, "#991b1b", 0, 1)
    svg += label(x + 36, y + 52, "SOBRE", anchor="start", delay=0.1)
    for i, line in enumerate(ABOUT_TITLE):
        svg += f"""
<text class="rise" style="animation-delay:{0.2 + i * 0.15}s"
      x="{x + 36}" y="{y + 112 + i * 52}" font-family="{SERIF}"
      font-size="44" font-weight="600" fill="{TEXT}">{escape(line)}</text>"""
    for i, line in enumerate(ABOUT_LINES):
        svg += f"""
<text class="rise" style="animation-delay:{0.55 + i * 0.15}s"
      x="{x + 36}" y="{y + 248 + i * 30}" font-family="{SANS}"
      font-size="16" fill="{DIM}">{escape(line)}</text>"""
    svg += stars([(x + 520, y + 60, 1.5), (x + 555, y + 120, 1.2)])

    # --- cartões laterais ---
    for i, item in enumerate(BENTO_CARDS):
        cy = 12 + i * (SIDE_H + 16)
        svg += card(SIDE_X, cy, SIDE_W, SIDE_H, item["hue"], 0.2 + i * 0.15, 2 + i)
        svg += label(SIDE_X + SIDE_W / 2, cy + 56, item["label"],
                     delay=0.35 + i * 0.15, size=13, spacing=5)
        for j, line in enumerate(item["lines"]):
            svg += f"""
<text class="rise" style="animation-delay:{0.45 + i * 0.15 + j * 0.1}s"
      x="{SIDE_X + SIDE_W / 2}" y="{cy + 92 + j * 24}" text-anchor="middle"
      font-family="{SANS}" font-size="15" fill="{DIM}">{escape(line)}</text>"""
        # faísca decorativa
        sx, sy = SIDE_X + SIDE_W / 2, cy + SIDE_H - 26
        svg += f"""
<path class="twinkle" style="animation-delay:{i * 1.3}s"
      d="M {sx} {sy - 8} L {sx + 2.5} {sy - 2.5} L {sx + 8} {sy}
         L {sx + 2.5} {sy + 2.5} L {sx} {sy + 8} L {sx - 2.5} {sy + 2.5}
         L {sx - 8} {sy} L {sx - 2.5} {sy - 2.5} Z" fill="{TEXT}"/>"""

    svg += svg_close(W, H)
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] bento.svg criado")


if __name__ == "__main__":
    main()
