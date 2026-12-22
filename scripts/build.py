import sys


sys.path.append("scripts")


from config import GENERATED


import make_analytics
import make_bento
import make_graph
import make_hero
import make_projects
import make_socials
import make_stack
import make_trajetoria


print("""
╔════════════════════════════╗
║  Gustavo Profile Engine    ║
╚════════════════════════════╝
""")

print("Output:")
print(GENERATED)
print()

for name, module in [
    ("hero", make_hero),
    ("bento", make_bento),
    ("stack", make_stack),
    ("projetos", make_projects),
    ("trajetória", make_trajetoria),
    ("analytics", make_analytics),
    ("gráfico", make_graph),
    ("sociais", make_socials),
]:
    print(f"Gerando {name}...")
    module.main()

print()
print("Todos os arquivos foram gerados 🚀")
