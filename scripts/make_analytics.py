import json
from datetime import date

from config import DATA, GENERATED
from minimal import (
    GREY, MONO, SANS, SERIF, TEXT, hairline, label, svg_close, svg_open,
)
from utils import escape, save_file

OUTPUT = GENERATED / "analytics.svg"
W, H = 1000, 300
X = 64
MONTHS = ["jan", "fev", "mar", "abr", "mai", "jun",
          "jul", "ago", "set", "out", "nov", "dez"]


def fmt(iso):
    if not iso:
        return ""
    day = date.fromisoformat(iso)
    return f"{day.day} {MONTHS[day.month - 1]}"


def fmt_range(start, end):
    if not start:
        return "—"
    if start == end:
        return fmt(start)
    first, last = date.fromisoformat(start), date.fromisoformat(end)
    if first.month == last.month and first.year == last.year:
        return f"{first.day}–{last.day} {MONTHS[first.month - 1]}"
    return f"{fmt(start)} – {fmt(end)}"


def column(cx, number, title, subtitle, delay, ring=False):
    out = [f'<g class="rise" style="animation-delay:{delay}s">']
    if ring:
        out.append(
            f'<circle cx="{cx}" cy="152" r="52" fill="none" '
            f'stroke="{TEXT}" stroke-width="2"/>')
        # chaminha minimalista sobre o anel
        out.append(
            f'<path d="M {cx} 76 q 10 14 0 26 q -10 -12 0 -26" '
            f'fill="{TEXT}"/>')
    out.append(
        f'<text x="{cx}" y="172" text-anchor="middle" '
        f'font-family="{SERIF}" font-size="54" font-weight="600" '
        f'fill="{TEXT}">{escape(str(number))}</text>')
    out.append(
        f'<text x="{cx}" y="232" text-anchor="middle" '
        f'font-family="{MONO}" font-size="12" letter-spacing="2" '
        f'fill="{TEXT}">{escape(title)}</text>')
    out.append(
        f'<text x="{cx}" y="256" text-anchor="middle" '
        f'font-family="{SANS}" font-size="13" fill="{GREY}">'
        f'{escape(subtitle)}</text>')
    out.append("</g>")
    return "\n".join(out)


def build():
    path = DATA / "analytics.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    current = data["current_streak"]
    longest = data["longest_streak"]

    svg = svg_open(W, H, "GitHub — contribuições e sequências")
    svg += label(X, 58, "05 — GITHUB")
    svg += hairline(X, W - X, 92)
    for divider_x in (370, 630):
        svg += (f'<line x1="{divider_x}" y1="118" x2="{divider_x}" '
                f'y2="262" stroke="#262626"/>')
    svg += column(217, data["total_last_year"], "CONTRIBUIÇÕES",
                  "último ano", 0.15)
    svg += column(500, current["days"],
                  "SEQUÊNCIA ATUAL" if current["days"] != 1
                  else "SEQUÊNCIA ATUAL",
                  fmt_range(current["start"], current["end"]),
                  0.3, ring=True)
    svg += column(783, longest["days"], "MAIOR SEQUÊNCIA",
                  fmt_range(longest["start"], longest["end"]), 0.45)
    svg += svg_close()
    return svg


def main():
    save_file(OUTPUT, build())
    print("[OK] analytics.svg criado")


if __name__ == "__main__":
    main()
