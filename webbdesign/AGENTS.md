# Instruktioner för AI-agenter — ny design för magello.se

Den här mappen är ett utkast till en ny design för www.magello.se. Använd den bara när uppdraget gäller den nya webbplatsen. För allt annat gäller designspråket i repots rot (`../AGENTS.md`).

## Läs i den här ordningen

1. `../AGENTS.md` och filerna den pekar på för webb. Designspråkets regler gäller här också, utom där `DECISIONS.md` i den här mappen säger något annat.
2. `DECISIONS.md` i den här mappen: vad den nya designen gör annorlunda.
3. `sidor/artikel.html` med `css/webbdesign.css` och `js/webbdesign.js`: facit för hur sidorna ser ut.

## Arbetssätt

- **Ändra aldrig `magello.css` eller `magello.js`** härifrån. Det som är eget för den nya designen läggs i `css/webbdesign.css` och `js/webbdesign.js`. Behöver grunden ändras, gör det i designspråket och lägg ett D-beslut i `../DECISIONS.md`.
- **Håll mappen fristående.** Bilder, ljud och annat som sidorna använder kopieras in i `bilder/` och `ljud/`. Länka inte till `../assets/`. Det enda som får hämtas utanför mappen är `../styleguide/css/magello.css` och `../styleguide/js/magello.js`.
- **Bygg med designspråkets tokens** (`--mg-*`). Hitta inte på egna färger eller avstånd.
- **Nya klasser** för artikelsidan börjar med `art-`. Får designen fler sidtyper, ge dem ett eget prefix och skriv det i README.md.
- **Nya avvikelser** från designspråket får ett W-beslut i `DECISIONS.md` med datum och motivering.
- **JavaScript** letar upp sina egna element och gör ingenting om de saknas, så att samma fil fungerar på alla sidor.
- **Testa** i 375, 768, 1280 och 1842 px, med tangentbord och med `prefers-reduced-motion`.
