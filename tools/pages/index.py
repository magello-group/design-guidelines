PAGE = dict(
    title="Magellos formspråk", kicker="Styleguide", h1="Magellos<br>formspråk",
    lead="Så ser Magello ut, och hur du använder färg, form och komponenter. För människor och AI-agenter som skapar webb, dokument, presentationer och sociala medier.",
    actions=[("Kom igång med AI", "#kom-igang", "primary"), ("Läs principerna", "#principer", "secondary")],
)

PRINCIPLES = [
    ("1. Inga linjer som avgränsare", "Struktur skapas av luft, bakgrundsskiften och former. En linje säger att något slutar, en form säger att något börjar. Undantag: tabeller, formulärfält och diagram, där linjer bär data."),
    ("2. Accentfärger är fyllnad", "Magenta, blå, orange, grön, röd och gul fyller former, ikoner, knappar och text. De ritas aldrig som streck eller kant."),
    ("3. Former har rörelse", "Ingen synlig kant är exakt vågrät eller lodrät. Hörnen avviker 2–7 % från ett rätblock, så det ser handgjort ut."),
    ("4. Svartvitt utom varumärket", "Foton är alltid svartvita. Då får magenta och ikonernas färger hela scenen."),
    ("5. Rosagrått är kärnan", "Svart text på vitt är grunden. Den rosagrå paletten ger värme och struktur. Magenta används sparsamt och med avsikt."),
    ("6. Signaturytan", "En rosagrå yta med lutande kant. Det mest igenkännbara elementet. Används överst på landningsytor, inte överallt."),
    ("7. Luft och en gemensam linje", "Generöst ovanför rubriker, tätare under. Allt innehåll delar vänsterkant med logotypen."),
]


def body(sg):
    cards = "".join(f'<article class="mg-card mg-card--text"><h3>{t}</h3><p>{d}</p></article>' for t, d in PRINCIPLES)
    intro = sg.block("om", "Om styleguiden", "Ett formspråk, flera medier",
        "Magello är professionellt och avskalat, men inte stelt. Allvaret ligger i typografin, luften och den dämpade färgskalan. Lekfullheten ligger i formerna.",
        sg.text("Styleguiden är uppdelad i <strong>Grunder</strong> (färg, form, typografi, bilder, avstånd), <strong>Byggstenar</strong> (komponenter, sektioner, formulär, Markdown) och <strong>Navigation</strong>. Varje sida visar hur något ser ut, <em>när</em> det ska användas och när det inte ska det.")
        + sg.text("Allt du ser på sidorna är byggt med samma CSS som ska användas i andra projekt: <code>css/magello.css</code> och <code>js/magello.js</code>. Du kan alltså kopiera markup direkt från exemplen."))
    principles = sg.block("principer", "Utgångspunkt", "Sju principer",
        "Alla regler i styleguiden följer av de här sju. Saknar du ett mönster: härled från principerna i stället för att hitta på något som bryter mot dem.",
        f'<div class="mg-card-grid">{cards}</div>', rose=True)
    nav = sg.block("hitta", "Hitta rätt", "Vad vill du göra?", "",
        sg.link_cards([
            ("rgb.svg", "Välja färger", "Palett, roller, proportioner och kontrast.", "farg.html", "Till färg"),
            ("nodes.svg", "Rita en form", "Polygonspråket: så skapar du nya former och när formen öppnas.", "form.html", "Till form"),
            ("speak-bouble.svg", "Sätta text", "Typsnitt, skala, profiler och språkregler.", "typografi.html", "Till typografi"),
            ("rocket.svg", "Bygga en sida", "Knappar, kort, steg, citat, tabeller och sektioner med bruksanvisning.", "komponenter.html", "Till komponenter"),
            ("check-mark-checked.svg", "Skapa ett formulär", "Fält, states, feedback och laddning.", "formular-feedback.html", "Till formulär"),
            ("arrow-up-right.svg", "Bygga menyer", "Header, dropdown, sidospår, mobilmeny och brödsmula.", "navigation.html", "Till navigation"),
        ]))
    start = sg.ai_start("kom-igang",
        "Det enklaste sättet att skapa något i Magellos formspråk är att låta en AI-agent göra jobbet, till exempel Claude eller Copilot. Agenten läser reglerna själv. Du beskriver bara vad du vill ha.",
        "Jag vill skapa: ",
        example="en presentation om vårt erbjudande inom Cloud, eller en LinkedIn-bild till en ny medarbetare")
    web = sg.block("ny-webb", "Utkast", "Ny design för magello.se",
        "Ett utkast till nästa version av www.magello.se, med början i en artikelsida. Designen bygger på formspråket men gör egna val, till exempel foton i färg. Den ligger för sig själv och gäller bara den nya webbplatsen.",
        '<p><a class="mg-btn mg-btn--secondary" href="../webbdesign/">Till den nya designen</a></p>')
    return start + intro + principles + nav + web
