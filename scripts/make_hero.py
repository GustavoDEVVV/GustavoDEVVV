from aurora import (
    SERIF, aurora_blobs, grain, label, pill_row, stars, svg_close, svg_open,
)
from config import AURORA, GENERATED, HERO_PILLS, NAME, TAGLINE, TEXT
from utils import escape, save_file

OUTPUT = GENERATED / "hero.svg"
W, H = 1000, 400


def build():
    svg = svg_open(W, H, f"{NAME} — {TAGLINE}")

    svg += aurora_blobs([
        (180, 60, 340, 190, AURORA[0], "drift-a", 0.55),    # teal, topo-esq
        (830, 40, 320, 180, AURORA[2], "drift-b", 0.48),    # roxo, topo-dir
        (520, 430, 420, 200, AURORA[1], "drift-c", 0.40),   # verde, base
        (60, 360, 240, 150, AURORA[3], "drift-b", 0.32),    # vermelho, canto
    ])
    svg += grain(W, H, seed=11)
    svg += stars([(120, 90, 1.6), (880, 120, 1.4), (760, 300, 1.2),
                  (210, 310, 1.3), (500, 60, 1.1)])

    # Nome com brilho que atravessa o texto
    svg += f"""
<defs>
  <linearGradient id="nameGrad" x1="0%" y1="0%" x2="100%" y2="0%">
    <stop offset="0%" stop-color="{TEXT}"/>
    <stop offset="45%" stop-color="{TEXT}"/>
    <stop offset="55%" stop-color="#bfdbfe"/>
    <stop offset="65%" stop-color="{TEXT}"/>
    <stop offset="100%" stop-color="{TEXT}"/>
    <animate attributeName="x1" values="-60%;40%" dur="6s"
             repeatCount="indefinite"/>
    <animate attributeName="x2" values="40%;140%" dur="6s"
             repeatCount="indefinite"/>
  </linearGradient>
</defs>
<text class="rise" x="500" y="185" text-anchor="middle"
      font-family="{SERIF}" font-size="72" font-weight="600"
      fill="url(#nameGrad)">{escape(NAME)}</text>
"""

    svg += label(500, 232, TAGLINE, delay=0.25, size=15, spacing=7)
    svg += pill_row(500, 292, HERO_PILLS, delay=0.45, size=14)
    svg += svg_close(W, H)
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] hero.svg criado")


if __name__ == "__main__":
    main()
