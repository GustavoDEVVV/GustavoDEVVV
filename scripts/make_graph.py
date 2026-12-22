import json
from datetime import date

from config import DATA, GENERATED
from minimal import (
    GREY, MONO, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "graph.svg"
W, H = 1000, 330
X = 64
LEFT, RIGHT = 92, 936
TOP, BOTTOM = 104, 268
MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun",
          "jul", "ago", "set", "out", "nov", "dez"]


def smooth_path(points):
    """Catmull-Rom -> Bézier, curva suave como a da referência."""
    if len(points) < 3:
        return "M " + " L ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    path = f"M {points[0][0]:.1f},{points[0][1]:.1f}"
    for i in range(len(points) - 1):
        p0 = points[max(i - 1, 0)]
        p1, p2 = points[i], points[i + 1]
        p3 = points[min(i + 2, len(points) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        path += (f" C {c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} "
                 f"{p2[0]:.1f},{p2[1]:.1f}")
    return path


def build():
    data = json.loads((DATA / "analytics.json").read_text(encoding="utf-8"))
    days = data.get("last_31_days", [])
    svg = svg_open(W, H, "Contribuições nos últimos 31 dias")
    svg += label(X, 58, "06 — CONTRIBUIÇÕES · ÚLTIMOS 31 DIAS")
    if not days:
        svg += svg_close()
        return svg

    peak = max(day["count"] for day in days) or 1
    top_value = peak + max(1, round(peak * 0.15))
    step_x = (RIGHT - LEFT) / (len(days) - 1)

    def point(i, count):
        x = LEFT + i * step_x
        y = BOTTOM - (count / top_value) * (BOTTOM - TOP)
        return x, y

    # Grade horizontal + valores do eixo
    for fraction in (0, 0.5, 1):
        value = round(top_value * fraction)
        y = BOTTOM - fraction * (BOTTOM - TOP)
        svg += hairline(LEFT, RIGHT, y, color="#1c1c1c")
        svg += (f'<text x="{LEFT - 12}" y="{y + 4:.0f}" text-anchor="end" '
                f'font-family="{MONO}" font-size="11" fill="{GREY}">'
                f'{value}</text>')

    points = [point(i, day["count"]) for i, day in enumerate(days)]
    line = smooth_path(points)
    svg += f"""
<g class="rise" style="animation-delay:0.2s">
  <path d="{line} L {RIGHT},{BOTTOM} L {LEFT},{BOTTOM} Z"
        fill="rgba(237,237,237,0.07)"/>
  <path d="{line}" fill="none" stroke="{TEXT}" stroke-width="2.2"
        stroke-linecap="round"/>
</g>"""

    # Pontos nos dias com contribuição + rótulo do pico
    for i, day in enumerate(days):
        if day["count"] > 0:
            x, y = points[i]
            svg += (f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" '
                    f'fill="{TEXT}"/>')
            if day["count"] == peak:
                svg += (f'<text x="{x:.1f}" y="{y - 12:.1f}" '
                        f'text-anchor="middle" font-family="{MONO}" '
                        f'font-size="12" fill="{TEXT}">{peak}</text>')

    # Datas no eixo, a cada semana
    for i in range(0, len(days) - 3, 7):
        day = date.fromisoformat(days[i]["date"])
        x, _ = points[i]
        anchor = "start" if i == 0 else "middle"
        svg += (f'<text x="{x:.0f}" y="{BOTTOM + 26}" '
                f'text-anchor="{anchor}" font-family="{MONO}" '
                f'font-size="11" fill="{GREY}">'
                f'{escape(f"{day.day} {MONTHS[day.month - 1]}")}</text>')
    last = date.fromisoformat(days[-1]["date"])
    svg += (f'<text x="{RIGHT}" y="{BOTTOM + 26}" text-anchor="end" '
            f'font-family="{MONO}" font-size="11" fill="{GREY}">'
            f'{escape(f"{last.day} {MONTHS[last.month - 1]}")}</text>')

    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] graph.svg criado")


if __name__ == "__main__":
    main()
