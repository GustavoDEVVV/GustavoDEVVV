import sys


sys.path.append("scripts")


from config import GENERATED


import make_bento
import make_hero
import make_projects
import make_socials
import make_stack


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
    ("sociais", make_socials),
]:
    print(f"Gerando {name}...")
    module.main()

print()
print("Todos os arquivos foram gerados 🚀")
