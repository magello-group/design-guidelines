PAGE = dict(
    title="Claude Skill", kicker="Mallar",
    lead="Magellos design guidelines som plugin i Claude. Med det vet Claude hur Magello ser ut och låter, "
         "i presentationer, dokument, webb, bilder och text. Du installerar det direkt från GitHub, utan att ladda ned något, "
         "och det uppdateras när design guidelines uppdateras.",
    actions=[("Installera i Claude", "#claude", "primary"),
             ("För administratörer", "#admin", "secondary")],
)

REPO = "magello-group/design-guidelines"


def body(sg):
    claude = sg.block("claude", "Claude", "Installera i Claude-appen",
        "Öppna Claude-appen på datorn. Du lägger till Magellos marknadsplats en gång och installerar pluginet <strong>magello-design</strong> därifrån.",
        sg.steps("Gå till <strong>Anpassa › Plugins</strong>",
                 "Välj <strong>Lägg till › Lägg till marknadsplats</strong> och klistra in adressen nedan",
                 "Installera pluginet <strong>magello-design</strong>",
                 "Slå på <strong>Synka automatiskt</strong> för marknadsplatsen") +
        sg.sub("Adressen att klistra in") +
        sg.prompt("repo", REPO) +
        sg.use(do=["Prova med en uppgift, till exempel <em>Gör en presentation om vårt erbjudande inom Cloud, tio bilder</em>. Claude använder skillen av sig själv när uppgiften handlar om Magello"],
               note=["Finns inte <em>Synka automatiskt</em>, välj <strong>Sök efter uppdateringar</strong> på marknadsplatsen ibland",
                     "På engelska heter menyerna <em>Customize › Plugins › Add › Add marketplace</em>",
                     "Foton, kundlogotyper och PowerPoint-mallen ingår inte, de är för stora. Claude hämtar dem från sajten, eller ber dig ladda upp dem"]))

    code = sg.block("claude-code", "Claude Code", "Installera i Claude Code",
        "Är du inloggad med ditt Claude-konto följer plugins som du har installerat i Claude-appen med till Claude Code. Annars lägger du till marknadsplatsen med två kommandon.",
        sg.code(f"/plugin marketplace add {REPO}\n/plugin install magello-design@magello") +
        sg.text("Slå på automatisk uppdatering under <code>/plugin › Marketplaces › magello</code>. Skriv <code>/skills</code> för att se att skillen är laddad."),
        rose=True)

    admin = sg.block("admin", "Administratörer", "Ge pluginet till alla på Magello",
        "I Claude Team och Enterprise kan en ägare av organisationen synka pluginet från GitHub åt alla medlemmar. Då behöver ingen installera något, och alla får uppdateringarna direkt.",
        sg.spec(["Steg", "Gör så här"], [
            ["Marknadsplats", "Synkningen för organisationen kräver ett privat repo. Skapa ett privat repo, till exempel <code>magello-group/claude-marketplace</code>, med en <code>.claude-plugin/marketplace.json</code> som pekar på pluginet <code>plugins/magello-design</code> i det publika repot"],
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

    return claude + code + admin + content
