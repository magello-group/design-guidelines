# Ny design för magello.se

Utkast till en ny design för [www.magello.se](https://www.magello.se). Den bygger på Magellos designspråk i det här repot, men gör egna val där webbplatsen behöver det, till exempel foton i färg och personbilder som texten flyter runt.

**Status:** utkast. Inget här gäller för annat än nya magello.se förrän det har flyttats in i designspråket och fått ett beslut i `../DECISIONS.md`.

Öppna [`index.html`](index.html) för att se sidorna.

## Isolerad från designspråket

Mappen står för sig själv, så att den kan flyttas till ett eget repo:

- Allt den behöver ligger här: CSS, JavaScript, bilder och ljud.
- Det enda den hämtar utanför mappen är designspråkets grund, `magello.css` och `magello.js`, från `../styleguide/`. Den ändrar dem aldrig. Allt eget ligger i `css/webbdesign.css` och `js/webbdesign.js`, som läses in efter grunden.
- Styleguiden, `AGENTS.md` i roten och Claude-pluginet `magello-design` använder inget härifrån. Pluginet byggs utan den här mappen.
- Egna beslut står i [`DECISIONS.md`](DECISIONS.md) med prefixet W, inte bland designspråkets D-beslut.

## Innehåll

| Sökväg | Innehåll |
|---|---|
| `index.html` | Startsida med alla sidor |
| `sidor/artikel.html` | Artikelsida med alla element: video, bilder, citat, listor, tabell, textruta, infoblock, ljudspelare, nedladdning, frågor och svar, källor, taggar och dela, skribent, uppmaning och fler artiklar |
| `sidor/startsida.html` | Startsidan, typografidriven (W-15, W-16) |
| `css/startsida.css`, `js/startsida.js` | Det som bara startsidan använder. Klasserna börjar med `st-` och `sd-` |
| `sidor/omrade.html`, `case.html`, `oversikt.html`, `event.html`, `ramavtal.html`, `innehall.html`, `kontakt.html`, `textsida.html`, `404.html` | Platshållare för de andra sidtyperna: sidhuvud, rubrik och block som säger vad som ska ligga där. Ersätts med riktig design en i taget (W-25) |
| `css/mallar.css` | Blocken i platshållarna. Klasserna börjar med `ph-`. Tas bort när alla sidtyper har sin design |
| `css/webbdesign.css` | Allt som är eget för den nya designen. Klasserna börjar med `art-` |
| `js/webbdesign.js` | Video, ljudspelare, dela-knappar, bildpolygoner i Fler artiklar och bildvisningen |
| `bilder/`, `ljud/` | Bilder och ljud som sidorna använder, nedskalade till högst 1600 px. `bilder/ikoner/` är kopior ur designspråkets ikonbibliotek (`assets/graphics/filtyper/` och `symboler/`). Ändra ikonerna där och kopiera dem hit. `bilder/kunder/` är kundlogotyper kopierade ur `assets/assignments-logos/`. `bilder/case/` är bilderna till kundcasen och `bilder/personer/` porträtten av områdesansvariga, hämtade från magello.se eller bildbanken |
| `AGENTS.md` | Instruktioner för AI-agenter som arbetar med designen |
| `DECISIONS.md` | Beslut och avvikelser från designspråket |

## Se sidorna lokalt

Sidorna läser `magello.css` med en relativ sökväg, så de behöver öppnas från repots rot. Starta en enkel webbserver i roten och öppna `http://localhost:8000/webbdesign/`.

```bash
python3 -m http.server 8000
```

På GitHub Pages ligger de under `https://magello-group.github.io/design-guidelines/webbdesign/`.

## Flytta till ett eget repo

1. Kopiera mappen `webbdesign/` till det nya repot.
2. Kopiera `styleguide/css/magello.css` och `styleguide/js/magello.js` till `css/` och `js/` i det nya repot, oförändrade.
3. Byt `../../styleguide/css/magello.css` mot `../css/magello.css` och `../../styleguide/js/magello.js` mot `../js/magello.js` i `sidor/*.html`, och motsvarande i `index.html`.
4. Ta bort `webbdesign` ur `dirs` i `tools/build_site.py` och raden om mappen i `AGENTS.md` i det här repot.

När designspråket uppdateras kopieras `magello.css` och `magello.js` på nytt, oförändrade.
