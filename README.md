# design-guidelines

Magellos formspråk, samlat i en katalog som du kan ta med och bygga vidare på i ett nytt projekt. Underlaget är gjort för att användas av **både människor och AI-agenter** som skapar grafisk kommunikation: webb, dokument, presentationer, bilder och sociala medier.

## Sajten: magello-group.github.io/design-guidelines

**Design guidelines läser du på GitHub Pages: [magello-group.github.io/design-guidelines](https://magello-group.github.io/design-guidelines/).** Där finns styleguiden med levande exempel och bruksanvisning för färg, form, typografi, komponenter, sektioner och menyer, språk och ton, mallar för Word och PowerPoint, bildbanken, ljud och video. Det här repot är källan till sajten. Sajten byggs om och publiceras varje gång något pushas till `main`.

[![Startsidan för Magellos formspråk på GitHub Pages](docs/images/sajten.png)](https://magello-group.github.io/design-guidelines/)

## Innehåll

| Sökväg | Vad |
|---|---|
| [`AGENTS.md`](AGENTS.md) | **Börja här om du är en AI-agent.** Läsordning, hårda regler, checklista, hur formspråket utvecklas (`CLAUDE.md` pekar hit) |
| [`styleguide/`](styleguide/) | Statisk styleguide. Levande exempel, "Gör / Gör inte / Tänk på", markup att kopiera |
| [`styleguide/css/magello.css`](styleguide/css/magello.css) + [`styleguide/js/magello.js`](styleguide/js/magello.js) | **Det delade biblioteket**: all CSS och JS. Kopiera oförändrade till andra webbprojekt |
| [`styleguide/videoredigering.html`](styleguide/videoredigering.html) | Videoredigering: Magellos filmformat Torsdagsfika och Vem är konsulten?, med repon och exempelfilmer |
| [`styleguide/claude-skill.html`](styleguide/claude-skill.html) | Claude Skill: design guidelines som plugin i Claude, installeras direkt från GitHub. Pluginet i `plugins/magello-design/` byggs av `tools/build_skill.py` från `skill/SKILL.md` när styleguiden byggs. Instruktionsfilmen görs av `tools/video/make_skill_video.py` |
| [`styleguide/tabeller-diagram.html`](styleguide/tabeller-diagram.html) | Tabeller och diagram: när man väljer vad, bra tabeller och diagram med pedagogik och färger |
| [`styleguide/sprak.html`](styleguide/sprak.html) | Språk och ton: personligt men professionellt, ord vi använder och ord vi aldrig använder |
| [`docs/design-language.md`](docs/design-language.md) | Designspråket i ord, utan webbdetaljer. Underlag för PowerPoint, Word, PDF, bilder |
| [`docs/design-guidelines-web.md`](docs/design-guidelines-web.md) | Webbriktlinjer: frågor, nytt projekt eller omstyling, tokens, komponenter, navigation, Strapi med Markdown |
| [`tokens/tokens.json`](tokens/tokens.json) | Färg, typografi (web, tryck, presentation), avstånd, layout, rörelse, former (polygoner) och regler som maskinläsbara värden |
| [`docs/office-mallar.md`](docs/office-mallar.md) + [`styleguide/powerpoint.html`](styleguide/powerpoint.html), [`styleguide/word.html`](styleguide/word.html) | Magellos officiella Word- och PowerPoint-mallar, med agent eller för hand: hur ett nytt dokument skapas, layouter, formatmallar och kända avvikelser |
| [`assets/templates/`](assets/templates/) | **Officiella mallar**: [`Powerpoint-mall.potx`](assets/templates/Powerpoint-mall.potx) och [`Word-mall.dotx`](assets/templates/Word-mall.dotx) och howto-dokumenten [`Powerpoint-mall-howto.pptx`](assets/templates/Powerpoint-mall-howto.pptx) och [`Word-mall-howto.docx`](assets/templates/Word-mall-howto.docx) |
| [`assets/`](assets/) | Logotyper, ikoner, svartvita foton, SVG-former (`shapes/`) |
| [Bildbanken](https://magello-group.github.io/design-guidelines/styleguide/bildbank.html) | Alla svartvita foton att titta på och ladda ned, och en översikt över bildverktygets tjänster |
| [`assets/assignments-logos/`](assets/assignments-logos/) + [Kundlogotyper](https://magello-group.github.io/design-guidelines/styleguide/kundlogotyper.html) | Logotyper för kunder där konsulterna haft uppdrag, 200 × 200 px, till CV:n. `manifest.json` kopplar kundnamn till fil |
| [`assets/linkedin-banners/`](assets/linkedin-banners/) + [LinkedIn-banners](https://magello-group.github.io/design-guidelines/styleguide/linkedin-banners.html) | Färdiga bakgrundsbilder till LinkedIn-profilen, 1584 × 396 px |
| [`assets/fonts/`](assets/fonts/) + [`styleguide/typsnitt.html`](styleguide/typsnitt.html) | Specialtypsnittet Kattux för speciella tillfällen, främst i PowerPoint: regler och installation på Mac och PC |
| [Bildverktyget](https://linkedin-profile-image.magello.se) | Profilbilder, LinkedIn-banners och -inlägg, svartvita miljöbilder och kundlogotyper för CV. Används i stället för att göra sådana bilder för hand |
| [`DECISIONS.md`](DECISIONS.md) | Beslutslogg med datum och motivering |
| [`docs/presentation-webb.md`](docs/presentation-webb.md) + [`tools/presentation/`](tools/presentation/) | Presentationer som en agent konstruerar i webbens formspråk (PowerPoint för AI-framtagning, spår B): raster, typografi, bildtyper, logotyper och ett bibliotek med exempel |
| [`styleguide/presentationer/`](styleguide/presentationer/) + [`magello-deck.css`](styleguide/css/magello-deck.css), [`magello-deck.js`](styleguide/js/magello-deck.js) | **Webbpresentationer i HTML (spår C)**: mall, exempel och talarvy som i PowerPoint. Öppnas direkt från disk, ingen server. [Exemplet](https://magello-group.github.io/design-guidelines/styleguide/presentationer/exempel/) |
| [`assets/audio/`](assets/audio/) + [Ljud](https://magello-group.github.io/design-guidelines/styleguide/ljud.html) | Magellos ljud till video: intro, ljudlogotyp och bakgrundsmusik under tal. Källkoden i [`tools/audio/`](tools/audio/) |
| [`webbdesign/`](webbdesign/) + [Ny design för magello.se](https://magello-group.github.io/design-guidelines/webbdesign/) | **Utkast till ny design för www.magello.se**, fristående från designspråket så att den kan flyttas till ett eget repo. Egen CSS, JS, bilder och beslutslogg (W-beslut). Läser bara `magello.css` och `magello.js` härifrån |
| [`tools/`](tools/) | Byggscript för styleguide, SVG-former, navigationsbilder och Pages-webbplatsen, |

## Kom igång

**Titta på styleguiden:** öppna https://magello-group.github.io/design-guidelines/.

**Starta ett nytt projekt med Magellos formspråk:**

1. Kopiera hela katalogen till det nya projektet (eller bara de delar du behöver).
2. Webb: länka `styleguide/css/magello.css` och `styleguide/js/magello.js`, och kopiera markup från styleguide-sidorna.
3. Word: utgå alltid från `assets/templates/Word-mall.dotx`. PowerPoint: välj spår. PowerPoint för manuell framtagning (spår A): använd `assets/templates/Powerpoint-mall.potx` när du själv ska kunna ändra (`docs/office-mallar.md`). PowerPoint för AI-framtagning (spår B): låt en agent konstruera presentationen i webbens formspråk (`docs/presentation-webb.md`). Eller gör en webbpresentation i HTML från `styleguide/presentationer/mall/`.
4. Profilbilder, LinkedIn-bilder och kundlogotyper: gör dem i [bildverktyget](https://linkedin-profile-image.magello.se).
5. I Claude: installera pluginet Magello design och be Claude använda skillen `magello-design` (se `styleguide/claude-skill.html`). I andra agenter: be agenten läsa `AGENTS.md` först. Den vet vilken fil som gäller för vilket uppdrag.

## Claude-plugin

Design guidelines finns som plugin i Magellos gemensamma marknadsplats, [magello-group/magello-marketplace](https://github.com/magello-group/magello-marketplace). Installera det i Claude-appen under **Plugins › Add › Add marketplace** med adressen `magello-group/magello-marketplace`, eller i Claude Code:

```
/plugin marketplace add magello-group/magello-marketplace
/plugin install magello-design@magello
```

Se [`styleguide/claude-skill.html`](styleguide/claude-skill.html).

## Uppdatera sajten

Sajten byggs och underhålls bara med [Claude Code](https://claude.com/claude-code). Ingen skriver HTML eller kör byggscript för hand.

1. Öppna repot i Claude Code.
2. Be om ändringen med egna ord, till exempel *Lägg till kundlogotypen för Bolagsverket* eller *Lägg till ordet uppdrag på sidan Språk och ton*.
3. Granska resultatet. Claude Code bygger om sidorna och kan visa dem i en förhandsvisning.
4. Pusha till `main`. GitHub Pages bygger och publicerar sajten.

Claude Code läser `CLAUDE.md` och `AGENTS.md` och vet var allt ligger. Tabellen visar var källorna finns, om du vill veta.

| Vad som ändras | Var |
|---|---|
| Styleguidens sidor | `tools/pages/<sida>.py` (header, sidospår, mobilmeny och footer i `tools/build_styleguide.py`) |
| Färger, typografi, avstånd, former | `tokens/tokens.json` |
| CSS och JS | `styleguide/css/magello.css`, `styleguide/js/magello.js` |
| Office-mallar | `assets/templates/` (originalen). Skriv en rad i `DECISIONS.md` |

Vid varje push till `main` kör [`.github/workflows/pages.yml`](.github/workflows/pages.yml) scripten i `tools/`, som genererar former, Tailwind-tema och styleguide-sidor, och publicerar webbplatsen på https://magello-group.github.io/design-guidelines/. Den kan också köras under Actions (*Run workflow*). Första gången måste *Settings → Pages → Source* i repot vara satt till **GitHub Actions**.

## Utveckla formspråket

Följ avsnitt 6 i [`AGENTS.md`](AGENTS.md): härled från principerna, lägg nya komponenter som modifier, uppdatera tokens, CSS, styleguide, docs och beslutsloggen i den ordningen, och fråga innan du ändrar en hård regel.
