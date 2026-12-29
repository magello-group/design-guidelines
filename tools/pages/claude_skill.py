PAGE = dict(
    title="Claude Skill", kicker="Mallar",
    lead="Magellos design guidelines som plugin i Claude. Med det vet Claude hur Magello ser ut och låter, "
         "i presentationer, dokument, webb, bilder och text. Du installerar det direkt från GitHub, utan att ladda ned något, "
         "och det uppdateras när design guidelines uppdateras.",
    actions=[("Installera i Claude", "#claude", "primary"),
             ("Se filmen", "#film", "secondary")],
)

REPO = "magello-group/magello-marketplace"
VIDEO = "../assets/video/"


def body(sg):
    film = sg.block("film", "Instruktionsfilm", "Så installerar du pluginet",
        "Filmen visar installationen i Claude med skärmdumpar. Den är en dryg minut, utan berättarröst.",
        f'<figure class="sg-video"><video controls preload="metadata" playsinline poster="{VIDEO}claude-skill-poster.png">'
        f'<source src="{VIDEO}claude-skill.mp4" type="video/mp4">'
        f'Din webbläsare kan inte visa filmen. <a href="{VIDEO}claude-skill.mp4">Ladda ned den</a>.</video></figure>')

    claude = sg.block("claude", "Claude", "Installera i Claude-appen",
        "Fungerar i Claude-appen och på claude.ai. Du lägger till Magellos marknadsplats en gång och installerar pluginet <strong>Magello design</strong> därifrån.",
        sg.steps("Öppna <strong>Plugins</strong> i sidomenyn. Välj <strong>Add › Add marketplace</strong>",
                 "Klistra in adressen nedan och klicka på <strong>Sync</strong>",
                 "Håll muspekaren över <strong>Magello design</strong> och klicka på <strong>+</strong>",
                 "Prova med <strong>Try in chat</strong>, eller be Claude göra något för Magello") +
        sg.sub("Adressen att klistra in") +
        sg.prompt("repo", REPO) +
        sg.use(do=["Prova med en uppgift, till exempel <em>Gör en presentation om vårt erbjudande inom Cloud, tio bilder</em>. Claude använder skillen av sig själv när uppgiften handlar om Magello"],
               note=["Uppdateringar hämtar du med <strong>Check for updates</strong> i marknadsplatsens meny. <em>Sync automatically</em> kräver att Claudes GitHub-app har åtkomst till repot, så hoppa över <em>Grant access</em>",
                     "Har du tidigare lagt till <code>magello-group/design-guidelines</code>, ta bort den marknadsplatsen först och installera sedan om pluginet härifrån",
                     "Foton, kundlogotyper och PowerPoint-mallen ingår inte, de är för stora. Claude hämtar dem från sajten, eller ber dig ladda upp dem"]))

    code = sg.block("claude-code", "Claude Code", "Installera i Claude Code",
        "Är du inloggad med ditt Claude-konto följer plugins som du har installerat i Claude-appen med till Claude Code. Annars lägger du till marknadsplatsen med två kommandon.",
        sg.code(f"/plugin marketplace add {REPO}\n/plugin install magello-design@magello") +
        sg.text("Slå på automatisk uppdatering under <code>/plugin › Marketplaces › magello</code>. Skriv <code>/skills</code> för att se att skillen är laddad."),
        rose=True)

    admin = sg.block("admin", "Administratörer", "Ge pluginet till alla på Magello",
        "I Claude Team och Enterprise kan en ägare av organisationen synka pluginet från GitHub åt alla medlemmar. Då behöver ingen installera något, och alla får uppdateringarna direkt.",
        sg.spec(["Steg", "Gör så här"], [
            ["Marknadsplats", "Synkningen för organisationen kräver ett privat repo. Den gemensamma marknadsplatsen <code>magello-group/magello-marketplace</code> är publik. Skapa ett privat repo med en kopia av dess <code>.claude-plugin/marketplace.json</code>"],
            ["Synka", "<strong>Organisationens inställningar › Plugins › Lägg till › Synka från GitHub</strong>. Installera Claudes GitHub-app på repot och slå på <strong>Synka automatiskt</strong>"],
            ["Åtkomst", "Välj <strong>Installerat som standard</strong>, så får alla medlemmar pluginet"],
            ["Filer och nätverk", "Se till att kodkörning och filskapande är påslaget, och tillåt domänen <code>magello-group.github.io</code> så att Claude kan hämta foton och PowerPoint-mallen"],
        ]))

    content = sg.block("innehall", "Innehåll", "Vad pluginet innehåller",
        "Pluginet ligger i <code>plugins/magello-design/</code> i repot och har en skill, <code>magello-design</code>. Det byggs om varje gång styleguiden byggs, så det som ligger på GitHub är alltid lika aktuellt som sajten.",
        sg.spec(["Del", "Innehåll"], [
            ["<code>SKILL.md</code>", "Säger åt Claude när skillen ska användas och att börja med <code>AGENTS.md</code>"],
            ["<code>AGENTS.md</code> och <code>docs/</code>", "Regler, arbetssätt, frågor att ställa och checklistor"],
            ["<code>tokens/</code>", "Färger, typografi, avstånd, former och regler i maskinläsbar form"],
            ["<code>styleguide/</code>", "Alla sidor i styleguiden, <code>magello.css</code>, <code>magello.js</code> och mallen för webbpresentationer"],
            ["<code>assets/</code>", "Logotyper, ikoner, former, Word-mallen och typsnittet Kattux"],
        ]) +
        sg.use(dont=["Ändra i <code>plugins/</code> för hand. Mappen byggs av <code>tools/build_skill.py</code> från <code>skill/SKILL.md</code> och resten av repot"]))

    return film + claude + code + admin + content
