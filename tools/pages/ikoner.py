import json, pathlib

ROOT = pathlib.Path(__file__).resolve().parent.parent.parent
TOK = json.loads((ROOT / "tokens" / "tokens.json").read_text())

PAGE = dict(
    title="Ikoner", kicker="Grunder",
    lead="Ikonerna bär färgen i Magellos formspråk. Platta, handritade vektorer i full färg: illustrationer, filtyper och symboler för vanliga handlingar.",
    actions=[("Filtyper", "#filtyper", "secondary"), ("Symboler", "#symboler", "secondary")],
)


def body(sg):
    def grid(group):
        return '<div class="sg-icons">' + "".join(
            f'<div class="sg-icon"><img src="../assets/{spec["file"]}" alt=""><div class="sg-icon__name">{name}</div><div class="sg-icon__meaning">{spec["color"]} · {spec["meaning"]}</div></div>'
            for name, spec in TOK["icons"].items() if spec.get("group") == group) + "</div>"
    icons = [grid(None)[len('<div class="sg-icons">'):-len("</div>")]]
    icon_block = sg.block("ikoner", "Ikoner", "Platta vektorer i full färg",
        "Ikonerna är handritade, organiska och platta. Färgen väljs efter ikonens betydelse, inte efter var den hamnar.",
        sg.demo('<div class="sg-icons">' + "".join(icons) + "</div>", "white") +
        sg.spec(["Kontext", "Storlek"],
                [["Fristående blickfång (ikonrad)", "72 × 72 px"], ["Kort och erbjudanden", "40 × 40 px"], ["Inline i text, sidospalt", "24–32 px"], ["Citattecken (<code>citation.svg</code>)", "40 × 35 px, endast som dekor i citat"]]) +
        sg.use(do=["Visa ikoner i full färg och full styrka", "Max 2–3 färger per ikon", "Ladda ikoner som <code>&lt;img&gt;</code> med <code>alt=\"\"</code> när de är dekorativa", "Välj färg efter betydelse: blå teknik, grön dialog och godkänt, röd tid, gul idé"],
               dont=["Opacity, gråskala eller mörkare filter på ikoner", "Gradienter, skuggor eller kantlinje på ikoner", "Att byta färg på en ikon för att den ska passa en sida", "Magentafärgade ikoner utanför värdeorden"],
               note=["Värdeordens ikoner (<code>personliga</code>, <code>trygga</code>, <code>kommunikativa</code>, <code>lärande</code>) används bara när Magello som bolag beskrivs", "Nya ikoner: SVG, solida fills, inga effekter, ritade för vit, rose-50 och rose-100 bakgrund"]), rose=True)
    files = sg.block("filtyper", "Ikoner", "Filtyper",
        "Visar vilken sorts fil en länk laddar ned, till exempel i en lista med nedladdningar. Ett papper med vikt hörn i filtypens färg och ett vitt tecken. Färgerna följer det läsaren känner igen: Word blått, Excel grönt, PowerPoint orange, PDF rött.",
        sg.demo(grid("filtyper"), "white") +
        sg.spec(["Fil", "Ikon"], [["PDF", "<code>fil-pdf</code>"], ["Word (.docx, .dotx)", "<code>fil-word</code>"], ["Excel (.xlsx, .csv)", "<code>fil-excel</code>"],
                ["PowerPoint (.pptx, .potx)", "<code>fil-powerpoint</code>"], ["Markdown (.md)", "<code>fil-markdown</code>"], ["ZIP", "<code>fil-zip</code>"],
                ["Bild (.jpg, .png, .svg)", "<code>fil-bild</code>"], ["Video (.mp4, .mov)", "<code>fil-video</code>"], ["Ljud (.m4a, .mp3, .wav)", "<code>fil-ljud</code>"], ["Kod (.html, .css, .js, .json)", "<code>fil-kod</code>"]]) +
        sg.use(do=["Visa ikonen till vänster om filens namn, 40–48 px hög", "Skriv filtyp och storlek i texten bredvid, till exempel <em>PDF · 4,2 MB</em>"],
               dont=["Använda en filtyp-ikon som dekoration utan en fil att ladda ned", "Programmens egna logotyper: ikonerna är Magellos egna"],
               note=["Ikonerna finns i <code>assets/graphics/filtyper/</code>. Saknas en filtyp, rita den på samma papper (<code>viewBox 0 0 48 58</code>) med ett tecken i vitt"]))
    symbols = sg.block("symboler", "Ikoner", "Symboler för handlingar",
        "Små ikoner för vanliga handlingar på webben: information, ladda ned, spela och pausa, dela på LinkedIn, med e-post och som länk, och länkar till GitHub och YouTube.",
        sg.demo(grid("symboler"), "white") +
        sg.use(do=["Använd dem i knappar och kontroller, 24–40 px", "Spela är grön och pausa röd, så att läget syns direkt"],
               dont=["Byta färg på en symbol för att den ska passa en sida", "Tjänsternas egna logotyper: LinkedIn, GitHub och YouTube är ritade i Magellos stil"],
               note=["Ikonerna finns i <code>assets/graphics/symboler/</code>. I en knapp som byter färg vid hover kan samma form ritas inline i <code>currentColor</code>"]), rose=True)
    return icon_block + files + symbols
