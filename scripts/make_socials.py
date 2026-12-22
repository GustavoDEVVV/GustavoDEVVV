from minimal import SANS, TEXT
from config import GENERATED, SOCIALS
from utils import escape, save_file

H = 44

# Ícones mínimos desenhados à mão (traço branco, caixa de 20x20 em x=18)
ICONS = {
    "linkedin": """
  <text x="28" y="29" text-anchor="middle" font-family="{sans}"
        font-size="14" font-weight="700" fill="{text}">in</text>""",
    "instagram": """
  <rect x="19" y="13" width="18" height="18" rx="5" fill="none"
        stroke="{text}" stroke-width="1.8"/>
  <circle cx="28" cy="22" r="4" fill="none" stroke="{text}" stroke-width="1.8"/>
  <circle cx="34" cy="16.5" r="1.3" fill="{text}"/>""",
    "portfolio": """
  <circle cx="28" cy="22" r="9" fill="none" stroke="{text}" stroke-width="1.8"/>
  <path d="M19 22 H37 M28 13 C24 17 24 27 28 31 C32 27 32 17 28 13"
        fill="none" stroke="{text}" stroke-width="1.5"/>""",
    "devquest": """
  <path d="M28 12 L36 22 L28 32 L20 22 Z" fill="none" stroke="{text}"
        stroke-width="1.8" stroke-linejoin="round"/>
  <circle cx="28" cy="22" r="2.2" fill="{text}"/>""",
    "email": """
  <rect x="18" y="14" width="20" height="15" rx="3" fill="none"
        stroke="{text}" stroke-width="1.8"/>
  <path d="M19 16 L28 23 L37 16" fill="none" stroke="{text}"
        stroke-width="1.8" stroke-linejoin="round"/>""",
}


def build(social):
    width = social["width"]
    icon = ICONS[social["id"]].format(sans=SANS, text=TEXT)
    return f"""<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{H}"
     viewBox="0 0 {width} {H}" role="img" aria-label="{escape(social['label'])}">
<title>{escape(social['label'])}</title>
<rect width="{width}" height="{H}" rx="{H // 2}" fill="#0a0a0a"
      stroke="#333333"/>
{icon}
<text x="{width / 2 + 12:.0f}" y="28" text-anchor="middle"
      font-family="{SANS}" font-size="15" font-weight="600"
      fill="{TEXT}">{escape(social['label'])}</text>
</svg>
"""


def main():
    for social in SOCIALS:
        save_file(GENERATED / f"social-{social['id']}.svg", build(social))
        print(f"[OK] social-{social['id']}.svg criado")


if __name__ == "__main__":
    main()
