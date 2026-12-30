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

## Startsidan

| ID | Datum | Beslut | Varför |
|---|---|---|---|
| W-14 | 2026-12-30 | magello.se har inget CMS. Sidorna är statisk HTML som Claude uppdaterar, så startsidan får ha rörelse och interaktion som ett CMS inte klarar. Tre förslag tas fram: A Berättelsen (skrollstyrd berättelse om hur vi arbetar), B Resan (fyr och öar i sidled, Magello som upptäcktsresande) och C Vad vill ni bygga? (besökaren väljer område). All rörelse stängs av med `prefers-reduced-motion`, och på mobil visas innehållet utan skrolleffekter | Startsidan ska förklara vad vi gör, vara annorlunda och ändå kännas som Magello |
| W-15 | 2026-12-30 | Förslag D, Typografin: inspirerat av stora bilsajter. Mycket stor rubrik (upp till 10,5 rem) där sista raden är grå, en bild kant i kant med polygonkant och lätt parallax, ett påstående i stor text som tänds ord för ord, områdena i en karusell med pilknappar och två stora ingångar (Torsdagsfika, Jobba hos oss). Inget centreras: allt ligger på logotypens vänsterkant | Användaren ville ha ett mer typografidrivet förslag. B Resan är hittills favoriten |
| W-16 | 2026-12-30 | Förslag D, Typografin, är vald som startsida och ligger i `sidor/startsida.html`. A–C är borttagna, med sina stilar, skript och bilder | Användaren valde D framför B Resan, som var favorit innan |
| W-17 | 2026-12-30 | Startsidan lyfter kunder, case och vad vi gör. Under rubriken ligger ett foto på personer i möte i stället för publik bakifrån. Sedan kommer i ordning: kundlogotyper i gråskala (i färg vid pekning), de sex områdena, tre kundcase med en stor magenta siffra som resultat och bild och text som byter sida, och sist påståendet. Logotyperna är kopior ur `assets/assignments-logos/` i `bilder/kunder/` | Besökaren ska snabbt se vilka vi arbetar med, vad vi gör och vad det har gett |
| W-18 | 2026-12-30 | Kundcasen på startsidan är de riktiga casen från magello.se, med deras bilder: ICA och Sergel stora, Swedbank Försäkring, Moverot och SOS Barnbyar i en rad under, och en knapp till alla case. Foton visas svartvita. Skärmdumparna från Moverot och SOS Barnbyar visas i färg och utan beskärning, enligt hård regel 4. Den stora siffran togs bort eftersom casen inte har några publicerade siffror. Bilderna ligger i `bilder/case/` | Platshållarna ersätts med case vi kan stå för |
| W-19 | 2026-12-30 | Kundlogotyperna visas i färg. Karusellen med områdena ersätts av sex paneler i full bredd, en per område. Varje panel har ett svartvitt foto med parallax och en vit platta med ikon, rubrik, text och områdesansvarig med rund porträttbild, namn och titel. Porträtten är den enda cirkeln (hård regel 3). Parallaxen gäller också bilden under rubriken, men stängs av på mobil och med `prefers-reduced-motion`. Ansvariga och bilder kommer från områdessidorna på magello.se och ligger i `bilder/personer/` och `bilder/omraden/` | Varje område ska få ett ansikte och en egen bild |
| W-20 | 2026-12-30 | Toppen på startsidan är en tvåkolumnare: rubrik, ingress och knappar till vänster, och fotot fyller högra halvan ut till sidans kant och upp under navigationen, med parallax. Ingen text ligger på fotot. Rubriken är något mindre (upp till 8 rem) för att rymmas i sin kolumn. På mobil ligger fotot i full bredd under knapparna | Rubrik, bild och handling ska synas tillsammans direkt, och bilden ska kännas stor |
| W-21 | 2026-12-30 | Områdena visas som ett index: alla sex namn i en lista i stor text till vänster, och till höger bild, rubrik, text, de delar som ingår, ansvarig och länk för ett område i taget. Listan byter område var sjätte sekund tills besökaren väljer ett med klick eller piltangenter. Att peka visar området och pausar bytet, och bytet pausar när listan inte syns. Animationerna är långsamma: bilden öppnas från mitten till en polygon på 1,4 sekunder och texten tonar in efter. Allt stängs av vid `prefers-reduced-motion`. Delarna kommer från områdessidorna på magello.se. Ersätter panelerna med parallax i W-19 | De sex panelerna var svåra att överblicka. Fyra varianter jämfördes, och indexet valdes |
| W-22 | 2026-12-30 | Indexet med områdena visar ingen bild, bara rubrik, text, delar, ansvarig och länk. Texten tonar in och glider upp när området byts | Bilderna tillförde inget om vad områdena innehåller |
| W-23 | 2026-12-30 | På dator står avsnittet med områdena still medan man skrollar, och skrollen stegar igenom alla sex områden innan sidan går vidare (ungefär 40 % av skärmhöjden per område). Klick på ett namn flyttar skrollen till det området. Det automatiska bytet går var 3,5 sekund och väntar en stund efter att man skrollat. På mobil skrollar avsnittet som vanligt | Besökaren ska se alla områden innan resten av sidan |
| W-24 | 2026-12-30 | Kundlogotyperna glider långsamt i sidled i ett oändligt band, från logotypens vänsterkant ut till fönstrets högerkant, och pausar när man pekar eller fokuserar. Vid minskad rörelse står de still. Huvudrubriken heter "Tech som håller i längden". Avsnittet med områdena har rubriken "Vår expertis finns främst inom", större än områdesnamnen, och en introtext om Magello sedan 1996 | Logotyperna skulle kännas levande. "Tech" matchar tech-partner i etiketten ovanför |
