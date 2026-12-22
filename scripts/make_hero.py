from config import GENERATED, HERO_PILLS, NAME
from minimal import INK, MONO, PAPER, SERIF, label, pill_row, svg_close, svg_open
from utils import escape, save_file

OUTPUT = GENERATED / "hero.svg"
W, H = 1000, 340


def build():
    svg = svg_open(W, H, f"{NAME} — Full Stack e criador de conteúdo dev", bg=PAPER)
    svg += f"""
<defs>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0%" stop-color="#fafafa"/>
    <stop offset="100%" stop-color="#dcdcdc"/>
  </linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#sky)"/>
"""
    svg += label(500, 66, "RECIFE — PE", delay=0.1, color="#666666")
    # label() é alinhado à esquerda; recentraliza o texto do topo
    svg = svg.replace('<text class="rise" style="animation-delay:0.1s" x="500"',
                      '<text class="rise" style="animation-delay:0.1s" x="500" '
                      'text-anchor="middle"')
    svg += f"""
<text class="rise" style="animation-delay:0.2s" x="500" y="138"
      text-anchor="middle" font-family="{SERIF}" font-size="58"
      font-weight="600" fill="{INK}">{escape(NAME)}</text>
<text class="rise" style="animation-delay:0.35s" x="500" y="172"
      text-anchor="middle" font-family="{MONO}" font-size="15"
      fill="#555555">&lt;/&gt;</text>
"""
    svg += pill_row(500, 218, HERO_PILLS, delay=0.5, dark=False, size=13)

    # Montanhas em camadas de cinza, deriva bem lenta
    svg += """
<g class="pan-a">
  <path d="M-30,340 L-30,300 L170,240 L350,292 L540,228 L720,288
           L880,242 L1030,288 L1030,340 Z" fill="#b8b8b8" opacity="0.65"/>
</g>
<g class="pan-b">
  <path d="M-30,340 L-30,322 L210,272 L430,318 L650,266 L850,314
           L1030,284 L1030,340 Z" fill="#6e6e6e" opacity="0.8"/>
</g>
<path d="M0,340 L0,322 Q260,282 520,314 T1000,306 L1000,340 Z" fill="#111111"/>
"""
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] hero.svg criado")


if __name__ == "__main__":
    main()
