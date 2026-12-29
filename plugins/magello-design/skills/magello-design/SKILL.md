---
name: magello-design
description: Magellos designspråk, formspråk och språk och ton. Använd skillen när du skapar eller ändrar något som ska se ut eller låta som Magello, till exempel en webbsida, en presentation i PowerPoint eller HTML, ett Word-dokument, en PDF, en bild till LinkedIn, ett diagram, en tabell eller en text.
---

# Magellos designspråk

Den här skillen är Magellos design guidelines, packade för Claude. Den innehåller reglerna, färgerna, typsnitten, formerna, CSS:en, mallen för Word och språkreglerna. Allt i skillen kommer från https://magello-group.github.io/design-guidelines/.

## Gör så här

1. **Läs `AGENTS.md` ordagrant, i sin helhet.** Den är ingången och säger vilka filer du ska läsa för varje uppdrag, vilka frågor du ska ställa och vilka regler som aldrig får brytas. Följ den.
2. Alla sökvägar i `AGENTS.md` och i filerna den pekar på är relativa till den här skillens mapp. `docs/design-language.md` ligger alltså i `docs/` bredvid den här filen.
3. **Filer som inte finns i skillen** finns på `https://magello-group.github.io/design-guidelines/<sökväg>`, med samma sökväg. Det gäller foton (`assets/images/black-and-white/`, se `styleguide/bildbank.html`), kundlogotyper (`assets/assignments-logos/`), LinkedIn-banners, ljud och PowerPoint-mallen (`assets/templates/Powerpoint-mall.potx`), som är för stora för skillen. Har du nätverksåtkomst, hämta filen därifrån. Annars, be användaren ladda ned filen från sajten och ladda upp den i samtalet. Hitta aldrig på en ersättning.
4. Skriv på svenska om inte användaren ber om något annat, och följ `styleguide/sprak.html`.

## Vad som finns i skillen

| Mapp eller fil | Innehåll |
|---|---|
| `AGENTS.md` | Ingången: läsordning, arbetssätt, hårda regler och checklista |
| `docs/` | Designspråket i ord, webbriktlinjerna, Office-mallarna och presentationer |
| `tokens/` | `tokens.json` med färger, typografi, avstånd, former och regler, och Tailwind-temat |
| `styleguide/` | Styleguidens sidor (facit), `css/magello.css`, `js/magello.js` och mallen för webbpresentationer |
| `assets/` | Logotyper, ikoner och grafik, formerna som SVG, Word-mallen och typsnittet Kattux |
| `tools/presentation/` | Biblioteket för PowerPoint med AI (spår B) |
| `DECISIONS.md` | Alla beslut om formspråket, med motivering |

## Uppdateringar

Skillen installeras som pluginet `magello-design` från marknadsplatsen `magello-group/magello-marketplace`, hämtas ur GitHub-repot `magello-group/design-guidelines` och uppdateras därifrån när design guidelines uppdateras. Verkar något föråldrat, be användaren söka efter uppdateringar för pluginet i Claude, eller jämför med https://magello-group.github.io/design-guidelines/.
