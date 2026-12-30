# Beslutslogg — ny design för magello.se

Beslut för den nya designen, med datum och motivering. Designspråkets beslut (D-01 och framåt) i `../DECISIONS.md` gäller, utom där ett beslut här säger något annat. **Lägg nya beslut längst ned.**

Format: `ID · Datum · Beslut — Varför`.

## Avvikelser från designspråket

| ID | Datum | Beslut | Varför |
|---|---|---|---|
| W-01 | 2026-12-30 | Foton i artiklar får vara i färg. Ersätter D-04 och regel 4 för den nya webbplatsen | Artiklarnas bilder visar verkliga händelser och personer och ska kännas levande |
| W-02 | 2026-12-30 | Personbilder ligger i textspalten till höger, cirka 45 % av spaltens bredd, och texten flyter runt dem. På mobil tar de hela bredden | Bilden hör till stycket bredvid. Texten behåller en rak vänsterkant |
| W-03 | 2026-12-30 | Länkar i löptext är magenta med en tunn understrykning i `--mg-rose-300`. Vid hover blir texten svart och understrykningen `--mg-grey-300`. Undantag från D-01 och D-02 för länkar | Länkar ska gå att se utan att lita på färgen, vilket WCAG kräver. Understrykningen är rosagrå, inte en accentfärg. Magello-blått prövades och valdes bort: 2,61 : 1 mot vitt |

## Artikelsidan

| ID | Datum | Beslut | Varför |
|---|---|---|---|
| W-04 | 2026-12-30 | Löptexten är högst 680 px bred (`--mg-text-w`). Video, tabell och bild i full bredd får gå bredare | Radlängd på 60–75 tecken är lättast att läsa |
| W-05 | 2026-12-30 | Artikeln har en huvudrubrik och en underrubrik i samma `h1`. Underrubriken är Roboto Condensed 400, svart och mindre | Kort huvudrubrik som fångar, underrubrik som förklarar |
| W-06 | 2026-12-30 | Mellanrubrikerna (`h2`, `h3`) är större än i designspråkets prosa | Tydligare struktur i långa texter |
| W-07 | 2026-12-30 | Alla plattor i artikeln (infoblock, ljudspelare, nedladdning, frågor och svar, textruta, video) är `--mg-rose-50` | En lugn ljus nyans gör att plattorna inte konkurrerar med texten |
| W-08 | 2026-12-30 | Videon visas som en tumnagel med en polygonformad spelknapp och laddar YouTube (youtube-nocookie) först när man klickar | Snabbare sida och inga kakor från YouTube innan läsaren valt att se filmen |
| W-09 | 2026-12-30 | Uppmaningen (CTA) är en rosagrå platta i två kolumner: rubrik, text och primär knapp till vänster, foto på kontaktpersonen med en vit kontaktplatta under till höger | Uppmaningen är sidans viktigaste handling och ska synas mer än Fler artiklar |
| W-10 | 2026-12-30 | Fler artiklar är en lista med bild till vänster och rubrik, datum och kort sammanfattning till höger. Varje bild får en av designspråkets bildpolygoner, lugnad till halva avvikelsen, slumpad per bild | Lätt att skumma. Polygonerna ger rörelse utan att störa |
| W-11 | 2026-12-30 | Nedladdningar har en Magello-pil mot ett streck till höger, i `--mg-rose-300`, som studsar och blir `--mg-grey-300` vid hover | Visar att något laddas ned, utan att ta uppmärksamhet från titeln |

## Bilder

| ID | Datum | Beslut | Varför |
|---|---|---|---|
| W-12 | 2026-12-30 | Bilder i artikeln går att klicka på. De öppnas i full storlek på en ljust rosagrå yta, med bildtext, metadata (foto, datum, storlek, format, licens, filstorlek), en primär knapp för nedladdning och pilar mellan bilderna. Vid hover visas en blå polygonplatta med ett vitt i | Läsaren ska kunna se och använda bilderna. Ingen mörk bakgrund, i linje med D-06 |
| W-13 | 2026-12-30 | Bilderna på magello.se licensieras med Creative Commons Erkännande 4.0 (CC BY 4.0). Bildvisningen visar en färdig källhänvisning att kopiera, och varje bild beskrivs som `ImageObject` med licens för sökmotorer | Andra får använda bilderna fritt, även kommersiellt, så länge de anger Magello som källa. Licensen gäller fotot, inte personerna på det: de som syns ska veta om att bilderna är fria att använda |
