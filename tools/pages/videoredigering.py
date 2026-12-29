PAGE = dict(
    title="Videoredigering", kicker="Mallar",
    lead="Magello har två färdiga upplägg för film, Torsdagsfika och Vem är konsulten? Varje upplägg är ett repo på GitHub "
         "med instruktioner som Claude följer. Du pratar med Claude, och Claude klipper filmen, gör shorts och skriver texterna.",
    actions=[("Torsdagsfika", "#torsdagsfika", "primary"),
             ("Vem är konsulten?", "#vem-ar-konsulten", "secondary")],
)

GH = "https://github.com/magello-group/"


def link(url, label):
    return f'<a href="{url}">{label}</a>'


THUMBS = "../assets/video/tumnaglar/"


def films(name, long_url, long_label, short_url, short_label):
    """Tumnaglarna från YouTube: filmen liggande och dess short stående, lika höga, med länk till YouTube."""
    def item(url, img, label, kind, cls=""):
        return (f'<a class="sg-thumb{cls}" href="{url}"><img src="{THUMBS}{img}.jpg" alt="Tumnagel: {label}" loading="lazy">'
                f'<span class="sg-thumb__kind">{kind}</span><span class="sg-thumb__title">{label}</span></a>')
    return ('<div class="sg-thumbs">'
            + item(long_url, name, long_label, "Film på YouTube")
            + item(short_url, f"{name}-short", short_label, "Short", " sg-thumb--short")
            + "</div>")


def body(sg):
    fika = sg.block("torsdagsfika", "Format", "Torsdagsfika",
        f'En inspelad dragning blir en färdig film. Repot: {link(GH + "torsdagsfika", "magello-group/torsdagsfika")}.',
        ("<ul class=\"sg-list\">"
                "<li>Intro, presentationens bilder och outro i Magellos formgivning</li>"
                "<li>Klipper ihop en eller två kameror med presentationen</li>"
                "<li>Svenska undertexter med KB-Whisper, som körs på din egen dator</li>"
                "<li>Beskrivning till YouTube med kapitel, startbild och miniatyrbild</li>"
                "<li>2–3 shorts med det roligaste eller mest intressanta</li>"
                "<li>En nyhet till magello.se och hela talet som text</li></ul>") +
        sg.sub("Exempel") +
        films("torsdagsfika", "https://youtu.be/T0sO78aq1Zw",
              "Finns det någon där inne? Om AI och medvetande",
              "https://youtube.com/shorts/CxIDGOjv5Mk", "Har AI känslor?"))

    vem = sg.block("vem-ar-konsulten", "Format", "Vem är konsulten?",
        f'En intervju med en konsult blir en färdig film. Repot: {link(GH + "vem-ar-konsulten", "magello-group/vem-ar-konsulten")}. Upplägget bygger på Torsdagsfika.',
        ("<ul class=\"sg-list\">"
                "<li>Teaser, intro, klippt intervju, b-roll och outro i Magellos formgivning</li>"
                "<li>Claude hittar omtagningar, teaser och reels, och du godkänner listan innan något klipps</li>"
                "<li>Beskrivning till YouTube med kapitel, tumnagel och undertexter</li>"
                "<li>3–5 stående reels med text i bild till Instagram och TikTok, med förslag på inläggstexter</li>"
                "<li>En nyhet till magello.se och hela intervjun som text</li></ul>") +
        sg.sub("Exempel") +
        films("vem-ar-konsulten", "https://youtu.be/JqibOO6SsiI",
              "Vem är konsulten? Peter Centellini",
              "https://youtube.com/shorts/w5G74xDHIEQ", "I sin bubbla eller i ett team?"),
        rose=True)

    how = sg.block("sa-gor-du", "Kom igång", "Gör en film",
        "Du behöver en Mac, Claude-appen med Code och ungefär 40 GB ledigt utrymme.",
        sg.steps("Ladda ned repot som zip från GitHub och packa upp det",
                 "Öppna mappen i Claude-appen under <strong>Code</strong>",
                 "Skriv till exempel <em>Jag vill göra en Torsdagsfika-film</em>",
                 "Svara på frågorna och granska innan du publicerar") +
        sg.use(do=["Gör du en annan film för Magello, be Claude titta på de två repona och exempelfilmerna först, och utgå från det format som liknar mest",
                   "Följ ljudreglerna på sidan <a href=\"ljud.html\">Ljud</a>: introt under titeln, bakgrunden under innehållet och ljudlogotypen sist"],
               dont=["Lägg upp något om en dragning eller intervju innan talaren eller konsulten har sagt ja. Repona är öppna",
                     "Lägg råmaterial eller färdiga filmer i repot. De stannar i <code>filmer/</code> på din dator"],
               note=["Filmer av ett program, till exempel en instruktionsfilm, får visa programmet som det ser ut. Se avsnittet Skärmdumpar på <a href=\"bilder-ikoner.html\">Bilder & ikoner</a>"]))

    return fika + vem + how
