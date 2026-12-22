"""
Motor visual "aurora": fundo escuro com brilhos coloridos desfocados
que derivam lentamente, grão sutil e entradas suaves.

Tudo é SVG autocontido (CSS + SMIL internos), então anima dentro
do README do GitHub sem depender de fontes ou arquivos externos.
"""

from config import AURORA, BG, BORDER, DIM, TEXT
from utils import escape

SERIF = "Georgia, 'DejaVu Serif', 'Times New Roman', Times, serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SF Mono', Consolas, 'Liberation Mono', monospace"

STYLE = """
<style>
  .rise { animation: rise .9s cubic-bezier(.2,.7,.2,1) both; }
  @keyframes rise {
    from { opacity: 0; transform: translateY(16px); }
    to   { opacity: 1; transform: translateY(0); }
  }
  .drift-a { animation: drift-a 16s ease-in-out infinite alternate; }
  .drift-b { animation: drift-b 20s ease-in-out infinite alternate; }
  .drift-c { animation: drift-c 24s ease-in-out infinite alternate; }
  @keyframes drift-a {
    from { transform: translate(0,0) scale(1); }
    to   { transform: translate(80px,30px) scale(1.18); }
  }
  @keyframes drift-b {
    from { transform: translate(0,0) scale(1.12); }
    to   { transform: translate(-90px,20px) scale(1); }
  }
  @keyframes drift-c {
    from { transform: translate(0,10px); }
    to   { transform: translate(50px,-30px); }
  }
  .pulse { animation: pulse 2.2s ease-in-out infinite; }
  @keyframes pulse { 0%,100% { opacity: 1; } 50% { opacity: .25; } }
  .twinkle { animation: twinkle 3.4s ease-in-out infinite; }
  @keyframes twinkle { 0%,100% { opacity: .15; } 50% { opacity: .9; } }
</style>
"""


def svg_open(width, height, title):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
     viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
{STYLE}
<defs>
  <radialGradient id="vignette" cx="50%" cy="42%" r="75%">
    <stop offset="55%" stop-color="#000000" stop-opacity="0"/>
    <stop offset="100%" stop-color="#000000" stop-opacity="0.55"/>
  </radialGradient>
  <clipPath id="frame">
    <rect width="{width}" height="{height}" rx="22"/>
  </clipPath>
</defs>
<rect width="{width}" height="{height}" rx="22" fill="{BG}"/>
<g clip-path="url(#frame)">
"""


def svg_close(width, height):
    return f"""
  <rect width="{width}" height="{height}" rx="22" fill="url(#vignette)"/>
</g>
<rect width="{width}" height="{height}" rx="22" fill="none"
      stroke="{BORDER}" stroke-width="1"/>
</svg>
"""


def aurora_gradient(color):
    """Gradiente radial que apaga a cor nas bordas (brilho suave)."""
    gid = "aurora-" + color.lstrip("#")
    return f"""
<radialGradient id="{gid}" cx="50%" cy="50%" r="50%">
  <stop offset="0%" stop-color="{color}" stop-opacity="0.9"/>
  <stop offset="55%" stop-color="{color}" stop-opacity="0.45"/>
  <stop offset="100%" stop-color="{color}" stop-opacity="0"/>
</radialGradient>"""


def aurora_fill(color):
    return f"url(#aurora-{color.lstrip('#')})"


def aurora_blobs(blobs):
    """
    blobs: lista de (cx, cy, rx, ry, cor, classe, opacidade)
    Cada brilho é uma elipse com gradiente radial que deriva devagar.
    """
    out = ["<defs>"]
    out += [aurora_gradient(c) for c in dict.fromkeys(b[4] for b in blobs)]
    out.append("</defs>")
    for cx, cy, rx, ry, color, cls, opacity in blobs:
        out.append(
            f'<ellipse class="{cls}" cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" '
            f'fill="{aurora_fill(color)}" opacity="{opacity}"/>'
        )
    return "\n".join(out)


def grain(width, height, seed=7, opacity=0.05):
    return f"""
<filter id="grain{seed}">
  <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2"
                seed="{seed}" stitchTiles="stitch"/>
  <feColorMatrix type="saturate" values="0"/>
</filter>
<rect width="{width}" height="{height}" rx="22" clip-path="url(#frame)" filter="url(#grain{seed})"
      opacity="{opacity}"/>
"""


def label(x, y, text, anchor="middle", delay=0, size=12, spacing=4):
    return (
        f'<text class="rise" style="animation-delay:{delay}s" x="{x}" y="{y}" '
        f'text-anchor="{anchor}" font-family="{SANS}" font-size="{size}" '
        f'letter-spacing="{spacing}" fill="{DIM}">{escape(text)}</text>'
    )


def pill(cx, cy, text, delay=0, size=14, pad=20, height=34):
    width = int(len(text) * size * 0.58) + pad * 2
    x = cx - width / 2
    y = cy - height / 2
    return f"""
<g class="rise" style="animation-delay:{delay}s">
  <rect x="{x:.0f}" y="{y:.0f}" width="{width}" height="{height}"
        rx="{height // 2}" fill="rgba(255,255,255,0.05)"
        stroke="rgba(255,255,255,0.14)"/>
  <text x="{cx}" y="{cy + size * 0.36:.0f}" text-anchor="middle"
        font-family="{SANS}" font-size="{size}" fill="{TEXT}">{escape(text)}</text>
</g>""", width


def pill_row(cx, cy, texts, delay=0, size=14, gap=12, height=34, pad=20):
    widths = [int(len(t) * size * 0.58) + pad * 2 for t in texts]
    total = sum(widths) + gap * (len(texts) - 1)
    x = cx - total / 2
    out = []
    for i, (text, width) in enumerate(zip(texts, widths)):
        svg, _ = pill(
            x + width / 2, cy, text,
            delay=delay + i * 0.12, size=size, pad=pad, height=height,
        )
        out.append(svg)
        x += width + gap
    return "\n".join(out)


def stars(points):
    out = []
    for i, (x, y, r) in enumerate(points):
        out.append(
            f'<circle class="twinkle" style="animation-delay:{i * 0.7}s" '
            f'cx="{x}" cy="{y}" r="{r}" fill="#ffffff"/>'
        )
    return "\n".join(out)
