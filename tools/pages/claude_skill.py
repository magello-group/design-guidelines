PAGE = dict(
    title="Claude Skill", kicker="Mallar",
    lead="Magellos design guidelines som en skill för Claude. Med skillen vet Claude hur Magello ser ut och låter, "
         "i presentationer, dokument, webb, bilder och text. Ladda ned den en gång, så använder Claude den av sig själv.",
    actions=[("Ladda ned skillen", "../skill/magello-design.zip", "primary"),
             ("Se filmen", "#film", "secondary")],
)

VIDEO = "../assets/video/"


def body(sg):
    film = sg.block("film", "Instruktionsfilm", "Så installerar du skillen",
        "Filmen visar hur du laddar ned skillen, installerar den i Claude-appen och provar den. Den är en dryg minut, utan berättarröst.",
        f'<figure class="sg-video"><video controls preload="metadata" playsinline poster="{VIDEO}claude-skill-poster.png">'
        f'<source src="{VIDEO}claude-skill.mp4" type="video/mp4">'
        f'Din webbläsare kan inte visa filmen. <a href="{VIDEO}claude-skill.mp4">Ladda ned den</a>.</video></figure>')

    claude = sg.block("claude", "Claude", "Installera i Claude-appen",
        "Fungerar i alla Claude-planer. Skillen behöver att Claude får skapa filer.",
        sg.steps("Ladda ned <strong>magello-design.zip</strong> med knappen överst. Packa inte upp den",
                 "Öppna Claude-appen på datorn. Gå till <strong>Inställningar › Funktioner</strong> och slå på <strong>Kodkörning och filskapande</strong> (heter ibland <em>Skapa och redigera filer</em>)",
                 "Gå till <strong>Skills</strong>, under <em>Anpassa</em> eller <em>Plugins</em>, välj <strong>Ladda upp</strong> och välj zip-filen",
                 "Slå på skillen i listan och be Claude göra något för Magello") +
        sg.use(do=["Prova med en uppgift, till exempel <em>Gör en presentation om vårt erbjudande inom Cloud, tio bilder</em>",
                   "Ladda ned en ny skill när designspråket uppdateras och ersätt den gamla"],
               note=["Menyernas namn skiljer sig lite mellan versioner av Claude och mellan svenska och engelska. På engelska heter de <em>Settings › Capabilities</em> och <em>Skills › Upload skill</em>",
                     "Foton, kundlogotyper och PowerPoint-mallen är för stora för skillen. Claude hämtar dem från sajten, eller ber dig ladda upp dem"]))

    code = sg.block("claude-code", "Claude Code", "Installera i Claude Code",
        "Packa upp zip-filen i mappen för dina skills. Då finns skillen i alla dina projekt.",
        sg.code("mkdir -p ~/.claude/skills\ncd ~/.claude/skills\nunzip ~/Downloads/magello-design.zip") +
        sg.text("Skillen hamnar i <code>~/.claude/skills/magello-design/</code>. Skriv <code>/skills</code> i Claude Code för att se att den är laddad. "
                "Vill du dela den i ett projekt i stället, packa upp den i projektets <code>.claude/skills/</code>.") +
        sg.use(note=["Ersätt hela mappen när du uppdaterar, så att gamla filer inte blir kvar"]), rose=True)

    admin = sg.block("admin", "Administratörer", "Ge skillen till alla på Magello",
        "I Claude Team och Enterprise kan en ägare av organisationen lägga in skillen åt alla medlemmar, så att ingen behöver installera den själv.",
        sg.spec(["Var", "Gör så här"], [
            ["Organisationens inställningar", "Ladda upp <strong>magello-design.zip</strong> under skills för organisationen. Skillen blir påslagen för alla medlemmar"],
            ["Kodkörning", "Se till att kodkörning och filskapande är påslaget för organisationen"],
            ["Nätverk", "Tillåt domänen <code>magello-group.github.io</code>, så att Claude kan hämta foton och PowerPoint-mallen"],
        ]))

    content = sg.block("innehall", "Innehåll", "Vad skillen innehåller",
        "Skillen byggs om varje gång design guidelines uppdateras, så den är alltid lika aktuell som sajten.",
        sg.spec(["Del", "Innehåll"], [
            ["<code>SKILL.md</code>", "Säger åt Claude när skillen ska användas och att börja med <code>AGENTS.md</code>"],
            ["<code>AGENTS.md</code> och <code>docs/</code>", "Regler, arbetssätt, frågor att ställa och checklistor"],
            ["<code>tokens/</code>", "Färger, typografi, avstånd, former och regler i maskinläsbar form"],
            ["<code>styleguide/</code>", "Alla sidor i styleguiden, <code>magello.css</code>, <code>magello.js</code> och mallen för webbpresentationer"],
            ["<code>assets/</code>", "Logotyper, ikoner, former, Word-mallen och typsnittet Kattux"],
            ["<code>VERSION</code>", "Datum och commit som skillen byggdes från"],
        ]) +
        sg.use(dont=["Ändra i skillen på egen hand. Ändringar görs i design guidelines, så att alla får dem"]))

    return film + claude + code + admin + content
