#!/usr/bin/env python3
"""Gör instruktionsfilmen om hur man installerar Magellos Claude Skill.

Bilderna ritas som HTML i Magellos formspråk och fotograferas med Chrome.
Filmen har ingen berättarröst: texten på bilderna bär instruktionen. Ljudet följer
Magellos ljudregler: introt under titeln, bakgrunden under stegen och ljudlogotypen sist.

Kräver Google Chrome och ffmpeg.
Kör:  python3 tools/video/make_skill_video.py
Skriver assets/video/claude-skill.mp4 och claude-skill-poster.png.
"""
import html, os, pathlib, shutil, subprocess, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
OUT = ROOT / "assets" / "video"
AUDIO = ROOT / "assets" / "audio"
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
W, H = 1920, 1080
BAR = 2.18                      # en takt i Magellos ljud, 110 BPM
SITE = "magello-group.github.io/design-guidelines"


def chips(*items):
    """Menyväg som plattor: Inställningar › Funktioner › …"""
    sep = '<span class="sep">›</span>'
    return '<div class="path">' + sep.join(f'<span class="chip">{html.escape(i)}</span>' for i in items) + "</div>"


# (kicker, rubrik, innehåll (HTML), längd i takter, variant). Filmen har ingen berättarröst,
# så texten på bilden bär instruktionen. En takt är 2,18 s.
SCENES = [
    ("Instruktionsfilm", "Installera Magellos skill i\u00a0Claude",
     '<p class="lead">Så vet Claude hur Magello ser ut och låter.</p>', 3, "title"),
    ("Claude Skill", "Vad är en skill?",
     '<ul><li>En mapp med instruktioner som Claude läser när den behövs</li>'
     '<li>Färger, typsnitt, former och mallar</li><li>Regler för hur vi skriver</li></ul>', 4, ""),
    ("Steg 1", "Ladda ned skillen",
     chips(SITE, "Mallar", "Claude Skill", "Ladda ned skillen") +
     '<p class="note">Filen heter <strong>magello-design.zip</strong>. Packa inte upp den.</p>', 4, ""),
    ("Steg 2", "Slå på filskapande i Claude-appen",
     chips("Inställningar", "Funktioner", "Kodkörning och filskapande") +
     '<p class="note">Öppna Claude-appen på datorn. Inställningen heter ibland <strong>Skapa och redigera filer</strong>.</p>', 4, ""),
    ("Steg 3", "Ladda upp skillen",
     chips("Anpassa", "Skills", "Ladda upp", "magello-design.zip") +
     '<p class="note">Menyn heter <strong>Skills</strong> eller <strong>Plugins</strong>. Slå på skillen i listan.</p>', 4, ""),
    ("Steg 4", "Prova",
     '<div class="prompt">Gör en presentation om vårt erbjudande inom Cloud, tio bilder.</div>'
     '<p class="note">Claude använder skillen av sig själv när uppgiften handlar om Magello.</p>', 4, ""),
    ("Claude Code", "Använder du Claude Code?",
     '<div class="code">~/.claude/skills/magello-design/SKILL.md</div>'
     '<p class="note">Packa upp zip-filen där. Skriv <strong>/skills</strong> för att se att den är laddad.</p>', 4, ""),
    ("Uppdateringar", "Håll skillen aktuell",
     '<ul><li>Designspråket uppdateras ibland</li><li>Ladda ned en ny zip-fil och ersätt den gamla</li>'
     '<li>Versionen står i filen VERSION i skillen</li></ul>', 4, ""),
    ("", "", f'<p class="url">{SITE}</p>', 4, "end"),
]

CSS = """
@font-face{font-family:"Roboto";src:local("Roboto")}
*{box-sizing:border-box;margin:0}
body{width:1920px;height:1080px;overflow:hidden;background:#fff;font-family:"Roboto",Arial,sans-serif;color:#000}
.logo{position:absolute;top:72px;right:110px;width:96px}
.slide{position:absolute;inset:0;padding:150px 160px 0}
.kicker{font:700 30px/1 "Roboto Condensed",sans-serif;letter-spacing:.18em;text-transform:uppercase;color:var(--mg-magenta)}
h1{font:700 104px/1.05 "Roboto Condensed",sans-serif;margin:34px 0 56px;max-width:1500px}
ul{list-style:none;padding:0;display:flex;flex-direction:column;gap:30px}
li{font-size:46px;line-height:1.3;padding-left:58px;position:relative}
li::before{content:"";position:absolute;left:0;top:16px;width:26px;height:26px;background:var(--mg-magenta);
  clip-path:polygon(0 6%,100% 0,94% 100%,4% 94%)}
.path{display:flex;flex-wrap:wrap;align-items:center;gap:22px;max-width:1600px}
.chip{font:700 44px/1 "Roboto Condensed",sans-serif;background:var(--mg-rose-200);padding:30px 40px;
  clip-path:polygon(2% 5%,99% 0,100% 88%,97% 100%,0 95%)}
.chip:last-child{background:var(--mg-magenta);color:#fff}
.sep{font:700 52px/1 "Roboto Condensed",sans-serif;color:var(--mg-text-2)}
.note{font-size:40px;line-height:1.4;color:var(--mg-text-2);margin-top:64px;max-width:1500px}
.note strong{color:#000}
.prompt{font-size:50px;line-height:1.35;background:var(--mg-rose-100);padding:56px 64px;max-width:1450px;
  clip-path:polygon(0 3%,4% 0,97% 2%,100% 6%,98% 94%,94% 100%,2% 97%,0 93%)}
.code{font:500 46px/1.3 "SF Mono",Menlo,monospace;background:#1e1e1e;color:#f2f2f2;padding:44px 56px;display:inline-block}
.title .bg{position:absolute;inset:0 0 auto 0;height:860px;background:var(--mg-rose-100);
  clip-path:polygon(0 0,100% 0,100% 55%,6% 100%,0 82%)}
.title .slide{padding-top:300px}
.title h1{font-size:130px}
.lead{font-size:52px;line-height:1.35;color:var(--mg-text-2)}
.end .slide{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0}
.end .big{width:620px}
.url{font:500 44px/1 "Roboto",sans-serif;color:var(--mg-text-2);margin-top:70px}
"""


def page(k, title, body, variant):
    root = ROOT.as_uri()
    logo = f'{root}/assets/logos/magello-magenta.svg'
    icon = f'{root}/assets/logos/icon-logotype.svg'
    if variant == "end":
        inner = f'<div class="slide"><img class="big" src="{logo}" alt="">{body}</div>'
    else:
        bg = '<div class="bg"></div>' if variant == "title" else ""
        top = f'<img class="logo" src="{icon}" alt="">' if variant != "title" else f'<img class="logo" style="width:300px;top:90px" src="{logo}" alt="">'
        inner = (f'{bg}{top}<div class="slide"><p class="kicker">{html.escape(k)}</p>'
                 f'<h1>{html.escape(title)}</h1>{body}</div>')
    return (f'<!doctype html><html lang="sv"><head><meta charset="utf-8">'
            f'<link rel="stylesheet" href="{root}/styleguide/css/magello.css"><style>{CSS}</style></head>'
            f'<body class="{variant}">{inner}</body></html>')


def run(*cmd):
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    tmp = pathlib.Path(tempfile.mkdtemp())
    try:
        clips, t = [], 0.0
        for i, (k, title, body, bars, variant) in enumerate(SCENES):
            htm = tmp / f"s{i}.html"
            htm.write_text(page(k, title, body, variant))
            png = tmp / f"s{i}.png"
            run(CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                "--allow-file-access-from-files", f"--window-size={W},{H}", "--virtual-time-budget=4000",
                f"--screenshot={png}", htm.as_uri())
            dur = bars * BAR
            clip = tmp / f"c{i}.mp4"
            fade = "fade=t=in:st=0:d=0.35:color=white" + (f",fade=t=out:st={dur-0.35}:d=0.35:color=white" if variant == "end" else "")
            run("ffmpeg", "-y", "-loop", "1", "-framerate", "25", "-i", str(png), "-t", f"{dur}",
                "-vf", f"format=yuv420p,{fade}", "-c:v", "libx264", "-tune", "stillimage", "-crf", "20", str(clip))
            clips.append(clip)
            if i == 0:
                shutil.copy(png, OUT / "claude-skill-poster.png")
            t += dur
        total = t

        lst = tmp / "clips.txt"
        lst.write_text("".join(f"file '{c}'\n" for c in clips))
        video = tmp / "video.mp4"
        run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", str(video))

        # Musik: intro under titeln, bakgrunden under stegen, ljudlogotypen sist
        title_d = SCENES[0][3] * BAR
        end_d = SCENES[-1][3] * BAR
        bed_d = total - title_d - end_d
        final = OUT / "claude-skill.mp4"
        run("ffmpeg", "-y", "-i", str(video),
            "-i", str(AUDIO / "magello-intro-15s.m4a"), "-i", str(AUDIO / "magello-bakgrund.m4a"),
            "-i", str(AUDIO / "magello-ljudlogotyp.m4a"),
            "-filter_complex",
            f"[1:a]atrim=0:{title_d + BAR},afade=t=out:st={title_d - 0.2}:d={BAR},loudnorm=I=-14:TP=-1[intro];"
            f"[2:a]aloop=loop=-1:size=2e9,atrim=0:{bed_d + BAR},afade=t=in:st=0:d={BAR},afade=t=out:st={bed_d}:d={BAR},"
            f"loudnorm=I=-18:TP=-1,adelay={int((title_d - 0.2) * 1000)}:all=1[bed];"
            f"[3:a]loudnorm=I=-14:TP=-1,adelay={int((total - end_d + 0.3) * 1000)}:all=1[logo];"
            f"[intro][bed][logo]amix=inputs=3:normalize=0,atrim=0:{total},alimiter=limit=0.85:level=false[a]",
            "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
            "-ar", "48000", "-ac", "2", "-movflags", "+faststart", "-shortest", str(final))
        (OUT / "claude-skill.vtt").unlink(missing_ok=True)
        print(f"skrev {final} ({total:.1f} s, {final.stat().st_size / 1e6:.1f} MB)")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


if __name__ == "__main__":
    main()
