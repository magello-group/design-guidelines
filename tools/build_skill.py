#!/usr/bin/env python3
"""Packar design guidelines som en Claude Skill: magello-design.zip.

Zip-filen innehåller mappen magello-design/ med skill/SKILL.md överst och en
delmängd av repot med samma sökvägar, så att hänvisningarna i AGENTS.md fungerar.
Stora filer (foton, kundlogotyper, banners, ljud, PowerPoint-mallen) hämtas i
stället från sajten, se SKILL.md.

Kör:  python3 tools/build_skill.py [utmapp]      (standard: _site/skill/)
build_site.py kör den när GitHub Pages bygger.
"""
import pathlib, subprocess, sys, zipfile
from datetime import date

ROOT = pathlib.Path(__file__).resolve().parent.parent
NAME = "magello-design"

FILES = ["AGENTS.md", "DECISIONS.md", "assets/templates/Word-mall.dotx",
         *(f"assets/fonts/KattuxAbc-Regular.{ext}" for ext in ("otf", "ttf", "woff2"))]
DIRS = ["docs", "tokens", "styleguide/css", "styleguide/js", "styleguide/presentationer",
        "assets/logos", "assets/graphics", "assets/shapes", "tools/presentation"]
GLOBS = ["styleguide/*.html"]
SKIP = {".DS_Store", "__pycache__"}


def version():
    try:
        sha = subprocess.run(["git", "rev-parse", "--short", "HEAD"], cwd=ROOT,
                             capture_output=True, text=True, check=True).stdout.strip()
    except Exception:
        sha = "okänd"
    return f"{date.today().isoformat()} · commit {sha}\n"


def files():
    for f in FILES:
        yield ROOT / f
    for d in DIRS:
        for p in sorted((ROOT / d).rglob("*")):
            if p.is_file() and not SKIP & set(p.parts) and p.name not in SKIP:
                yield p
    for g in GLOBS:
        yield from sorted(p for p in ROOT.glob(g) if not p.name.startswith("_"))


def build(out_dir):
    out_dir = pathlib.Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / f"{NAME}.zip"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(ROOT / "skill" / "SKILL.md", f"{NAME}/SKILL.md")
        z.writestr(f"{NAME}/VERSION", version())
        for p in files():
            z.write(p, f"{NAME}/{p.relative_to(ROOT).as_posix()}")
    print("skrev", target, f"({target.stat().st_size / 1e6:.1f} MB)")
    return target


if __name__ == "__main__":
    build(sys.argv[1] if len(sys.argv) > 1 else ROOT / "_site" / "skill")
