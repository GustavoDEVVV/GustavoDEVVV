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


def astronaut_scene(cx, cy):
    """Astronauta em linha fina flutuando, planetinhas orbitando ao redor."""
    # Órbitas inclinadas (atrás do astronauta)
    orbits = f"""
<g class="rise" style="animation-delay:0.4s">
  <g transform="rotate(-18 {cx} {cy})">
    <ellipse cx="{cx}" cy="{cy}" rx="128" ry="54" fill="none"
             stroke="#2a2a2a" stroke-dasharray="2 6"/>
  </g>
  <g transform="rotate(26 {cx} {cy})">
    <ellipse cx="{cx}" cy="{cy}" rx="104" ry="72" fill="none"
             stroke="#222222" stroke-dasharray="2 6"/>
  </g>
  <path class="twinkle" d="M {cx + 118} {cy - 104} l 2 6 l 6 2 l -6 2
        l -2 6 l -2 -6 l -6 -2 l 6 -2 Z" fill="{TEXT}"/>
  <path class="twinkle" style="animation-delay:1.4s"
        d="M {cx - 126} {cy + 84} l 1.6 5 l 5 1.6 l -5 1.6 l -1.6 5
           l -1.6 -5 l -5 -1.6 l 5 -1.6 Z" fill="{GREY}"/>
  <circle class="twinkle" style="animation-delay:0.7s"
          cx="{cx - 108}" cy="{cy - 92}" r="1.8" fill="{TEXT}"/>
</g>
"""

    # Astronauta: membros como tubos (traço claro por baixo, escuro por cima)
    limbs = [
        "M -24,-16 Q -52,-4 -56,24",    # braço esquerdo, relaxado
        "M 24,-18 Q 50,-32 57,-58",     # braço direito, acenando
        "M -12,34 Q -27,62 -18,88",     # perna esquerda
        "M 14,34 Q 35,56 31,84",        # perna direita
    ]
    limb_svg = ""
    for d in limbs:
        limb_svg += f"""
  <path d="{d}" fill="none" stroke="{TEXT}" stroke-width="14"
        stroke-linecap="round"/>
  <path d="{d}" fill="none" stroke="#161616" stroke-width="10"
        stroke-linecap="round"/>"""

    astronaut = f"""
<g transform="translate({cx} {cy}) scale(1.15)">
 <g class="float">
  <path d="M -28,12 Q -80,34 -72,84" fill="none" stroke="{GREY}"
        stroke-width="1.6" stroke-dasharray="3 5"/>
  <circle cx="-72" cy="86" r="3" fill="none" stroke="{GREY}"/>
  <rect x="-42" y="-30" width="24" height="62" rx="10"
        fill="#141414" stroke="{GREY}" stroke-width="1.6"/>
  {limb_svg}
  <circle cx="-56" cy="28" r="8.5" fill="#161616" stroke="{TEXT}" stroke-width="2"/>
  <circle cx="58" cy="-62" r="8.5" fill="#161616" stroke="{TEXT}" stroke-width="2"/>
  <ellipse cx="-17" cy="92" rx="11" ry="6" fill="#161616"
           stroke="{TEXT}" stroke-width="2"/>
  <ellipse cx="32" cy="88" rx="11" ry="6" fill="#161616"
           stroke="{TEXT}" stroke-width="2"/>
  <rect x="-27" y="-32" width="54" height="70" rx="21"
        fill="#161616" stroke="{TEXT}" stroke-width="2.2"/>
  <rect x="-14" y="-14" width="28" height="21" rx="5"
        fill="none" stroke="{GREY}" stroke-width="1.5"/>
  <circle cx="-6" cy="-7" r="2.4" fill="{TEXT}"/>
  <circle cx="3" cy="-7" r="2.4" fill="{GREY}"/>
  <line x1="-11" y1="1" x2="11" y2="1" stroke="{GREY}" stroke-width="1.5"/>
  <line x1="-24" y1="24" x2="24" y2="24" stroke="{GREY}" stroke-width="1.5"/>
  <circle cx="0" cy="-60" r="31" fill="#101010"
          stroke="{TEXT}" stroke-width="2.4"/>
  <ellipse cx="3" cy="-60" rx="19" ry="15.5" fill="#2b2b2b"
           stroke="{GREY}" stroke-width="1.5"/>
  <path d="M -9,-70 Q -2,-76 8,-74" fill="none" stroke="{TEXT}"
        stroke-width="2.4" stroke-linecap="round"/>
 </g>
</g>
"""

    # Planetinhas orbitando (na frente)
    planets = f"""
<g transform="rotate(-18 {cx} {cy})">
  <g transform="translate({cx - 112} {cy - 46})">
    <animateMotion dur="18s" begin="-3s" repeatCount="indefinite"
      path="M {cx - 128},{cy} a 128,54 0 1,0 256,0 a 128,54 0 1,0 -256,0"/>
    <circle r="10" fill="#d9d9d9"/>
    <ellipse rx="18" ry="5" fill="none" stroke="{TEXT}" stroke-width="1.6"
             transform="rotate(-16)"/>
  </g>
</g>
<g transform="rotate(26 {cx} {cy})">
  <g transform="translate({cx + 118} {cy + 58})">
    <animateMotion dur="12s" begin="-2s" repeatCount="indefinite"
      path="M {cx + 104},{cy} a 104,72 0 1,1 -208,0 a 104,72 0 1,1 208,0"/>
    <circle r="6.5" fill="#9a9a9a"/>
    <circle cx="-2" cy="-1.5" r="1.6" fill="#6e6e6e"/>
    <circle cx="2.4" cy="2" r="1.2" fill="#6e6e6e"/>
  </g>
</g>
<g transform="rotate(-18 {cx} {cy})">
  <g transform="translate({cx - 58} {cy + 108})">
    <animateMotion dur="9s" begin="-4.5s" repeatCount="indefinite"
      path="M {cx - 128},{cy} a 128,54 0 1,0 256,0 a 128,54 0 1,0 -256,0"/>
    <circle r="4" fill="{TEXT}"/>
  </g>
</g>
"""
    return orbits + astronaut + planets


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

    svg += astronaut_scene(800, height // 2)
    svg += hairline(X, W - X, height - 1)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] bento.svg criado")


if __name__ == "__main__":
    main()
