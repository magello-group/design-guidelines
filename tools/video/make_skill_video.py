#!/usr/bin/env python3
"""Gör instruktionsfilmen om hur man installerar Magellos Claude-plugin.

Bilderna ritas som HTML i Magellos formspråk, med riktiga skärmdumpar från Claude
(tools/video/claude-skill/, sidomenyn suddad), och fotograferas med Chrome.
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


SHOTS = ROOT / "tools" / "video" / "claude-skill"   # skärmdumpar från Claude, sidomenyn suddad, adressen och listan anpassade till den gemensamma marknadsplatsen
REPO = "magello-group/magello-marketplace"


def shot(name):
    """Skärmdumpen beskärs till det som steget handlar om (crop: x0, y0, x1, y1 i bilden)."""
    return f'<div class="frame"><img src="{(SHOTS / name).as_uri()}" alt=""></div>'


# (kicker, rubrik, innehåll (HTML), längd i takter, variant). Filmen har ingen berättarröst,
# så texten på bilden bär instruktionen. En takt är 2,18 s. Skärmdumparna visar Claude som det ser ut.
SCENES = [
    ("Instruktionsfilm", "Installera Magellos design guidelines i\u00a0Claude",
     '<p class="lead">Direkt från GitHub, utan att ladda ned något.</p>', 3, "title"),
    ("Steg 1", "Lägg till marknadsplatsen",
     '<p class="note">Öppna <strong>Plugins</strong> i Claude. Välj <strong>Add</strong> och <strong>Add marketplace</strong>.</p>'
     + shot("1-add.png"), 4, "shot"),
    ("Steg 2", "Klistra in adressen",
     f'<div class="code">{REPO}</div><p class="note">Klicka på <strong>Sync</strong>.</p>'
     + shot("2-adress.png"), 5, "shot"),
    ("Steg 3", "Installera Magello design",
     '<p class="note">Håll muspekaren över <strong>Magello design</strong> och klicka på <strong>+</strong>.</p>'
     + shot("3-installera.png"), 4, "shot"),
    ("Klart", "Claude kan Magello",
     '<p class="note">Claude använder skillen av sig själv när uppgiften handlar om Magello. '
     'Prova med <strong>Try in chat</strong>.</p>' + shot("4-klart.png"), 5, "shot"),
    ("Uppdateringar", "Håll pluginet aktuellt",
     '<p class="note">Välj <strong>Check for updates</strong> i marknadsplatsens meny, så får du det senaste.</p>'
     + shot("5-uppdatera.png"), 4, "shot"),
    ("Claude Code", "Använder du Claude Code?",
     f'<div class="code">/plugin marketplace add {REPO}<br>/plugin install magello-design@magello</div>'
     '<p class="note">Plugins som du installerat i Claude följer också med när du är inloggad.</p>', 4, ""),
    ("", "", '<p class="url">magello-group.github.io/design-guidelines</p>', 4, "end"),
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
.code{font:500 36px/1.4 "SF Mono",Menlo,monospace;background:#1e1e1e;color:#f2f2f2;padding:44px 56px;display:inline-block}
.title .bg{position:absolute;inset:0 0 auto 0;height:860px;background:var(--mg-rose-100);
  clip-path:polygon(0 0,100% 0,100% 55%,6% 100%,0 82%)}
.title .slide{padding-top:300px}
.title h1{font-size:130px}
.lead{font-size:52px;line-height:1.35;color:var(--mg-text-2)}
.shot .slide{padding-right:0}
.shot h1{font-size:80px;max-width:640px;margin:30px 0 44px}
.shot .note{font-size:38px;margin-top:0;max-width:620px}
.shot .code{font-size:26px;max-width:640px;white-space:nowrap;margin-bottom:44px}
.shot .logo{display:none}
.frame{position:absolute;right:90px;top:70px;width:1010px;height:940px;background:var(--mg-rose-100);
  clip-path:polygon(3% 0,100% 2%,98% 100%,0 97%);display:flex;align-items:center;justify-content:center}
.frame img{width:940px;height:870px;object-fit:contain;display:block}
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
