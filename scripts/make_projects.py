from aurora import (
    SANS, SERIF, aurora_fill, aurora_gradient, grain, label, svg_close,
    svg_open,
)
from config import DIM, GENERATED, GREEN, PROJECTS, TEXT
from utils import escape, save_file

OUTPUT = GENERATED / "projects.svg"
W, H = 1000, 340

CARD_W, CARD_H, GAP, TOP = 304, 224, 20, 84


def build():
    svg = svg_open(W, H, "Projetos em destaque")
    svg += grain(W, H, seed=41, opacity=0.04)
    svg += label(500, 52, "PROJETOS EM DESTAQUE", size=13, spacing=6)

    total = CARD_W * len(PROJECTS) + GAP * (len(PROJECTS) - 1)
    start_x = (W - total) / 2

    for i, project in enumerate(PROJECTS):
        x = start_x + i * (CARD_W + GAP)
        delay = 0.15 + i * 0.15
        svg += f"""
<g class="rise" style="animation-delay:{delay}s">
  <clipPath id="proj{i}">
    <rect x="{x:.0f}" y="{TOP}" width="{CARD_W}" height="{CARD_H}" rx="20"/>
  </clipPath>
  <rect x="{x:.0f}" y="{TOP}" width="{CARD_W}" height="{CARD_H}" rx="20"
        fill="#0b0e13"/>
  <defs>{aurora_gradient(project['hue'])}</defs>
  <g clip-path="url(#proj{i})">
    <ellipse class="drift-a" cx="{x + CARD_W * 0.2:.0f}" cy="{TOP + CARD_H + 10}"
             rx="{CARD_W * 0.75:.0f}" ry="150"
             fill="{aurora_fill(project['hue'])}" opacity="0.8"/>
  </g>
  <rect x="{x:.0f}" y="{TOP}" width="{CARD_W}" height="{CARD_H}" rx="20"
        fill="none" stroke="rgba(255,255,255,0.09)"/>
  <text x="{x + 28:.0f}" y="{TOP + 56}" font-family="{SERIF}" font-size="27"
        font-weight="600" fill="{TEXT}">{escape(project['name'])}</text>"""
        for j, line in enumerate(project["description"]):
            svg += f"""
  <text x="{x + 28:.0f}" y="{TOP + 92 + j * 24}" font-family="{SANS}"
        font-size="15" fill="{DIM}">{escape(line)}</text>"""
        svg += f"""
  <text x="{x + 28:.0f}" y="{TOP + 162}" font-family="{SANS}" font-size="13"
        fill="{DIM}">{escape(project['stack'])}</text>
  <circle class="pulse" cx="{x + 34:.0f}" cy="{TOP + 192}" r="5" fill="{GREEN}"/>
  <text x="{x + 48:.0f}" y="{TOP + 197}" font-family="{SANS}" font-size="13"
        fill="{GREEN}">{escape(project['status'])}</text>
</g>"""

    svg += svg_close(W, H)
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] projects.svg criado")


if __name__ == "__main__":
    main()
