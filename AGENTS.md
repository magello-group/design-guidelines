# Instruktioner för AI-agenter — Magellos designspråk

Du ska skapa eller ändra grafisk kommunikation för Magello: webb, dokument, presentationer, bilder eller sociala medier. Den här katalogen är din enda källa till hur Magello ser ut. Följ den, och uppfinn inget eget.

**Läs ordagrant.** Läs den här filen och filerna den pekar på i sin helhet, inte via en sammanfattning. Bäst är att klona repot, `git clone https://github.com/magello-group/design-guidelines`, eller använda en GitHub-koppling. Kan du inte det, be användaren om åtkomst till GitHub innan du börjar. Har du bara ett webbhämtningsverktyg, hämta filerna från `https://magello-group.github.io/design-guidelines/<sökväg>`, till exempel `…/docs/design-language.md`, och inte från github.com, vars sidor bara delvis går att läsa. Alla sökvägar nedan är relativa till repots rot.

**Finns som Claude Skill.** Pluginet och skillen `magello-design` (`plugins/magello-design/`, se `styleguide/claude-skill.html`) innehåller den här filen och det mesta den pekar på. Läser du i skillen är sökvägarna relativa till skillens mapp.

**Presentationer har tre spår.** Spår A: PowerPoint för manuell framtagning. Spår B: PowerPoint för AI-framtagning. Spår C: webbpresentation i HTML. Fråga alltid vilket spår som gäller (avsnitt 2).

## 1. Läs i den här ordningen

| Uppdrag | Läs |
|---|---|
| **Alla uppdrag** | `docs/design-language.md` (designspråket i ord, sju principer) |
| **Webb, UI, Strapi** | `docs/design-guidelines-web.md`, öppna `styleguide/` och kopiera `styleguide/css/magello.css` + `styleguide/js/magello.js` **oförändrade**. Med Tailwind: importera även `tokens/tailwind.css` (v4-tema) |
| **Tabeller, diagram och siffror** | `styleguide/tabeller-diagram.html`: tabell eller diagram, bra tabeller (högerjusterade siffror med `.mg-num`, status med `.mg-status`) och diagram med pedagogik och färger |
| **All text** (webb, dokument, presentationer, CV, LinkedIn, e-post) | `styleguide/sprak.html`: tonen (personligt men professionellt), ord vi använder (till exempel *tech-partner*) och ord vi aldrig använder (till exempel *gedigen*, som ersätts med *lång*, och överdrivet säljande text). Värdena finns i `voice` i `tokens/tokens.json` |
| **Word** | `docs/design-language.md`, `docs/office-mallar.md`, `styleguide/word.html` och mallen `assets/templates/Word-mall.dotx` |
| **PowerPoint** | **Fråga först vilket spår som gäller** (se avsnitt 2). Spår A, PowerPoint för manuell framtagning: `docs/office-mallar.md`, `styleguide/powerpoint.html`, `styleguide/typsnitt.html` (Kattux) och `assets/templates/Powerpoint-mall.potx`. Spår B, PowerPoint för AI-framtagning: `docs/presentation-webb.md` och `tools/presentation/`. Spår C, webbpresentation i HTML: `styleguide/presentationer/` (mall, exempel och README), `styleguide/css/magello-deck.css` och `styleguide/js/magello-deck.js` |
| **PDF** | `docs/design-language.md`, `tokens/tokens.json` (typ i pt), formerna i `assets/shapes/`. Skapas PDF:en från Word eller PowerPoint gäller raden ovan |
| **Bilder, SVG, sociala medier** | `docs/design-language.md` (avsnittet Bilder och Bildverktyget), `tokens/tokens.json` (färg, former), `assets/shapes/`, `assets/logos/`, `assets/images/black-and-white/` (alla foton visas i `styleguide/bildbank.html`), ikoner i `assets/graphics/` (alla visas i `styleguide/ikoner.html`) |
| **Video och ljud** | `styleguide/ljud.html` och avsnittet Ljud i `docs/design-language.md`. Filerna ligger i `assets/audio/`, värdena i `assets.audio` i `tokens/tokens.json`. **Gör du en film, titta alltid först på de två formaten** i `styleguide/videoredigering.html`: repona [Torsdagsfika](https://github.com/magello-group/torsdagsfika) och [Vem är konsulten?](https://github.com/magello-group/vem-ar-konsulten), med sina `AGENTS.md`, och exempelfilmerna där. Använd formatet som passar, eller utgå från det som liknar mest |
| **E-postsignatur** | `styleguide/e-postsignatur.html` (signaturen, HTML och textversion). Ändra inte innehållet, byt bara namn, titel, LinkedIn och mobilnummer |
| **Profilbilder, LinkedIn-bilder, svartvita miljöbilder, kundlogotyper** | Bildverktyget https://linkedin-profile-image.magello.se och avsnittet Bildverktyget i `docs/design-language.md` |
| **Nya magello.se (utkast)** | Bara när uppdraget gäller den nya webbplatsen: `webbdesign/AGENTS.md`. Mappen finns i repot och på GitHub Pages, inte i skillen. För all annan webb gäller raden Webb ovan |
| **Ny komponent eller ändring av formspråket** | `DECISIONS.md`, `styleguide/`, och avsnittet [Utveckla formspråket](#6-utveckla-formspråket) nedan |

Texten räcker inte för att få rätt utseende. **Facit är `styleguide/` (levande exempel), `styleguide/css/magello.css` och `tokens/tokens.json`.** Avviker ditt resultat från dem har du fel.

## 2. Arbetssätt

1. **Fråga först.** Ställ frågorna i slutet av `docs/design-language.md` (alla medier) och, för webb, avsnitt 2 i `docs/design-guidelines-web.md`. Föreslå standardvalet (★) om användaren inte har en åsikt. Fråga aldrig samma sak två gånger.
   **Presentationer:** fråga alltid vilket spår användaren vill ha, innan du gör något annat:
   - **Spår A, PowerPoint för manuell framtagning (Magellos PowerPoint-mall).** Presentationen byggs i `Powerpoint-mall.potx` med mallens layouter och platshållare, så att användaren enkelt kan ändra och bygga vidare själv. Se `docs/office-mallar.md`.
     *Exempel:* ”Gör ett utkast i PowerPoint-mallen till en presentation om vårt erbjudande inom Cloud. Jag fyller på och ändrar själv efteråt.”
   - **Spår B, PowerPoint för AI-framtagning (webbens formspråk).** Agenten konstruerar hela presentationen från en tom 16:9-presentation så att den ser ut som webben: signaturytan på förstasidan, stor typografi, helbilder, luft. Se `docs/presentation-webb.md` och biblioteket i `tools/presentation/`.
     *Exempel:* ”Gör en färdig presentation, 10 bilder, om vårt erbjudande inom Cloud till en kund i energibranschen. Leverera .pptx och PDF.”
   - **Spår C, webbpresentation i HTML.** Presentationen är en statisk HTML-fil som ser ut som webben och öppnas direkt från disk i webbläsaren, utan server. Signaturheadern på första bilden roterar bort som på webbens undersidor. Talarvyn (tangent P) visar aktuell och nästa bild, anteckningar, tid sedan start och valfri nedräkning i ett eget fönster, som i PowerPoint. Kopiera `styleguide/presentationer/mall/` och läs `styleguide/presentationer/README.md`. Se exemplet i `styleguide/presentationer/exempel/`.
     *Exempel:* ”Gör en webbpresentation om vårt erbjudande inom Cloud som jag kan visa i webbläsaren och skicka som fil, med talaranteckningar.”
     **Följdfråga för spår C: hur ska presentationen tas fram?**
     - **”Jag kommer ta fram presentationen med Claude (AI).”** Leverera en enda HTML-fil med allt innehåll. CSS, JavaScript, logotyper och foton bakas in i filen, med fotona nedskalade. Typsnitten får hämtas från Google Fonts, så filen kräver internet för att visas rätt. Filen öppnas med ett dubbelklick och kan skickas vidare som den är. Vill användaren ändra något ber hen agenten göra det.
     - **”Jag vill ha en start och manuellt skriva innehållet själv.”** Leverera en zip-fil med `index.html` i roten och resurserna under `assets/`, som i `styleguide/presentationer/mall/`. Användaren skriver och ändrar innehållet i en editor, till exempel VS Code, och kan versionshantera presentationen.

     ★ Ta fram presentationen med Claude (en HTML-fil). Behåll alltid källan med mappstrukturen, så att den fristående filen kan byggas om när innehållet ändras.
   ★ Spår A (manuell framtagning) om användaren själv ska fortsätta arbeta i presentationen, spår B (AI-framtagning) om agenten ska leverera en färdig .pptx, spår C om presentationen ska versionshanteras, delas som fil eller länk, eller visas i webbläsaren. Blanda aldrig spåren.
   **Följdfrågor för alla presentationer, efter spåret.** Ge ett förslag på varje fråga utifrån innehållet och säg kort varför.
   - **Vilken stil ska presentationen ha?**
     - **Grafisk och visuell, med animationer där det passar.** Foton, ikoner och diagram bär budskapet, med få ord per bild. Animationer används bara när de hjälper berättelsen, till exempel staplar som växer fram eller punkter som kommer en i taget, aldrig som dekoration. Passar när någon presenterar: säljmöten, kickoffer, resultat.
     - **Enkel och textbaserad.** En rubrik och några korta punkter per bild, utan animationer. Passar arbetsmöten, beslutsunderlag och material som ska läsas utan talare.

     ★ Grafisk och visuell om presentationen visas av en talare, enkel och textbaserad om den ska läsas på egen hand.
   - **Finns siffror? Fråga alltid om de ska visas som tydliga grafer.** Vill användaren det, bygg graferna med en genomtänkt pedagogik och färger som betyder något, enligt avsnittet Diagram i `styleguide/tabeller-diagram.html`. Accentfärger får användas i grafer.
     ★ Graf när siffrorna ska jämföras eller visa en utveckling, tabell när läsaren ska slå upp exakta värden.
2. **Bygg med tokens, inte med ögonmått.** Färger, typsnitt, avstånd och former hämtas ur `tokens/tokens.json` eller `magello.css`. Hitta aldrig på mellanvärden.
3. **Kopiera, skriv inte om.** På webben kopierar du `magello.css` och `magello.js`. Markup kopierar du från motsvarande styleguide-sida.
4. **Självgranska** mot checklistan nedan innan du levererar. Jämför visuellt med styleguiden.
5. **Rapportera avvikelser.** Måste du bryta mot en regel, säg vilken och varför. Gissa inte tyst.
6. **Skriv på svenska.** Utan utropstecken och utan fluffiga adjektiv. Rubriker beskriver vad något är eller gör.

## 3. Hårda regler (bryt aldrig utan att fråga)

1. **Inga linjer som avgränsare.** Struktur skapas av luft, bakgrundsskiften och former. Undantag: hårlinjer i tabellceller, ramen runt formulärfält och mobilmenyns listor, i rosagrått. I diagram och datavisualiseringar får linjer användas: axlar, stödlinjer och referenslinjer (till exempel mål eller snitt) i grått eller rosagrått, och dataserier i linjediagram, som får ha accentfärg. Exempel och mått: avsnittet Diagram i `styleguide/tabeller-diagram.html`.
2. **Accentfärger är fyllnad, aldrig kant, streck eller understrykning.** Magenta, blå, orange, grön, röd, gul fyller former, ikoner, knappar och text. I diagram får accentfärgerna bära betydelse, till exempel grön, orange och röd för status mot ett mål. Se avsnittet Diagram i `styleguide/tabeller-diagram.html`.
3. **Alla synliga former är polygoner.** Ingen kant är exakt vågrät eller lodrät. Hörnen avviker 2–7 %. Inga rundade hörn (personbilder är enda cirkeln).
4. **Foton är alltid svartvita** (`grayscale(1) contrast(1.05)`) och beskurna i polygonform. Ikoner är alltid i full färg. Undantag: **skärmdumpar och filmer av ett program** får alltid vara verklighetstrogna, i färg och med programmets eget utseende, så att programmet känns igen. Det gäller i instruktioner och i annat material. Formspråket gäller runt dem. Se avsnittet Skärmdumpar i `styleguide/bilder-ikoner.html`.
5. **Rosagrått är kärnan.** Sidan är i huvudsak svart, vit och rosagrå. Magenta används sparsamt: primär knapp, sektionsrubrik, länk, utvalt ord.
6. **Typsnitt:** Roboto Condensed för allt som signalerar (rubriker, knappar, etiketter), Roboto för allt som berättar (brödtext). Inga andra typsnitt. Undantag: specialtypsnittet **Kattux** (Kattux Abc 20) får användas vid speciella tillfällen, främst i PowerPoint, för ett kort budskap i stor storlek (minst 28 pt), högst ett element per bild eller sida, aldrig i brödtext, knappar eller navigation. Se `styleguide/typsnitt.html`.
7. **Inga gradienter, inga skuggor, inget mörkt läge.** (Funktionella undantag finns, se `docs/design-guidelines-web.md` avsnitt 5 och 41.)
8. **En primär knapp per vy.** Primär = magenta, sekundär = rose-200. Ingen outline-knapp.
9. **Det sista steget i en process är alltid magenta.**
10. **Informationsrutor läggs efter varandra i full bredd**, aldrig i en smal högerkolumn bredvid texten.
11. **Allt innehåll delar vänsterkant med logotypen.**
12. **Inga löpnummer (01, 02, 03)** som dekoration.
13. **Text på foto** läggs på en vit polygonplatta, aldrig direkt på bilden.
14. **Respektera `prefers-reduced-motion`** och håll kontrast på minst 4,5 : 1 för brödtext.
15. **Word utgår alltid från Magellos officiella mall** (`assets/templates/Word-mall.dotx`). **PowerPoint följer det spår användaren valt:** spår A (manuell framtagning) utgår från `assets/templates/Powerpoint-mall.potx`, spår B (AI-framtagning) byggs från en tom 16:9-presentation enligt `docs/presentation-webb.md`, spår C utgår från `styleguide/presentationer/mall/`. Med mall: skapa själv en kopia och byt innehållstypen från mall till dokument (.potx → .pptx, .dotx → .docx), använd mallens layouter och formatmallar, och ändra inte tema, bakgrunder eller sidhuvud. Utgå aldrig från en annan mall. Be aldrig användaren köra kommandon. Se `docs/office-mallar.md`.
16. **Profilbilder, LinkedIn-banners och -inlägg, svartvita miljöbilder och kundlogotyper görs i bildverktyget** https://linkedin-profile-image.magello.se, aldrig för hand. Hänvisa användaren dit och säg vilken tjänst som passar. Färdiga kundlogotyper till CV ligger i `assets/assignments-logos/` (visas på `styleguide/kundlogotyper.html`), och färdiga LinkedIn-banners i `assets/linkedin-banners/` (`styleguide/linkedin-banners.html`). Kolla där först.

## 4. Använda `tokens/tokens.json`

Filen är maskinläsbar och är källan till färger, typografi (web, tryck, presentation), avstånd, layout, rörelse, former och regler.

```python
import json
t = json.load(open("tokens/tokens.json"))
magenta = t["color"]["accent"]["magenta"]["value"]            # "#EC008C"
btn     = t["shape"]["polygons"]["button"]["points"]           # [[2,5],[99,0],[100,88],[97,100],[0,95]]
h2_pt   = t["type"]["print"]["h2"]["pt"]                       # 18  (Word)
```

**Rita en form som SVG** (till exempel för en bild eller en slide): skriv en `<polygon>` i en viewBox på `0 0 100 100` med `preserveAspectRatio="none"` och punkterna ur `shape.polygons`. Färdiga filer finns i `assets/shapes/` (genereras ur `tokens.json` när GitHub Pages bygger).

**Typografi i dokument:** i Word och PowerPoint kommer typografin från mallens formatmallar och layouter (se `docs/office-mallar.md`). `type.print` och `type.presentation` beskriver samma skala i pt, för kontroll och för andra medier. Brödtext i presentation aldrig under 18 pt, absolut minimum 14 pt.

**Office-mallar:** `assets.officeTemplates` i tokens anger filer, layouter och formatmallar. Mallarna i `assets/templates/` är originalen.

## 5. Checklista innan leverans

- [ ] Utgår Word från Magellos mall? Följer PowerPoint det spår användaren valt (A, manuell framtagning: mallens layouter. B, AI-framtagning: `docs/presentation-webb.md`)?
- [ ] Syns den rosagrå signaturytan där den ska (förstasida, omslag, header)?
- [ ] Är alla synliga former polygoner utan exakt raka kanter?
- [ ] Är alla foton svartvita och beskurna i polygonform? Skärmdumpar och filmer av program undantagna: visar de programmet som det ser ut, utan personuppgifter?
- [ ] Är magenta bara fyllnad, rubrikfärg och länk, aldrig linje?
- [ ] Är rubriker Roboto Condensed och brödtext Roboto? På webben: är H2 magenta? I presentationer för AI-framtagning (spår B): är rubrikerna svarta, som DocTitle och h1? I webbpresentationer (spår C): följer rubrikerna D-62?
- [ ] Presentation: frågade du om stil (grafisk och visuell eller enkel och textbaserad) och om siffrorna ska visas som grafer? Säger varje grafs rubrik slutsatsen, och förklaras färgerna?
- [ ] Spår C: levererades det format användaren valde? En HTML-fil: ligger CSS, JavaScript och bilder inne i filen, så att den bara behöver internet för typsnitten? Zip-fil: ligger `index.html` i roten och allt annat under `assets/`?
- [ ] Är all text på svenska, utan utropstecken?
- [ ] Följer texten `styleguide/sprak.html`: personlig men professionell, inga ord ur `voice.neverUse` och ingen överdrivet säljande text?
- [ ] Ligger allt innehåll på samma vänsterkant som logotypen?
- [ ] Ligger infoblock efter varandra i full bredd?
- [ ] Finns högst en primär knapp eller handling per vy?
- [ ] Är ikonerna i full färg och utan opacity?
- [ ] Har alla tokens som används ett värde? (På webb: kör token-kontrollen i `docs/design-guidelines-web.md` avsnitt 4.)
- [ ] Är kontrasten minst 4,5 : 1 för brödtext? (Magenta text på vitt klarar bara stor eller fet text.)
- [ ] Jämförde du resultatet visuellt med motsvarande sida i `styleguide/`?

## 6. Utveckla formspråket

Formspråket ska kunna växa, men som ett system: en ny sak ska stärka de sju principerna, inte kringgå dem.

1. **Härled först.** Finns det ett liknande mönster? Återanvänd dess form, färg och rörelse. Bryter din lösning mot en princip är den fel.
2. **Lägg nya komponenter som modifier** på en befintlig (`.mg-card--namn`), inte som en kopia med egen polygon.
3. **Uppdatera i den här ordningen:**
   1. `tokens/tokens.json` (nya färger, former eller värden).
   2. `styleguide/css/magello.css` (och `magello.js` vid beteende). Håll tokens i `:root`.
   3. En sida i `tools/pages/` med levande exempel, "Gör / Gör inte / Tänk på" och markup.
   4. `docs/design-language.md` (om principerna eller mediaoberoende regler ändras) och `docs/design-guidelines-web.md` (webbdetaljer).
   5. En rad i `DECISIONS.md` med datum och motivering.
4. **Testa** att komponenten ser rätt ut i 375, 768, 1280 och 1842 px, med bara rubriken ifylld och med allt ifyllt, och med tangentbord.
5. **Fråga användaren** innan du ändrar en hård regel (avsnitt 3) eller en befintlig komponents utseende.

## 7. Vad du inte gör

- Rundade hörn på rektanglar, perfekt raka kanter på synliga former.
- Linjer, accentfärgade kanter eller understrykningar som dekoration.
- Gradienter, skuggor, genomskinliga ikoner, färgfoton, mörkt läge.
- Fler än ett typsnittspar (Kattux vid speciella tillfällen undantaget, se regel 6). Fler än en accentfärg per komponent (processteg undantagna).
- Högerställda informationsrutor. Löpnummer som dekoration.
- Egna färgvärden, egna avstånd (20, 40 px) eller egna `max-width` på containrar.
- Skriva om `magello.css` från beskrivningen i stället för att kopiera den.
