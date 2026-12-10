PAGE = dict(
    title="Tabeller och diagram", kicker="Byggstenar",
    lead="Så visar vi siffror och jämförelser: tabeller när läsaren ska slå upp exakta värden, diagram när siffrorna ska jämföras eller visa en utveckling. "
         "Varje exempel visas levande, med reglerna bakom.",
    actions=[("Tabeller", "#tabeller", "primary"),
             ("Diagram", "#diagram", "secondary")],
)


def table(head, rows, foot=None, num=(), cls="mg-table"):
    th = "".join(f'<th class="mg-num">{h}</th>' if i in num else f"<th>{h}</th>" for i, h in enumerate(head))
    body = "".join("<tr>" + "".join(f'<td class="mg-num">{c}</td>' if i in num else f"<td>{c}</td>" for i, c in enumerate(r)) + "</tr>" for r in rows)
    tf = ""
    if foot:
        tf = "<tfoot><tr>" + "".join(f'<td class="mg-num">{c}</td>' if i in num else f"<td>{c}</td>" for i, c in enumerate(foot)) + "</tr></tfoot>"
    return f'<div class="mg-table-wrap"><table class="{cls}"><thead><tr>{th}</tr></thead><tbody>{body}</tbody>{tf}</table></div>'


def card(ok, title, inner, text):
    return (f'<figure class="sg-chart-card"><span class="sg-demo-label">{"Rätt" if ok else "Fel"}</span>'
            f'<p class="sg-chart-card__title">{title}</p>{inner}<figcaption>{text}</figcaption></figure>')


def st(kind, label):
    return f'<span class="mg-status mg-status--{kind}">{label}</span>'


def body(sg):
    choose = sg.block("valj", "Välj", "Tabell eller diagram",
        "Börja med frågan: vad ska läsaren göra med siffrorna? Svaret avgör formen.",
        sg.spec(["Läsaren ska", "Välj", "Exempel"], [
            ["Slå upp ett exakt värde", "Tabell", "Timpris och break even per konsult"],
            ["Jämföra några få värden", "Liggande staplar, sorterade", "Marginal per konsult mot målet"],
            ["Se en utveckling över tid", "Staplar eller linje per månad", "Resultat per månad med budget"],
            ["Jämföra alternativ på flera punkter", "Tabell med text", "Två erbjudanden sida vid sida"],
            ["Se en enda siffra", "Ingen tabell. Skriv siffran stort, med vad den betyder", "<em>32 % över break even</em>"],
        ]) +
        sg.use(note=["I en presentation frågar agenten alltid om siffrorna ska visas som grafer. Se <a href='powerpoint.html#tva-spar'>PowerPoint</a>"]))

    # ---------------------------------------------------------- tabeller
    t_num = table(["Konsult", "Timpris (kr)", "Break even (kr)", "Marginal", "Status"], [
        ["Anna Berg", "1&nbsp;100", "788", "+40&nbsp;%", st("good", "Över målet")],
        ["Björn Ek", "930", "700", "+33&nbsp;%", st("good", "Över målet")],
        ["Cecilia Holm", "1&nbsp;050", "913", "+15&nbsp;%", st("near", "Nära målet")],
        ["David Lind", "875", "824", "+6&nbsp;%", st("near", "Nära målet")],
        ["Erik Sand", "820", "847", "−3&nbsp;%", st("bad", "Under break even")],
    ], foot=["Snitt", "955", "814", "+17&nbsp;%", ""], num=(1, 2, 3))
    t_month = table(["Månad", "Utfall (tkr)", "Budget (tkr)", "Avvikelse (tkr)"], [
        ["Januari", "−235", "−68", "−167"],
        ["Februari", "−199", "−378", "+179"],
        ["Mars", "−66", "−272", "+206"],
        ["April", "−105", "−289", "+184"],
    ], foot=["Summa", "−605", "−1&nbsp;007", "+402"], num=(1, 2, 3))
    t_text = table(["", "Spår A: manuell", "Spår B: med AI"], [
        ["Passar när", "Du själv ska ändra efteråt", "Agenten ska leverera en färdig presentation"],
        ["Bygger på", "PowerPoint-mallen", "Webbens formspråk"],
        ["Ändra efteråt", "Enkelt, via layouterna", "Möjligt, men former ligger fritt"],
    ], cls="mg-table mg-table--compare")
    t_bad = ('<div class="mg-table-wrap"><table class="mg-table sg-table-bad"><thead><tr><th>Namn</th><th>Pris</th><th>BE</th><th>%</th></tr></thead><tbody>'
             '<tr><td>Anna Berg</td><td>1100</td><td>788,00</td><td>39,59</td></tr>'
             '<tr><td>Erik Sand</td><td>820</td><td>847</td><td>-3,2</td></tr>'
             '<tr><td>Björn Ek</td><td>930 kr</td><td>700</td><td>32,9</td></tr></tbody></table></div>')
    tables = sg.block("tabeller", "Tabeller", "Bra tabeller",
        "En bra tabell går att läsa rad för rad utan att man behöver tänka. Siffror står rakt under varandra, enheten står en gång och summan står sist. "
        "Tabellen bygger på komponenten <a href='komponenter.html#tabell'>Tabell</a>.",
        sg.sub("Siffror med status", "Jämför värden och visa status mot ett mål. Sorterad störst först, siffrorna högerjusterade och statusen med samma färger som i diagrammen.") +
        sg.demo(t_num, "plain") +
        sg.sub("Utfall mot budget", "Tid uppifrån och ned. Minustecken, inte bindestreck, och tecken på avvikelsen så att plus och minus syns direkt.") +
        sg.demo(t_month, "plain") +
        sg.sub("Jämföra alternativ med text", "När alternativen ska jämföras på flera punkter står kriterierna i första kolumnen och alternativen i var sin kolumn. Första kolumnen är fet och har ingen rubrik.") +
        sg.demo(t_text, "plain") +
        sg.sub("Rätt och fel", "Samma siffror, gjorda fel och rätt.") +
        sg.demo('<div class="sg-two">' + card(False, "Svår att läsa", t_bad,
                    "Förkortade rubriker utan enhet, enheten i en cell, siffror centrerade och med olika antal decimaler, bindestreck i stället för minustecken och ingen sortering.")
                + card(True, "Lätt att läsa", table(["Konsult", "Timpris (kr)", "Marginal"], [["Anna Berg", "1&nbsp;100", "+40&nbsp;%"], ["Björn Ek", "930", "+33&nbsp;%"], ["Erik Sand", "820", "−3&nbsp;%"]], num=(1, 2)),
                    "Hela ord i rubrikerna, enheten i rubriken, siffrorna högerjusterade med lika många decimaler och raderna sorterade.")
                + '</div>', "white") +
        sg.spec(["Regel", "Så gör du"], [
            ["Rubriker", "Hela ord och enheten inom parentes, till exempel <em>Timpris (kr)</em>. Aldrig enheten i varje cell"],
            ["Siffror", "Högerjustera med <code>.mg-num</code>, så att entalen står under varandra. Lika många decimaler i en kolumn"],
            ["Tusental och minus", "Mellanslag som tusentalsavgränsare (<em>1&nbsp;100</em>) och riktigt minustecken (<em>−</em>), inte bindestreck"],
            ["Ordning", "Sortera så att ordningen berättar: störst först, eller i tidsordning"],
            ["Status", "<code>.mg-status--good</code>, <code>--near</code> och <code>--bad</code>: en liten polygon i grönt, orange eller rött och alltid en text, så att färgen inte bär betydelsen ensam"],
            ["Summa och snitt", "Sist, i <code>&lt;tfoot&gt;</code>"],
            ["Storlek", "Högst sex kolumner och tio rader i en presentation. Fler rader hör hemma i en bilaga eller i ett diagram"],
        ]) +
        sg.use(do=["Ge tabellen en rubrik som säger slutsatsen, som för diagram",
                   "Lyft en rad genom att skriva om den i texten ovanför, inte med färg"],
               dont=["Färgade celler eller rader, utöver statusmarkeringen",
                     "Linjer i accentfärg eller tjockare linjer än hårlinjerna",
                     "Centrerade siffror"]), rose=True)

    # ---------------------------------------------------------- diagram
    months = "".join(f'<text x="{x}" y="166">{m}</text>' for x, m in zip(range(45, 281, 47), ["jan", "feb", "mar", "apr", "maj", "jun"]))
    series = '<polyline class="sg-chart__series" points="45,111 92,98 139,78.5 186,91.5 233,65.5 280,52.5"/>'
    line_ok = ('<svg class="sg-chart" viewBox="0 0 300 180" role="img" aria-label="Linjediagram i magenta med grå streckad referenslinje för målet 90 procent">'
               '<line class="sg-chart__axis" x1="40" y1="150" x2="285" y2="150"/>'
               '<line class="sg-chart__grid" x1="40" y1="117.5" x2="285" y2="117.5"/><line class="sg-chart__grid" x1="40" y1="52.5" x2="285" y2="52.5"/>'
               '<line class="sg-chart__ref sg-chart__ref--dashed" x1="40" y1="85" x2="285" y2="85"/>'
               '<text class="sg-chart__note" x="283" y="80" text-anchor="end">Mål 90 %</text>'
               + series + '<circle class="sg-chart__dot" cx="280" cy="52.5" r="4"/>'
               '<g class="sg-chart__ticks" text-anchor="end"><text x="34" y="153">80</text><text x="34" y="88">90</text><text x="34" y="56">95</text></g>'
               f'<g class="sg-chart__ticks" text-anchor="middle">{months}</g></svg>')
    bars_ok = ('<svg class="sg-chart" viewBox="0 0 300 180" role="img" aria-label="Stapeldiagram där fjärde kvartalet är magenta och övriga rosagrå, med en grå linje för snittet">'
               '<polygon class="sg-chart__bar" points="57,150 93,150 92,88 58,86"/>'
               '<polygon class="sg-chart__bar" points="117,150 153,150 152,57 118,55"/>'
               '<polygon class="sg-chart__bar" points="177,150 213,150 212,73 178,71"/>'
               '<polygon class="sg-chart__bar sg-chart__bar--hi" points="237,150 273,150 272,36 238,34"/>'
               '<line class="sg-chart__axis" x1="40" y1="150" x2="285" y2="150"/>'
               '<line class="sg-chart__ref" x1="40" y1="63" x2="285" y2="63"/>'
               '<text class="sg-chart__note" x="42" y="58">Snitt 16,8</text>'
               '<g class="sg-chart__vals" text-anchor="middle"><text x="75" y="105">12</text><text x="135" y="74">18</text><text x="195" y="90">15</text>'
               '<text class="sg-chart__val--hi" x="255" y="53">22</text></g>'
               '<g class="sg-chart__ticks" text-anchor="middle"><text x="75" y="166">Q1</text><text x="135" y="166">Q2</text><text x="195" y="166">Q3</text><text x="255" y="166">Q4</text></g></svg>')
    line_bad = ('<svg class="sg-chart" viewBox="0 0 300 180" role="img" aria-label="Felaktigt diagram med magenta referenslinje, blå stödlinjer och en ram i magenta">'
                '<rect class="sg-chart__bad-frame" x="36" y="20" width="252" height="132"/>'
                '<line class="sg-chart__bad-grid" x1="40" y1="117.5" x2="285" y2="117.5"/><line class="sg-chart__bad-grid" x1="40" y1="52.5" x2="285" y2="52.5"/>'
                '<line class="sg-chart__bad-ref" x1="40" y1="85" x2="285" y2="85"/>'
                '<polyline class="sg-chart__series sg-chart__series--orange" points="45,111 92,98 139,78.5 186,91.5 233,65.5 280,52.5"/>'
                f'<g class="sg-chart__ticks" text-anchor="middle">{months}</g></svg>')
    def hbar(x0, x1, y, h=16, cls=""):
        return f'<polygon class="sg-chart__bar {cls}" points="{x0},{y+1} {x1},{y} {x1-1},{y+h} {x0},{y+h}"/>'
    def legend(items):
        out, x = "", 0
        for cls, label in items:
            out += f'<polygon class="sg-chart__bar {cls}" points="{x},4 {x+10},3 {x+10},13 {x},14"/><text x="{x+15}" y="13">{label}</text>'
            x += 22 + len(label) * 5.4
        return f'<g class="sg-chart__legend">{out}</g>'
    people = [("Anna", 32, "sg-chart__bar--green"), ("Björn", 24, "sg-chart__bar--green"), ("Cecilia", 17, "sg-chart__bar--green"),
              ("David", 6, "sg-chart__bar--orange"), ("Erik", -4, "sg-chart__bar--red")]
    rows = ""
    for i, (name, v, cls) in enumerate(people):
        y = 30 + i * 25
        x1 = 120 + v * 4
        rows += hbar(min(120, x1), max(120, x1), y, cls=cls)
        rows += f'<text class="sg-chart__name" x="{min(120, x1) - 6}" y="{y + 12}" text-anchor="end">{name}</text>'
        rows += f'<text class="sg-chart__val" x="{max(120, x1) + 6}" y="{y + 12}">{"+" if v > 0 else "−" if v < 0 else ""}{abs(v)} %</text>'
    status_ok = ('<svg class="sg-chart" viewBox="0 0 300 180" role="img" aria-label="Liggande staplar sorterade efter marginal. Tre gröna når över 15 procent, en orange ligger mellan 0 och 15 och en röd ligger under break even. En streckad grå linje visar målet 20 procent.">'
                 + legend([("sg-chart__bar--green", "Över 15 %"), ("sg-chart__bar--orange", "0–15 %"), ("sg-chart__bar--red", "Under 0")])
                 + '<line class="sg-chart__axis" x1="120" y1="26" x2="120" y2="152"/>' + rows +
                 '<line class="sg-chart__ref sg-chart__ref--dashed" x1="200" y1="24" x2="200" y2="156"/>'
                 '<text class="sg-chart__note" x="200" y="170" text-anchor="middle">Mål 20 %</text></svg>')
    act, fc = [12, 15, 11, 17, 19, 16], [18, 21, 23]
    cols = ""
    for i, v in enumerate(act + fc):
        x = 44 + i * 26
        top = 150 - v * 4.5
        cls = "sg-chart__bar--hi" if i < len(act) else ""
        cols += f'<polygon class="sg-chart__bar {cls}" points="{x},150 {x+18},150 {x+18},{top+1} {x},{top-1}"/>'
        cols += f'<text class="sg-chart__val" x="{x+9}" y="{top-6}" text-anchor="middle">{v}</text>'
    labels = "".join(f'<text x="{53 + i*26}" y="166">{m}</text>' for i, m in enumerate(["jan", "feb", "mar", "apr", "maj", "jun", "jul", "aug", "sep"]))
    forecast_ok = ('<svg class="sg-chart" viewBox="0 0 300 180" role="img" aria-label="Staplar för utfall januari till juni i magenta och prognos juli till september i rosagrått, åtskilda av en lodrät streckad linje. En grå streckad linje visar budget 18.">'
                   + legend([("sg-chart__bar--hi", "Utfall"), ("", "Prognos")]) + cols +
                   '<line class="sg-chart__axis" x1="38" y1="150" x2="285" y2="150"/>'
                   '<line class="sg-chart__ref sg-chart__ref--dashed" x1="38" y1="69" x2="285" y2="69"/>'
                   '<text class="sg-chart__note" x="40" y="64">Budget 18</text>'
                   '<line class="sg-chart__ref sg-chart__ref--dashed" x1="199" y1="22" x2="199" y2="152"/>'
                   f'<g class="sg-chart__ticks" text-anchor="middle">{labels}</g></svg>')
    fig = lambda ok, title, svg, text: (f'<figure class="sg-chart-card"><span class="sg-demo-label">{"Rätt" if ok else "Fel"}</span>'
                                        f'<p class="sg-chart-card__title">{title}</p>{svg}<figcaption>{text}</figcaption></figure>')
    charts = sg.block("diagram", "Diagram", "Diagram och datavisualiseringar",
        "I diagram får linjer bära data. Dataserien har accentfärg, eftersom den är det läsaren ska se. "
        "Axlar, stödlinjer och referenslinjer, som ett mål eller ett snitt, är grå eller rosagrå och ger sammanhang.",
        sg.demo('<div class="sg-three">' +
                fig(True, "Tillgänglighet per månad", line_ok, "Dataserien i magenta. Målet som streckad referenslinje i grått. Stödlinjer i rosagrått.") +
                fig(True, "Leveranser per kvartal", bars_ok, "Staplarna är polygoner. Magenta lyfter det viktiga kvartalet. Snittet är en heldragen grå linje.") +
                fig(False, "Tillgänglighet per månad", line_bad, "Referenslinjen i magenta konkurrerar med datan. Ram i accentfärg och blå stödlinjer är dekoration.") +
                '</div>', "white") +
        sg.demo('<div class="sg-two">' +
                fig(True, "Fyra konsulter når målet på 20 %", status_ok, "Rubriken säger slutsatsen. Staplarna är sorterade, värdena står vid staplarna och färgerna visar status mot målet, förklarade ovanför.") +
                fig(True, "Prognosen ligger över budget från augusti", forecast_ok, "Utfallet i magenta, prognosen i rosagrått och en streckad linje där prognosen börjar. Budgeten är en streckad grå referenslinje.") +
                '</div>', "white") +
        sg.sub("Pedagogik", "Ett diagram ska gå att förstå på några sekunder. Bygg det i den här ordningen.") +
        sg.spec(["Steg", "Så gör du"], [
            ["Ett budskap", "Bestäm vad läsaren ska se. Ett diagram per budskap"],
            ["Rubriken säger slutsatsen", "Till exempel <em>Fyra konsulter når målet på 20 %</em>. En etikett ovanför säger vad som mäts och i vilken enhet, till exempel <em>Timpris mot break even, november</em>"],
            ["Rätt diagramtyp", "Utveckling över tid: staplar eller linje per månad. Jämförelse mellan personer eller delar: liggande staplar"],
            ["Sortera", "Störst först, så att ordningen berättar. Tid läses alltid från vänster till höger"],
            ["Värden vid staplarna", "Skriv ut värdena och hoppa över värdeaxeln. Underlaget får stå i grått bredvid, till exempel <em>1 100 / 788</em>"],
            ["Visa målet", "Mål, budget eller gräns som referenslinje med etikett direkt vid linjen"],
            ["Färger som betyder något", "Förklara färgerna i en teckenförklaring ovanför diagrammet. Samma färg betyder samma sak i hela presentationen"],
            ["Skilj utfall från prognos", "Utfall i magenta, prognos i rosagrått och en lodrät streckad linje där prognosen börjar"],
            ["Animera med måtta", "I en grafisk presentation får staplarna växa fram en i taget i läsordning, med värdet när stapeln är klar. Inga animationer i en textbaserad presentation, och inga när <code>prefers-reduced-motion</code> är på"],
        ]) +
        sg.spec(["Del", "Färg", "Linje"], [
            ["Dataserie (linjediagram)", "Accentfärg, magenta först", "2–2,5 px, rundade fogar"],
            ["Staplar", "Rosagrå 200, magenta för det som ska lyftas", "Ingen. Fyllda polygoner, inga rundade hörn"],
            ["Status mot ett mål", "Grön når målet, orange ligger nära, röd ligger under gränsen", "Ingen. Fyllda polygoner"],
            ["Prognos och jämförelse", "Rosagrå 200, bredvid utfallet i magenta", "Ingen. Fyllda polygoner"],
            ["Referenslinje (mål, snitt, gräns)", "Grå 300 eller text-2, med etikett", "1,5 px, heldragen eller streckad"],
            ["Axel", "Rosagrå 200", "1 px, bara baslinjen"],
            ["Stödlinjer", "Rosagrå 100", "1 px, få och vågräta"],
            ["Etiketter och värden", "Text-2. Värden i staplarna, vita i en magenta stapel", "Roboto, minst 10 px"],
        ]) +
        sg.use(do=["Låt en dataserie bära accentfärgen och resten vara rosagrå",
                   "Skriv ut vad referenslinjen betyder direkt vid linjen, till exempel <em>Mål 90 %</em>",
                   "Rita staplar som polygoner med lite liv i topparna, som andra former"],
               dont=["Referenslinjer eller stödlinjer i accentfärg",
                     "Ramar runt diagrammet eller understrukna diagramrubriker",
                     "Fler än fyra accentfärger i samma diagram",
                     "Färger utan förklaring, eller samma färg för olika saker",
                     "Rubriker som bara säger vad diagrammet visar, till exempel <em>Resultat per månad</em>"],
               note=["Undantaget från regel 1 och 2 gäller bara linjer och färger som bär data. Allt runt diagrammet följer de vanliga reglerna",
                     "Gul klarar inte kontrasten mot vitt. Använd orange för <em>nära målet</em>"]))

    ai = sg.ai_start("ai", "Låt en AI-agent göra tabellen eller diagrammet. Agenten följer reglerna på den här sidan.",
        "Visa de här siffrorna som en tabell eller ett diagram enligt Magellos formspråk. Siffrorna: ",
        label="Med AI", title="Gör tabeller och diagram med en AI-agent",
        example="timpris och break even per konsult för november")

    return choose + tables + charts + ai
