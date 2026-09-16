"""25 exam-stable facts × 4 stems = 100 questions for sustainability."""

FACTS = [
    {
        "correct": ("Bærekraft handler om miljø, økonomi og samfunn over tid", "Sustainability is about environment, economy and society over time"),
        "wrongs": [
            ("Bærekraft handler bare om å bruke mest mulig olje raskt", "Sustainability is only about using as much oil as possible quickly"),
            ("Bærekraft betyr å ignorere kommende generasjoner", "Sustainability means ignoring future generations"),
            ("Bærekraft er bare et annet ord for å kaste mer søppel", "Sustainability is only another word for throwing more rubbish"),
        ],
        "exp": (
            "Bærekraftig utvikling dekker miljø, økonomi og sosiale forhold, slik at også framtiden får muligheter.",
            "Sustainable development covers environment, economy and social conditions, so that the future also has opportunities.",
        ),
        "stems": [
            ("Hva innebærer bærekraft på et overordnet nivå?", "What does sustainability involve at a high level?"),
            ("Hvilken påstand om bærekraftig utvikling er riktig?", "Which statement about sustainable development is correct?"),
            ("Hvorfor er det for snevert å tenke bare på penger her og nå?", "Why is it too narrow to think only about money here and now?"),
            ("Hvilke tre områder inngår ofte i bærekraft?", "Which three areas often form part of sustainability?"),
        ],
    },
    {
        "correct": ("Klimaendringer er en stor miljøutfordring", "Climate change is a major environmental challenge"),
        "wrongs": [
            ("Klimaet kan ikke påvirkes av menneskelig aktivitet i det hele tatt ifølge all politikk", "The climate cannot be affected by human activity at all according to all policy"),
            ("Klimaendringer er bare et problem på månen", "Climate change is only a problem on the moon"),
            ("Norge har forbud mot å snakke om klima", "Norway has a ban on talking about climate"),
        ],
        "exp": (
            "Klimaendringer påvirker natur, vær og samfunn. Kutt i klimagassutslipp er et hovedtema internasjonalt og nasjonalt.",
            "Climate change affects nature, weather and society. Cuts in greenhouse-gas emissions are a main theme internationally and nationally.",
        ),
        "stems": [
            ("Hva er sant om klimaendringer som samfunnstema?", "What is true about climate change as a societal theme?"),
            ("Hvilken påstand om klima er riktig?", "Which statement about climate is correct?"),
            ("Hvorfor er klima en del av bærekraft, ikke bare værprat?", "Why is climate part of sustainability, not only weather talk?"),
            ("Hvilken miljøutfordring knyttes til utslipp av klimagasser?", "Which environmental challenge is linked to greenhouse-gas emissions?"),
        ],
    },
    {
        "correct": ("Å kutte utslipp er et sentralt klimatema, uten at du trenger å pugge konkrete prosentmål", "Cutting emissions is a central climate theme, without you needing to memorise specific percentage targets"),
        "wrongs": [
            ("Utslipp skal økes mest mulig som nasjonalt mål", "Emissions should be increased as much as possible as a national goal"),
            ("Eksamen krever at du husker alle årstall og prosent for utslippsmål", "The exam requires you to remember all years and percentages for emission targets"),
            ("Klima har ingenting med utslipp å gjøre", "Climate has nothing to do with emissions"),
        ],
        "exp": (
            "Retningen er å redusere utslipp over tid. Eksakte nasjonale prosentmål og årstall endres og er ikke det du skal memorere her.",
            "The direction is to reduce emissions over time. Exact national percentage targets and years change and are not what you should memorise here.",
        ),
        "stems": [
            ("Hva er et hovedtema i klimapolitikken uten å sitere prosentmål?", "What is a main theme in climate policy without quoting percentage targets?"),
            ("Hvilken påstand om utslippskutt er riktig?", "Which statement about emission cuts is correct?"),
            ("Du husker ikke et nasjonalt prosentmål. Hva er likevel prinsippet?", "You do not remember a national percentage target. What is the principle nevertheless?"),
            ("Hvorfor er retningen «lavere utslipp» mer stabil enn enkeltprosentene?", "Why is the direction “lower emissions” more stable than the exact percentages?"),
        ],
    },
    {
        "correct": ("Mye av norsk elektrisitet kommer fra vannkraft", "Much of Norway's electricity comes from hydropower"),
        "wrongs": [
            ("Norge har ingen fornybar elektrisitet", "Norway has no renewable electricity"),
            ("All strøm i Norge kommer bare fra kullkraftverk i innlandet", "All electricity in Norway comes only from inland coal plants"),
            ("Vannkraft er forbudt i Norge", "Hydropower is forbidden in Norway"),
        ],
        "exp": (
            "Vannkraft er en stor del av norsk strømproduksjon. Det betyr ikke at Norge er uten fossil energi.",
            "Hydropower is a large part of Norwegian electricity production. That does not mean Norway is without fossil energy.",
        ),
        "stems": [
            ("Hvor kommer mye av elektrisiteten i Norge fra?", "Where does much of the electricity in Norway come from?"),
            ("Hvilken påstand om vannkraft er riktig?", "Which statement about hydropower is correct?"),
            ("Hvorfor nevnes vannkraft når norsk energiomtale kommer opp?", "Why is hydropower mentioned when Norwegian energy comes up?"),
            ("Hvilken fornybar kilde er særlig viktig for norsk strøm?", "Which renewable source is especially important for Norwegian electricity?"),
        ],
    },
    {
        "correct": ("Norge produserer også olje og gass", "Norway also produces oil and gas"),
        "wrongs": [
            ("Norge har aldri hatt olje- og gassvirksomhet", "Norway has never had oil and gas activity"),
            ("Olje og gass er forbudt å nevne i samfunnskunnskap", "Oil and gas are forbidden to mention in civic education"),
            ("All norsk energi kommer bare fra solceller i Sahara", "All Norwegian energy comes only from solar cells in the Sahara"),
        ],
        "exp": (
            "Norge er både en vannkraftnasjon og en olje- og gassnasjon. Begge deler preger økonomi og klimadebatt.",
            "Norway is both a hydropower nation and an oil-and-gas nation. Both shape the economy and the climate debate.",
        ),
        "stems": [
            ("Hva er sant om olje og gass i Norge?", "What is true about oil and gas in Norway?"),
            ("Hvilken påstand om norsk energiprofil er riktig?", "Which statement about Norway's energy profile is correct?"),
            ("Er Norge bare vannkraft, uten fossil energi?", "Is Norway only hydropower, without fossil energy?"),
            ("Hvorfor er olje og gass en del av bildet sammen med vannkraft?", "Why are oil and gas part of the picture together with hydropower?"),
        ],
    },
    {
        "correct": ("Forbruket ditt påvirker miljø og ressurser", "Your consumption affects the environment and resources"),
        "wrongs": [
            ("Privat forbruk har null betydning for bærekraft", "Private consumption has zero significance for sustainability"),
            ("Bare staten kan påvirke miljøet, aldri innbyggere", "Only the state can affect the environment, never residents"),
            ("Å kjøpe mest mulig nytt er alltid mest bærekraftig", "Buying as much new as possible is always most sustainable"),
        ],
        "exp": (
            "Hva vi kjøper, bruker og kaster, påvirker utslipp, avfall og natur. Innbyggere har et medansvar.",
            "What we buy, use and throw away affects emissions, waste and nature. Residents share responsibility.",
        ),
        "stems": [
            ("Hvordan kan innbyggere påvirke bærekraft gjennom hverdagen?", "How can residents affect sustainability through everyday life?"),
            ("Hvilken påstand om forbruk er riktig?", "Which statement about consumption is correct?"),
            ("Du velger mellom å reparere og å kaste. Hva har betydning?", "You choose between repairing and throwing away. What matters?"),
            ("Hvorfor er forbruk mer enn bare privat smak?", "Why is consumption more than just private taste?"),
        ],
    },
    {
        "correct": ("Å redusere avfall er en del av bærekraftig praksis", "Reducing waste is part of sustainable practice"),
        "wrongs": [
            ("Mest mulig søppel er et nasjonalt mål", "As much rubbish as possible is a national goal"),
            ("Avfall har ingen miljøeffekt", "Waste has no environmental effect"),
            ("Det er forbudt å sortere søppel i Norge", "It is forbidden to sort rubbish in Norway"),
        ],
        "exp": (
            "Mindre avfall og bedre håndtering sparer ressurser og reduserer forurensning.",
            "Less waste and better handling save resources and reduce pollution.",
        ),
        "stems": [
            ("Hva er sant om avfall og bærekraft?", "What is true about waste and sustainability?"),
            ("Hvilken påstand om å redusere søppel er riktig?", "Which statement about reducing rubbish is correct?"),
            ("Hvorfor er «bruk og kast» et miljøproblem?", "Why is “use and throw away” an environmental problem?"),
            ("Hvilket prinsipp gjelder før gjenvinning: å unngå unødig avfall?", "Which principle applies before recycling: avoiding unnecessary waste?"),
        ],
    },
    {
        "correct": ("Du kan påvirke gjennom politisk deltakelse, ikke bare gjennom kjøp", "You can influence through political participation, not only through purchases"),
        "wrongs": [
            ("Valg og debatt er irrelevante for klima og miljø", "Elections and debate are irrelevant to climate and the environment"),
            ("Bare bedrifter kan ha meninger om bærekraft", "Only companies may have opinions on sustainability"),
            ("Det er forbudt å stemme på saker som gjelder natur", "It is forbidden to vote on matters that concern nature"),
        ],
        "exp": (
            "Lover, skatter og offentlige investeringer formes politisk. Innbyggere påvirker via valg, organisasjoner og ytring.",
            "Laws, taxes and public investment are shaped politically. Residents influence via elections, organisations and expression.",
        ),
        "stems": [
            ("Hvordan kan innbyggere påvirke bærekraft utover eget forbruk?", "How can residents influence sustainability beyond their own consumption?"),
            ("Hvilken påstand om politisk deltakelse og miljø er riktig?", "Which statement about political participation and the environment is correct?"),
            ("Hvorfor er valg relevante for klima- og naturpolitikk?", "Why are elections relevant to climate and nature policy?"),
            ("Hva kan du gjøre hvis du vil at samfunnet skal kutte utslipp mer?", "What can you do if you want society to cut emissions more?"),
        ],
    },
    {
        "correct": ("FNs bærekraftsmål er en internasjonal referanse for bærekraftig utvikling", "The UN Sustainable Development Goals are an international reference for sustainable development"),
        "wrongs": [
            ("FNs bærekraftsmål er Norges grunnlov", "The UN SDGs are Norway's constitution"),
            ("Det finnes ingen internasjonale mål for bærekraft", "There are no international goals for sustainability"),
            ("FN forbyr land å arbeide med fattigdom og klima", "The UN forbids countries from working on poverty and climate"),
        ],
        "exp": (
            "Bærekraftsmålene (SDG) er et felles internasjonalt rammeverk. De dekker mer enn bare klima.",
            "The Sustainable Development Goals (SDGs) are a shared international framework. They cover more than climate alone.",
        ),
        "stems": [
            ("Hva er FNs bærekraftsmål?", "What are the UN Sustainable Development Goals?"),
            ("Hvilken påstand om SDG-ene er riktig?", "Which statement about the SDGs is correct?"),
            ("Hvorfor vises FNs mål når bærekraft forklares internasjonalt?", "Why are the UN goals shown when sustainability is explained internationally?"),
            ("Er bærekraft bare nasjonal, uten internasjonal referanse?", "Is sustainability only national, without an international reference?"),
        ],
    },
    {
        "correct": ("Kildesortering og gjenvinning er vanlig praksis for å bruke ressurser om igjen", "Waste sorting and recycling are common practice for using resources again"),
        "wrongs": [
            ("Alt avfall skal blandes og dumpes i elver", "All waste should be mixed and dumped in rivers"),
            ("Gjenvinning er forbudt i kommunene", "Recycling is forbidden in the municipalities"),
            ("Glass og matavfall må alltid i samme pose", "Glass and food waste must always go in the same bag"),
        ],
        "exp": (
            "Kommunene har systemer for sortering. Riktig sortering gjør gjenvinning mulig og reduserer sløsing.",
            "Municipalities have systems for sorting. Correct sorting makes recycling possible and reduces waste.",
        ),
        "stems": [
            ("Hvorfor kildesorteres avfall?", "Why is waste source-separated?"),
            ("Hvilken påstand om gjenvinning er riktig?", "Which statement about recycling is correct?"),
            ("Du har matavfall, papp og glass. Hva er prinsippet?", "You have food waste, cardboard and glass. What is the principle?"),
            ("Hva gjør kildesortering mulig i praksis?", "What does source separation make possible in practice?"),
        ],
    },
    {
        "correct": ("Naturen skal vernes; friluftsliv har plikter, ikke bare rettigheter", "Nature should be protected; outdoor life has duties, not only rights"),
        "wrongs": [
            ("Du kan fritt ødelegge vegetasjon i nasjonalparker", "You may freely destroy vegetation in national parks"),
            ("Friluftsliv gir rett til å forsøple fritt", "Outdoor life gives a right to litter freely"),
            ("Naturvern er forbudt i Norge", "Nature protection is forbidden in Norway"),
        ],
        "exp": (
            "Allemannsrett og friluftsliv forutsetter at du ikke skader naturen. Vernede områder har egne regler.",
            "The right of public access and outdoor life presuppose that you do not harm nature. Protected areas have their own rules.",
        ),
        "stems": [
            ("Hva gjelder for naturvern og friluftsliv?", "What applies to nature protection and outdoor life?"),
            ("Hvilken påstand om å ferdes i naturen er riktig?", "Which statement about travelling in nature is correct?"),
            ("Du går tur i skogen. Hva har du plikt til overfor naturen?", "You hike in the forest. What duty do you have towards nature?"),
            ("Hvorfor er vern mer enn et forbud mot å gå tur?", "Why is protection more than a ban on hiking?"),
        ],
    },
    {
        "correct": ("Biologisk mangfold er viktig for sunne økosystemer", "Biodiversity is important for healthy ecosystems"),
        "wrongs": [
            ("Jo færre arter, desto bedre for naturen alltid", "The fewer species, the better for nature always"),
            ("Arter har ingen betydning for økosystemer", "Species have no significance for ecosystems"),
            ("Norge har forbud mot å verne arter", "Norway has a ban on protecting species"),
        ],
        "exp": (
            "Mange arter og leveområder gjør naturen mer robust. Tap av mangfold er et miljøproblem.",
            "Many species and habitats make nature more robust. Loss of diversity is an environmental problem.",
        ),
        "stems": [
            ("Hvorfor er biologisk mangfold et bærekrafttema?", "Why is biodiversity a sustainability theme?"),
            ("Hvilken påstand om arter og økosystemer er riktig?", "Which statement about species and ecosystems is correct?"),
            ("Hva skjer når leveområder ødelegges?", "What happens when habitats are destroyed?"),
            ("Hvorfor vernes ikke bare enkelttrær, men også mangfoldet?", "Why is not only a single tree protected, but also diversity?"),
        ],
    },
    {
        "correct": ("Bærekraft handler også om kommende generasjoners muligheter", "Sustainability is also about future generations' opportunities"),
        "wrongs": [
            ("Framtiden teller ikke i bærekraftig utvikling", "The future does not count in sustainable development"),
            ("Bare dagens forbrukere har rett til ressurser", "Only today's consumers have a right to resources"),
            ("Barn og barnebarn er utenfor all miljøtenkning", "Children and grandchildren are outside all environmental thinking"),
        ],
        "exp": (
            "Å bruke opp ressurser og ødelegge klimaet i dag rammer dem som kommer etter oss.",
            "Using up resources and damaging the climate today affects those who come after us.",
        ),
        "stems": [
            ("Hvem skal også tas hensyn til i bærekraftig utvikling?", "Who should also be considered in sustainable development?"),
            ("Hvilken påstand om framtidige generasjoner er riktig?", "Which statement about future generations is correct?"),
            ("Hvorfor er kortsiktig rovdrift et problem for barna våre?", "Why is short-term overuse a problem for our children?"),
            ("Hva betyr det at utviklingen skal kunne fortsette over tid?", "What does it mean that development should be able to continue over time?"),
        ],
    },
    {
        "correct": ("Å spare energi hjemme reduserer unødig ressursbruk", "Saving energy at home reduces unnecessary use of resources"),
        "wrongs": [
            ("Å sløse med strøm er et klimamål", "Wasting electricity is a climate goal"),
            ("Husholdninger kan ikke påvirke energibruk", "Households cannot affect energy use"),
            ("Det er forbudt å slå av lys som ikke brukes", "It is forbidden to switch off lights that are not in use"),
        ],
        "exp": (
            "Energieffektivitet og bevisst bruk av strøm og varme er en praktisk del av bærekraft i hverdagen.",
            "Energy efficiency and mindful use of electricity and heat are a practical part of sustainability in everyday life.",
        ),
        "stems": [
            ("Hva kan du gjøre hjemme for mer bærekraftig energibruk?", "What can you do at home for more sustainable energy use?"),
            ("Hvilken påstand om energisparing er riktig?", "Which statement about saving energy is correct?"),
            ("Lys og varme står på i tomme rom. Hva er et bærekraftig prinsipp?", "Lights and heating are on in empty rooms. What is a sustainable principle?"),
            ("Hvorfor er strømbruk i husholdningen et miljøtema?", "Why is household electricity use an environmental theme?"),
        ],
    },
    {
        "correct": ("Forsøpling og forurensning av natur og vann er uakseptabelt", "Littering and polluting nature and water is unacceptable"),
        "wrongs": [
            ("Elver er offisielle søppeldynger", "Rivers are official rubbish dumps"),
            ("Det er en rett å tømme kjemikalier i bekken", "It is a right to pour chemicals into the stream"),
            ("Forsøpling er påbudt i nasjonalparker", "Littering is required in national parks"),
        ],
        "exp": (
            "Rent vann og ren natur er fellesgoder. Forurensning rammer mennesker, dyr og framtidig bruk.",
            "Clean water and clean nature are shared goods. Pollution affects people, animals and future use.",
        ),
        "stems": [
            ("Hva gjelder for forsøpling og forurensning?", "What applies to littering and pollution?"),
            ("Hvilken påstand om rent vann og natur er riktig?", "Which statement about clean water and nature is correct?"),
            ("Du ser noen tømme søppel i skogen. Hva er i strid med bærekraft?", "You see someone dumping rubbish in the forest. What conflicts with sustainability?"),
            ("Hvorfor er vannforurensning et samfunnsproblem?", "Why is water pollution a societal problem?"),
        ],
    },
    {
        "correct": ("Klima krever internasjonalt samarbeid, ikke bare nasjonale tiltak", "Climate requires international cooperation, not only national measures"),
        "wrongs": [
            ("Klimaet stopper ved landegrensen og trenger ingen avtaler", "The climate stops at the national border and needs no agreements"),
            ("FN og internasjonalt arbeid er irrelevant for klima", "The UN and international work are irrelevant to climate"),
            ("Bare ett land kan løse klimaendringene alene uten andre", "Only one country can solve climate change alone without others"),
        ],
        "exp": (
            "Klimagasser krysser grenser. Derfor samarbeider stater, blant annet i FN-systemet.",
            "Greenhouse gases cross borders. That is why states cooperate, including in the UN system.",
        ),
        "stems": [
            ("Hvorfor er klima også et internasjonalt spørsmål?", "Why is climate also an international issue?"),
            ("Hvilken påstand om klimasamarbeid er riktig?", "Which statement about climate cooperation is correct?"),
            ("Kan Norge alene fjerne hele verdens klimaproblem?", "Can Norway alone remove the world's entire climate problem?"),
            ("Hvorfor nevnes internasjonale avtaler når klima forklares?", "Why are international agreements mentioned when climate is explained?"),
        ],
    },
    {
        "correct": ("Gjenbruk og reparasjon sparer ressurser", "Reuse and repair save resources"),
        "wrongs": [
            ("Å kaste alt etter én gangs bruk er alltid best", "Throwing everything away after one use is always best"),
            ("Reparasjon er forbudt for privatpersoner", "Repair is forbidden for private individuals"),
            ("Gjenbruk øker alltid utslipp mer enn nyproduksjon", "Reuse always increases emissions more than new production"),
        ],
        "exp": (
            "Sirkulær tenkning betyr å bruke ting lenger og gi dem nytt liv, i stedet for å hente nye råvarer unødvendig.",
            "Circular thinking means using things longer and giving them new life, instead of extracting new raw materials unnecessarily.",
        ),
        "stems": [
            ("Hva oppnår du ved å reparere og gjenbruke?", "What do you achieve by repairing and reusing?"),
            ("Hvilken påstand om gjenbruk er riktig?", "Which statement about reuse is correct?"),
            ("Møbelet kan fikses. Hva er et bærekraftig valg?", "The furniture can be fixed. What is a sustainable choice?"),
            ("Hvorfor er «kjøp nytt med en gang» ikke alltid bærekraftig?", "Why is “buy new at once” not always sustainable?"),
        ],
    },
    {
        "correct": ("Å kaste mindre mat reduserer sløsing og miljøbelastning", "Throwing away less food reduces waste and environmental impact"),
        "wrongs": [
            ("Matsvinn er et klimamål som skal økes", "Food waste is a climate goal that should be increased"),
            ("Matavfall har ingen ressurskostnad", "Food waste has no resource cost"),
            ("Det er forbudt å planlegge måltider", "It is forbidden to plan meals"),
        ],
        "exp": (
            "Matproduksjon bruker land, vann og energi. Å kaste spiselig mat er sløsing.",
            "Food production uses land, water and energy. Throwing away edible food is waste.",
        ),
        "stems": [
            ("Hvorfor er matsvinn et bærekraftproblem?", "Why is food waste a sustainability problem?"),
            ("Hvilken påstand om å kaste mat er riktig?", "Which statement about throwing away food is correct?"),
            ("Kjøleskapet er fullt av mat som blir gammel. Hva er et godt prinsipp?", "The fridge is full of food that is going off. What is a good principle?"),
            ("Hvordan henger matsvinn sammen med ressurser og utslipp?", "How does food waste connect to resources and emissions?"),
        ],
    },
    {
        "correct": ("Noen naturområder er vernet for å ta vare på naturverdier", "Some natural areas are protected in order to safeguard natural values"),
        "wrongs": [
            ("All norsk natur kan bygges ned uten regler", "All Norwegian nature can be built on without rules"),
            ("Nasjonalparker er åpne for gruvedrift uten vurdering", "National parks are open to mining without assessment"),
            ("Vernede områder finnes ikke i Norge", "Protected areas do not exist in Norway"),
        ],
        "exp": (
            "Nasjonalparker og andre vernede områder skal sikre natur for framtiden. Der gjelder egne ferdsels- og bruksregler.",
            "National parks and other protected areas should secure nature for the future. Special rules on travel and use apply there.",
        ),
        "stems": [
            ("Hvorfor finnes vernede naturområder?", "Why do protected natural areas exist?"),
            ("Hvilken påstand om nasjonalparker og vern er riktig?", "Which statement about national parks and protection is correct?"),
            ("Du er i et vernet område. Hva må du ta hensyn til?", "You are in a protected area. What must you take into account?"),
            ("Hva er formålet med å verne et landskap?", "What is the purpose of protecting a landscape?"),
        ],
    },
    {
        "correct": ("Næringslivet har også miljøansvar, ikke bare privatpersoner", "Business also has environmental responsibility, not only private individuals"),
        "wrongs": [
            ("Bedrifter er unntatt all miljølovgivning", "Companies are exempt from all environmental legislation"),
            ("Bare husholdninger forurenser, aldri industri", "Only households pollute, never industry"),
            ("Loven forbyr bedrifter å tenke langsiktig", "The law forbids companies from thinking long term"),
        ],
        "exp": (
            "Produksjon, transport og utslipp fra næringslivet påvirker klima og natur. Offentlige regler og samfunnets forventninger gjelder.",
            "Production, transport and emissions from business affect climate and nature. Public rules and society's expectations apply.",
        ),
        "stems": [
            ("Hvem har ansvar for miljø utover den enkelte forbruker?", "Who has environmental responsibility beyond the individual consumer?"),
            ("Hvilken påstand om næringsliv og miljø er riktig?", "Which statement about business and the environment is correct?"),
            ("Kan en bedrift forurense fritt fordi den skaper arbeidsplasser?", "Can a company pollute freely because it creates jobs?"),
            ("Hvorfor er bærekraft også et spørsmål for selskaper?", "Why is sustainability also a question for companies?"),
        ],
    },
    {
        "correct": ("Fossil energi gir utslipp; fornybar energi kommer fra kilder som kan fornyes", "Fossil energy produces emissions; renewable energy comes from sources that can be renewed"),
        "wrongs": [
            ("Olje er en fornybar kilde som aldri tar slutt", "Oil is a renewable source that never runs out"),
            ("Vannkraft er mer fossil enn kull", "Hydropower is more fossil than coal"),
            ("Fornybar og fossil energi er nøyaktig det samme", "Renewable and fossil energy are exactly the same"),
        ],
        "exp": (
            "Olje, gass og kull er fossile. Vann, vind og sol er eksempler på fornybare kilder. Norge har begge deler i energibildet.",
            "Oil, gas and coal are fossil. Water, wind and sun are examples of renewable sources. Norway has both in its energy picture.",
        ),
        "stems": [
            ("Hva skiller fossil og fornybar energi på et overordnet nivå?", "What distinguishes fossil and renewable energy at a high level?"),
            ("Hvilken påstand om energikilder er riktig?", "Which statement about energy sources is correct?"),
            ("Hvorfor er vannkraft annerledes enn olje i klimasammenheng?", "Why is hydropower different from oil in a climate context?"),
            ("Hva menes med at en energikilde er fornybar?", "What is meant by an energy source being renewable?"),
        ],
    },
    {
        "correct": ("Klimaendringer påvirker natur og samfunn, for eksempel vær og levevilkår", "Climate change affects nature and society, for example weather and living conditions"),
        "wrongs": [
            ("Klimaendringer har bare betydning for bursdagsfeiringer", "Climate change only matters for birthday parties"),
            ("Samfunnet er helt upåvirket av klima", "Society is completely unaffected by climate"),
            ("Naturen merker aldri temperatur- og nedbørsendringer", "Nature never notices temperature and precipitation changes"),
        ],
        "exp": (
            "Endret klima kan gi mer ekstremvær, påvirke økosystemer og ramme næringsliv og bosetting over tid.",
            "A changing climate can bring more extreme weather, affect ecosystems and hit business and settlement over time.",
        ),
        "stems": [
            ("Hvordan kan klimaendringer merkes i natur og samfunn?", "How can climate change be noticed in nature and society?"),
            ("Hvilken påstand om konsekvenser av klimaendringer er riktig?", "Which statement about consequences of climate change is correct?"),
            ("Hvorfor er klima mer enn et tall i en rapport?", "Why is climate more than a number in a report?"),
            ("Hva kan endret vær og natur bety for folk?", "What can changed weather and nature mean for people?"),
        ],
    },
    {
        "correct": ("Gange, sykkel og kollektivtransport kan være mer klimavennlige reisevalg", "Walking, cycling and public transport can be more climate-friendly travel choices"),
        "wrongs": [
            ("Bare privatfly er et bærekraftig transportmål for alle hverdagsturer", "Only private jets are a sustainable transport goal for all everyday trips"),
            ("Kollektivtransport er forbudt av klimahensyn", "Public transport is forbidden for climate reasons"),
            ("Å gå har alltid høyere utslipp enn å kjøre alene i dieselbil", "Walking always has higher emissions than driving alone in a diesel car"),
        ],
        "exp": (
            "Hvordan vi reiser, påvirker utslipp. Kortere turer til fots, på sykkel eller med buss og tog kan redusere belastningen.",
            "How we travel affects emissions. Shorter trips on foot, by bike or by bus and train can reduce the impact.",
        ),
        "stems": [
            ("Hvilke reisevalg kan være mer klimavennlige i hverdagen?", "Which travel choices can be more climate-friendly in everyday life?"),
            ("Hvilken påstand om transport og klima er riktig?", "Which statement about transport and climate is correct?"),
            ("Turene dine er korte og det går buss. Hva kan være et bærekraftig valg?", "Your trips are short and there is a bus. What can be a sustainable choice?"),
            ("Hvorfor er mobilitet et tema i bærekraft?", "Why is mobility a theme in sustainability?"),
        ],
    },
    {
        "correct": ("Bærekraft krever langsiktig tenkning, ikke bare kortsiktig profitt", "Sustainability requires long-term thinking, not only short-term profit"),
        "wrongs": [
            ("Bare neste ukes inntjening teller i bærekraft", "Only next week's earnings count in sustainability"),
            ("Langsiktige konsekvenser skal ignoreres", "Long-term consequences should be ignored"),
            ("Økonomi inngår aldri i bærekraft, bare logoer", "The economy never forms part of sustainability, only logos"),
        ],
        "exp": (
            "Økonomi er en av tre dimensjoner, men den skal ikke ødelegge miljø og samfunn for å vinne raskt.",
            "The economy is one of three dimensions, but it should not destroy environment and society in order to win quickly.",
        ),
        "stems": [
            ("Hvorfor er tidshorisont viktig i bærekraft?", "Why is time horizon important in sustainability?"),
            ("Hvilken påstand om langsiktighet er riktig?", "Which statement about long-term thinking is correct?"),
            ("En beslutning gir rask gevinst, men ødelegger naturen. Hva strider det mot?", "A decision gives a quick gain but destroys nature. What does that conflict with?"),
            ("Hvordan inngår økonomi i bærekraft uten å trampe på miljø og folk?", "How does the economy fit into sustainability without trampling on environment and people?"),
        ],
    },
    {
        "correct": ("Alle kan bidra, men systemet (politikk, næringsliv og teknologi) må også endres", "Everyone can contribute, but the system (politics, business and technology) must also change"),
        "wrongs": [
            ("Bare ett barns panting løser hele klimakrisen alene", "Only one child's bottle recycling solves the whole climate crisis alone"),
            ("Innbyggere og myndigheter er uten enhver rolle", "Residents and authorities have no role at all"),
            ("Teknologi og politikk er forbudt som virkemidler", "Technology and policy are forbidden as instruments"),
        ],
        "exp": (
            "Hverdagsvalg teller, men store utslipp styres også av lover, infrastruktur og næringsstruktur. Begge nivåer trengs.",
            "Everyday choices count, but large emissions are also steered by laws, infrastructure and economic structure. Both levels are needed.",
        ),
        "stems": [
            ("Hvem har ansvar for bærekraft – bare enkeltpersoner?", "Who is responsible for sustainability — only individuals?"),
            ("Hvilken påstand om felles og privat ansvar er riktig?", "Which statement about shared and private responsibility is correct?"),
            ("Hvorfor er både kildesortering og politikk nødvendig?", "Why are both waste sorting and politics necessary?"),
            ("Kan bærekraft overlates bare til den enkelte forbruker?", "Can sustainability be left only to the individual consumer?"),
        ],
    },
]
