"""
Motor visual minimalista: preto, branco e cinza, linhas finas,
muito respiro e só animações discretas (fade e deriva lenta).
"""

from utils import escape

SERIF = "Georgia, 'DejaVu Serif', 'Times New Roman', Times, serif"
SANS = "-apple-system, 'Segoe UI', Helvetica, Arial, sans-serif"
MONO = "'SF Mono', Consolas, 'Liberation Mono', monospace"

INK = "#111111"       # texto sobre fundo claro
PAPER = "#f4f4f2"     # fundo claro do hero
DARK = "#0a0a0a"      # fundo das seções
TEXT = "#ededed"      # texto sobre fundo escuro
GREY = "#8a8a8a"      # texto secundário
LINE = "#262626"      # linhas finas sobre escuro

STYLE = """
<style>
  .rise { animation: rise .8s cubic-bezier(.2,.7,.2,1) both; }
  @keyframes rise {
    from { opacity: 0; transform: translateY(10px); }
    to   { opacity: 1; transform: translateY(0); }
  }
  .pan-a { animation: pan-a 18s ease-in-out infinite alternate; }
  .pan-b { animation: pan-b 24s ease-in-out infinite alternate; }
  @keyframes pan-a { from { transform: translateX(-6px); }
                     to   { transform: translateX(6px); } }
  @keyframes pan-b { from { transform: translateX(5px); }
                     to   { transform: translateX(-5px); } }
  .float { animation: float 6s ease-in-out infinite alternate;
           transform-box: fill-box; transform-origin: center; }
  @keyframes float {
    from { transform: translateY(-7px) rotate(-2deg); }
    to   { transform: translateY(7px) rotate(2deg); }
  }
  .twinkle { animation: twinkle 3.2s ease-in-out infinite; }
  @keyframes twinkle { 0%,100% { opacity: .2; } 50% { opacity: 1; } }
  .pill rect, .pill text { transition: fill .25s ease; }
  .pill:hover rect { fill: #ededed; }
  .pill:hover text { fill: #111111; }
  .hi rect { animation: hi-rect 15s ease-in-out infinite;
             animation-delay: var(--d, 0s); }
  .hi text { animation: hi-text 15s ease-in-out infinite;
             animation-delay: var(--d, 0s); }
  @keyframes hi-rect {
    0%, 9%, 100% { fill: rgba(237,237,237,0); }
    2.5%, 6.5%   { fill: #ededed; }
  }
  @keyframes hi-text {
    0%, 9%, 100% { fill: #ededed; }
    2.5%, 6.5%   { fill: #111111; }
  }
  .blink { animation: blink 1.2s steps(1) infinite; }
  @keyframes blink { 0%,60% { opacity: 1; } 61%,100% { opacity: 0; } }
</style>
"""


def svg_open(width, height, title, bg=DARK):
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}"
     viewBox="0 0 {width} {height}" role="img" aria-label="{escape(title)}">
<title>{escape(title)}</title>
{STYLE}
<rect width="{width}" height="{height}" fill="{bg}"/>
"""


def svg_close():
    return "</svg>\n"


def label(x, y, text, delay=0, color=GREY):
    return (
        f'<text class="rise" style="animation-delay:{delay}s" x="{x}" y="{y}" '
        f'font-family="{MONO}" font-size="12" letter-spacing="3" '
        f'fill="{color}">{escape(text)}</text>'
    )


def hairline(x1, x2, y, color=LINE):
    return (
        f'<line x1="{x1}" y1="{y}" x2="{x2}" y2="{y}" '
        f'stroke="{color}" stroke-width="1"/>'
    )


def pill(cx, cy, text, delay=0, dark=True, size=13, height=34, pad=18, mono=True,
         hi_delay=None):
    width = int(len(text) * size * (0.62 if mono else 0.58)) + pad * 2
    x = cx - width / 2
    y = cy - height / 2
    stroke = "#333333" if dark else "#111111"
    fill_text = TEXT if dark else INK
    font = MONO if mono else SANS
    hi = " hi" if hi_delay is not None else ""
    var = f"--d:{hi_delay}s; " if hi_delay is not None else ""
    svg = f"""
<g class="rise pill{hi}" style="{var}animation-delay:{delay}s">
  <rect x="{x:.0f}" y="{y:.0f}" width="{width}" height="{height}"
        rx="{height // 2}" fill="none" stroke="{stroke}"/>
  <text x="{cx}" y="{cy + size * 0.36:.0f}" text-anchor="middle"
        font-family="{font}" font-size="{size}" fill="{fill_text}">{escape(text)}</text>
</g>"""
    return svg, width


def pill_row(cx, cy, texts, delay=0, dark=True, size=13, gap=10, height=34):
    widths = [int(len(t) * size * 0.62) + 36 for t in texts]
    total = sum(widths) + gap * (len(texts) - 1)
    x = cx - total / 2
    out = []
    for i, (text, width) in enumerate(zip(texts, widths)):
        svg, _ = pill(x + width / 2, cy, text, delay=delay + i * 0.1,
                      dark=dark, size=size, height=height)
        out.append(svg)
        x += width + gap
    return "\n".join(out)


def pill_row_left(x, cy, texts, delay=0, size=13, gap=10, height=34,
                  hi_start=None):
    out = []
    for i, text in enumerate(texts):
        width = int(len(text) * size * 0.62) + 36
        hi = None if hi_start is None else hi_start + i
        svg, _ = pill(x + width / 2, cy, text, delay=delay + i * 0.08,
                      dark=True, size=size, height=height, hi_delay=hi)
        out.append(svg)
        x += width + gap
    return "\n".join(out)
