#!/usr/bin/env python3
"""Bygger Claude-pluginet magello-design med skillen magello-design.

Kollegor installerar pluginet från Magellos gemensamma marknadsplats (magello-group/magello-marketplace),
som pekar på mappen plugins/magello-design/ i det här repot.
Pluginet ligger i plugins/magello-design/ och skillen i
plugins/magello-design/skills/magello-design/: skill/SKILL.md överst och en
delmängd av repot med samma sökvägar, så att hänvisningarna i AGENTS.md fungerar.
Stora filer (foton, kundlogotyper, banners, ljud, PowerPoint-mallen) hämtas i
stället från sajten, se SKILL.md.

Mappen är genererad och committas, som styleguidens HTML-sidor. Claude hämtar
pluginet direkt från GitHub, så det som ligger på main är det kollegorna får.
Kör efter varje ändring:  python3 tools/build_skill.py
"""
import pathlib, shutil

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "magello-design"
PLUGIN = ROOT / "plugins" / NAME
SKILL = PLUGIN / "skills" / NAME

FILES = ["AGENTS.md", "DECISIONS.md", "assets/templates/Word-mall.dotx",
         *(f"assets/fonts/KattuxAbc-Regular.{ext}" for ext in ("otf", "ttf", "woff2"))]
DIRS = ["docs", "tokens", "styleguide/css", "styleguide/js", "styleguide/presentationer",
        "assets/logos", "assets/graphics", "assets/shapes", "tools/presentation"]
GLOBS = ["styleguide/*.html"]
SKIP = {".DS_Store", "__pycache__"}


def files():
    for f in FILES:
        yield ROOT / f
    for d in DIRS:
        for p in sorted((ROOT / d).rglob("*")):
            if p.is_file() and not SKIP & set(p.parts):
                yield p
    for g in GLOBS:
        yield from sorted(p for p in ROOT.glob(g) if not p.name.startswith("_"))


def build():
    if SKILL.exists():
        shutil.rmtree(SKILL)
    SKILL.mkdir(parents=True)
    shutil.copy2(ROOT / "skill" / "SKILL.md", SKILL / "SKILL.md")
    n = 1
    for p in files():
        dst = SKILL / p.relative_to(ROOT)
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(p, dst)
        n += 1
    size = sum(f.stat().st_size for f in SKILL.rglob("*") if f.is_file())
    print(f"skrev {SKILL.relative_to(ROOT)} ({n} filer, {size / 1e6:.1f} MB)")


if __name__ == "__main__":
    build()
