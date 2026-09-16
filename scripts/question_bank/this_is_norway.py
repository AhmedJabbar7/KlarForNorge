"""25 exam-stable facts × 4 stems = 100 questions for this-is-norway."""

FACTS = [
    {
        "correct": ("Oslo", "Oslo"),
        "wrongs": [
            ("Bergen", "Bergen"),
            ("Trondheim", "Trondheim"),
            ("Tromsø", "Tromsø"),
        ],
        "exp": (
            "Oslo er Norges hovedstad og sete for Stortinget og regjeringen.",
            "Oslo is Norway's capital and the seat of the Storting and the government.",
        ),
        "stems": [
            ("Hva er hovedstaden i Norge?", "What is the capital of Norway?"),
            ("Hvilken by er Norges hovedstad?", "Which city is Norway's capital?"),
            ("Du skal besøke landets politiske sentrum. Hvilken by er det?", "You are going to visit the country's political centre. Which city is that?"),
            ("Hvilken påstand om Norges hovedstad er riktig?", "Which statement about Norway's capital is correct?"),
        ],
    },
    {
        "correct": ("Danmark", "Denmark"),
        "wrongs": [
            ("Sverige", "Sweden"),
            ("Finland", "Finland"),
            ("Russland", "Russia"),
        ],
        "exp": (
            "Norge har landegrense mot Sverige, Finland og Russland, men ikke mot Danmark. Danmark ligger sør for Skagerrak.",
            "Norway has a land border with Sweden, Finland and Russia, but not with Denmark. Denmark lies south of the Skagerrak.",
        ),
        "stems": [
            ("Hvilket land grenser Norge ikke til?", "Which country does Norway not border?"),
            ("Hvilket av disse landene har Norge ikke landegrense mot?", "Which of these countries does Norway not share a land border with?"),
            ("Du kjører ut av Norge på vei. Hvilket naboland kan du ikke nå uten sjø eller bro via annet land?", "You drive out of Norway by road. Which neighbouring country can you not reach without sea or a route through another country?"),
            ("Hvilken påstand om Norges landegrenser er riktig?", "Which statement about Norway's land borders is correct?"),
        ],
    },
    {
        "correct": ("Norge grenser til Sverige, Finland og Russland", "Norway borders Sweden, Finland and Russia"),
        "wrongs": [
            ("Norge grenser bare til Danmark og Tyskland", "Norway borders only Denmark and Germany"),
            ("Norge har ingen naboland", "Norway has no neighbouring countries"),
            ("Norge grenser bare til Island", "Norway borders only Iceland"),
        ],
        "exp": (
            "På land møter Norge Sverige i øst og sørøst, Finland og Russland i nordøst.",
            "On land Norway meets Sweden to the east and south-east, and Finland and Russia to the north-east.",
        ),
        "stems": [
            ("Hvilke land har Norge landegrense mot?", "Which countries does Norway have a land border with?"),
            ("Hvilken påstand om naboland er riktig?", "Which statement about neighbouring countries is correct?"),
            ("I nordøst møter Norge to land i tillegg til Sverige. Hvilke?", "In the north-east Norway meets two countries in addition to Sweden. Which?"),
            ("Hvorfor er Sverige, Finland og Russland Norges landegrenser?", "Why are Sweden, Finland and Russia Norway's land neighbours?"),
        ],
    },
    {
        "correct": ("Norge har mange fjorder langs kysten", "Norway has many fjords along the coast"),
        "wrongs": [
            ("Norge har ingen kyst og ingen fjorder", "Norway has no coast and no fjords"),
            ("Fjorder finnes bare i innlandet ved svenskegrensen", "Fjords exist only inland at the Swedish border"),
            ("Alle fjorder er kunstige kanaler gravd av EU", "All fjords are artificial canals dug by the EU"),
        ],
        "exp": (
            "Fjorder er lange, dype havarmer inn i landet og er et kjent trekk ved norsk natur.",
            "Fjords are long, deep arms of the sea into the land and are a well-known feature of Norwegian nature.",
        ),
        "stems": [
            ("Hva kjennetegner norsk kystnatur blant annet?", "What characterises Norwegian coastal nature, among other things?"),
            ("Hvilken påstand om fjorder er riktig?", "Which statement about fjords is correct?"),
            ("Du reiser langs vestkysten og ser dype havarmer inn mellom fjell. Hva er dette?", "You travel along the west coast and see deep sea inlets between mountains. What is this?"),
            ("Hvorfor er fjorder et kjent bilde av Norge?", "Why are fjords a well-known image of Norway?"),
        ],
    },
    {
        "correct": ("Norge har en svært lang kystlinje", "Norway has a very long coastline"),
        "wrongs": [
            ("Norge er en innlandsstat uten kyst", "Norway is a landlocked state without a coast"),
            ("Kysten er kortere enn Oslos bygrense", "The coast is shorter than Oslo's city boundary"),
            ("Bare Svalbard har kyst, ikke fastlandet", "Only Svalbard has a coast, not the mainland"),
        ],
        "exp": (
            "Fastlandet har lang kyst mot havet, med øyer, fjorder og skjærgård.",
            "The mainland has a long coast towards the sea, with islands, fjords and an archipelago.",
        ),
        "stems": [
            ("Hva er sant om Norges kyst?", "What is true about Norway's coast?"),
            ("Hvilken påstand om kystlinjen er riktig?", "Which statement about the coastline is correct?"),
            ("Hvorfor har sjø, fiske og skipsfart preget landet historisk?", "Why have sea, fishing and shipping historically shaped the country?"),
            ("Norge ligger mot Atlanterhavet og Nordsjøen. Hva følger av det?", "Norway faces the Atlantic and the North Sea. What follows from that?"),
        ],
    },
    {
        "correct": ("Store deler av landet er fjell og vidde", "Large parts of the country are mountains and plateau"),
        "wrongs": [
            ("Norge er nesten bare ørken uten høyde", "Norway is almost only desert with no elevation"),
            ("Det finnes ingen fjell sør for Trondheim", "There are no mountains south of Trondheim"),
            ("Hele landet er flatt som Nederland", "The whole country is as flat as the Netherlands"),
        ],
        "exp": (
            "Norge er et langstrakt, kupert land med fjell, daler og vidder i tillegg til kyst.",
            "Norway is a long, hilly country with mountains, valleys and plateaus in addition to the coast.",
        ),
        "stems": [
            ("Hvordan er mye av norsk innlandslandskap?", "What is much of Norway's inland landscape like?"),
            ("Hvilken påstand om fjell i Norge er riktig?", "Which statement about mountains in Norway is correct?"),
            ("Du kjører gjennom daler mellom høye topper. Hva sier det om naturen?", "You drive through valleys between high peaks. What does that say about the nature?"),
            ("Hvorfor er fjell og vidde typisk for Norge, ikke bare byer?", "Why are mountains and plateau typical of Norway, not only cities?"),
        ],
    },
    {
        "correct": ("Bokmål og nynorsk er de to skriftlige målformene i norsk", "Bokmål and Nynorsk are the two written standards of Norwegian"),
        "wrongs": [
            ("Norsk har bare ett skriftspråk, latin", "Norwegian has only one written language, Latin"),
            ("Nynorsk er forbudt i offentlig sektor", "Nynorsk is forbidden in the public sector"),
            ("Bokmål er bare et talespråk uten skrift", "Bokmål is only a spoken language without writing"),
        ],
        "exp": (
            "Norsk har to likestilte skriftlige målformer: bokmål og nynorsk.",
            "Norwegian has two equal written standards: Bokmål and Nynorsk.",
        ),
        "stems": [
            ("Hvilke skriftlige målformer har norsk?", "Which written standards does Norwegian have?"),
            ("Hvilken påstand om bokmål og nynorsk er riktig?", "Which statement about Bokmål and Nynorsk is correct?"),
            ("Du ser offentlige tekster på to norske skriftformer. Hva er de?", "You see public texts in two Norwegian written forms. What are they?"),
            ("Hvorfor lærer mange både bokmål og nynorsk på skolen?", "Why do many people learn both Bokmål and Nynorsk at school?"),
        ],
    },
    {
        "correct": ("Samene er et urfolk med særskilt status og rettigheter", "The Sami are an Indigenous people with special status and rights"),
        "wrongs": [
            ("Samene har ingen anerkjennelse i Norge", "The Sami have no recognition in Norway"),
            ("Samisk kultur er forbudt nord for polarsirkelen", "Sami culture is forbidden north of the Arctic Circle"),
            ("Samene bor bare i Danmark", "The Sami live only in Denmark"),
        ],
        "exp": (
            "Samene er Norges urfolk. Staten har et særlig ansvar for samisk språk, kultur og samfunnsliv.",
            "The Sami are Norway's Indigenous people. The state has a special responsibility for Sami language, culture and community life.",
        ),
        "stems": [
            ("Hvilken status har samene i Norge?", "What status do the Sami have in Norway?"),
            ("Hvilken påstand om samer er riktig?", "Which statement about the Sami is correct?"),
            ("Hvorfor har samisk språk og kultur et særskilt vern?", "Why do Sami language and culture have special protection?"),
            ("Hva er samene i forhold til den norske staten?", "What are the Sami in relation to the Norwegian state?"),
        ],
    },
    {
        "correct": ("Norge er et konstitusjonelt monarki", "Norway is a constitutional monarchy"),
        "wrongs": [
            ("Norge er et keiserdømme uten grunnlov", "Norway is an empire without a constitution"),
            ("Norge er en militærdiktaturstat", "Norway is a military dictatorship"),
            ("Norge har ingen statsoverhode-rolle i det hele tatt", "Norway has no head-of-state role at all"),
        ],
        "exp": (
            "Kongen eller dronningen er statsoverhode, men den politiske makten ligger hos folkevalgte organer etter Grunnloven.",
            "The king or queen is head of state, but political power lies with elected bodies under the Constitution.",
        ),
        "stems": [
            ("Hvilken styreform har Norge?", "What form of government does Norway have?"),
            ("Hvilken påstand om monarki i Norge er riktig?", "Which statement about monarchy in Norway is correct?"),
            ("Norge har konge og samtidig demokrati. Hva kalles dette?", "Norway has a king and at the same time democracy. What is this called?"),
            ("Hvorfor er Norge både monarki og demokrati?", "Why is Norway both a monarchy and a democracy?"),
        ],
    },
    {
        "correct": ("Stortinget er den folkevalgte nasjonalforsamlingen som vedtar lover", "The Storting is the elected national assembly that passes laws"),
        "wrongs": [
            ("Stortinget er bare en idrettsklubb i Oslo", "The Storting is only a sports club in Oslo"),
            ("Stortinget erstatter alle kommunestyrer", "The Storting replaces all municipal councils"),
            ("Stortinget er høyesterett", "The Storting is the Supreme Court"),
        ],
        "exp": (
            "Stortinget er Norges parlament. Der vedtas lover og statsbudsjett.",
            "The Storting is Norway's parliament. Laws and the national budget are passed there.",
        ),
        "stems": [
            ("Hvilken rolle har Stortinget i det norske styresettet?", "What role does the Storting have in Norway's system of government?"),
            ("Hvilken påstand om Stortingets oppgave er riktig?", "Which statement about the Storting's task is correct?"),
            ("Hvem vedtar i hovedsak Norges lover på nasjonalt nivå?", "Who mainly passes Norway's laws at national level?"),
            ("Hvorfor er Stortinget sentralt i demokratiet?", "Why is the Storting central to democracy?"),
        ],
    },
    {
        "correct": ("Regjeringen leder den daglige styringen av landet", "The government leads the day-to-day running of the country"),
        "wrongs": [
            ("Regjeringen vedtar alle lover alene uten Stortinget", "The government passes all laws alone without the Storting"),
            ("Regjeringen er det samme som kommunestyret i Bergen", "The government is the same as the municipal council in Bergen"),
            ("Regjeringen dømmer i straffesaker i stedet for domstolene", "The government judges criminal cases instead of the courts"),
        ],
        "exp": (
            "Regjeringen er den utøvende makten. Den foreslår politikk og iverksetter det Stortinget har vedtatt.",
            "The government is the executive. It proposes policy and implements what the Storting has decided.",
        ),
        "stems": [
            ("Hva gjør regjeringen?", "What does the government do?"),
            ("Hvilken påstand om regjeringen er riktig?", "Which statement about the government is correct?"),
            ("Hvem har ansvaret for den daglige sentrale forvaltningen?", "Who is responsible for day-to-day central administration?"),
            ("Hvorfor skilles regjering fra Storting og domstoler?", "Why is the government separate from the Storting and the courts?"),
        ],
    },
    {
        "correct": ("Domstolene er uavhengige", "The courts are independent"),
        "wrongs": [
            ("Regjeringen kan fritt overprøve alle dommer politisk", "The government may freely overrule all judgments politically"),
            ("Stortinget dømmer i alle sivile tvister", "The Storting judges all civil disputes"),
            ("Kommunen eier Høyesterett", "The municipality owns the Supreme Court"),
        ],
        "exp": (
            "Uavhengige domstoler skal dømme etter loven, ikke etter ordre fra politikere i enkeltsaker.",
            "Independent courts should judge according to the law, not according to orders from politicians in individual cases.",
        ),
        "stems": [
            ("Hva er sant om domstolene i Norge?", "What is true about the courts in Norway?"),
            ("Hvilken påstand om uavhengige domstoler er riktig?", "Which statement about independent courts is correct?"),
            ("En politiker misliker en dom. Kan hen bare omgjøre den?", "A politician dislikes a judgment. Can they simply overturn it?"),
            ("Hvorfor skal domstolene ikke styres av regjeringen i enkeltsaker?", "Why should the courts not be steered by the government in individual cases?"),
        ],
    },
    {
        "correct": ("Kommunene har ansvar for mange lokale tjenester", "Municipalities are responsible for many local services"),
        "wrongs": [
            ("Kommunene styrer bare Norges utenrikspolitikk", "Municipalities only run Norway's foreign policy"),
            ("Det finnes ingen kommuner i Norge", "There are no municipalities in Norway"),
            ("Kommunen erstatter Stortinget hvert år", "The municipality replaces the Storting every year"),
        ],
        "exp": (
            "Kommunen står nær innbyggerne og har oppgaver som barnehage, grunnskole, eldreomsorg og lokale tjenester.",
            "The municipality is close to residents and has tasks such as kindergarten, compulsory school, elderly care and local services.",
        ),
        "stems": [
            ("Hva har kommunene ansvar for?", "What are municipalities responsible for?"),
            ("Hvilken påstand om kommuner er riktig?", "Which statement about municipalities is correct?"),
            ("Du trenger barnehageplass og hjemmetjeneste. Hvilket nivå er mest relevant?", "You need a kindergarten place and home care. Which level is most relevant?"),
            ("Hvorfor er kommunen viktig i hverdagen?", "Why is the municipality important in everyday life?"),
        ],
    },
    {
        "correct": ("Fylkeskommunene har regionale oppgaver, blant annet videregående opplæring", "County authorities have regional tasks, including upper secondary education"),
        "wrongs": [
            ("Fylkeskommunen vedtar Grunnloven alene", "The county authority passes the Constitution alone"),
            ("Fylkeskommunen er det samme som NATO", "The county authority is the same as NATO"),
            ("Det finnes ingen fylkeskommunalt nivå", "There is no county level"),
        ],
        "exp": (
            "Fylkeskommunen ligger mellom kommune og stat og har oppgaver som videregående skole og deler av samferdsel.",
            "The county authority sits between municipality and state and has tasks such as upper secondary school and parts of transport.",
        ),
        "stems": [
            ("Hva gjør fylkeskommunene blant annet?", "What do county authorities do, among other things?"),
            ("Hvilken påstand om fylkeskommunen er riktig?", "Which statement about the county authority is correct?"),
            ("Videregående skole er vanligvis et ansvar på hvilket nivå?", "Upper secondary school is usually a responsibility at which level?"),
            ("Hvorfor finnes et regionalt folkevalgt nivå i tillegg til kommunen?", "Why is there a regional elected level in addition to the municipality?"),
        ],
    },
    {
        "correct": ("Norge er en velferdsstat der skatt finansierer viktige felles tjenester", "Norway is a welfare state where tax funds important shared services"),
        "wrongs": [
            ("Velferdstjenester er helt uten offentlig finansiering", "Welfare services have no public funding at all"),
            ("Bare kongen betaler for sykehus og skole", "Only the king pays for hospitals and school"),
            ("Velferdsstat betyr at ingen har plikter", "Welfare state means that no one has duties"),
        ],
        "exp": (
            "Velferdsstaten bygger på at innbyggere bidrar, og at samfunnet tilbyr grunnleggende tjenester som helse og utdanning.",
            "The welfare state is based on residents contributing, and society offering basic services such as health and education.",
        ),
        "stems": [
            ("Hva kjennetegner Norge som velferdsstat på et overordnet nivå?", "What characterises Norway as a welfare state at a high level?"),
            ("Hvilken påstand om velferdsstaten er riktig?", "Which statement about the welfare state is correct?"),
            ("Hvorfor er offentlige tjenester en del av det norske samfunnet?", "Why are public services part of Norwegian society?"),
            ("Hva betyr det at mange tjenester er skattefinansierte?", "What does it mean that many services are tax-funded?"),
        ],
    },
    {
        "correct": ("Norsk er offisielt språk; samisk har offisiell status i deler av landet", "Norwegian is an official language; Sami has official status in parts of the country"),
        "wrongs": [
            ("Bare engelsk er tillatt i forvaltningen", "Only English is allowed in public administration"),
            ("Samisk er forbudt i alle kommuner", "Sami is forbidden in all municipalities"),
            ("Norge har ingen offisielle språk", "Norway has no official languages"),
        ],
        "exp": (
            "Norsk (bokmål og nynorsk) er hovedspråk i staten. Samiske språk har særskilt vern og er offisielle i visse områder.",
            "Norwegian (Bokmål and Nynorsk) is the main language of the state. Sami languages have special protection and are official in certain areas.",
        ),
        "stems": [
            ("Hva er sant om offisielle språk i Norge?", "What is true about official languages in Norway?"),
            ("Hvilken påstand om norsk og samisk språkstatus er riktig?", "Which statement about Norwegian and Sami language status is correct?"),
            ("Du møter samisk på skilt i visse kommuner. Hva viser det?", "You see Sami on signs in certain municipalities. What does that show?"),
            ("Hvorfor er både norsk og samisk relevante som språk i Norge?", "Why are both Norwegian and Sami relevant as languages in Norway?"),
        ],
    },
    {
        "correct": ("Kongen er statsoverhode, men den politiske makten ligger hos folkevalgte", "The king is head of state, but political power lies with the elected"),
        "wrongs": [
            ("Kongen vedtar statsbudsjettet alene", "The king passes the national budget alone"),
            ("Kongen kan fengsle Stortinget etter eget ønske", "The king can imprison the Storting at will"),
            ("Norge har ikke hatt monarki etter 1814", "Norway has not had a monarchy since 1814"),
        ],
        "exp": (
            "I et konstitusjonelt monarki er kongens rolle i hovedsak representativ. Politikken styres av Storting og regjering.",
            "In a constitutional monarchy the king's role is mainly representative. Politics is run by the Storting and the government.",
        ),
        "stems": [
            ("Hvilken rolle har kongen i dagens Norge?", "What role does the king have in today's Norway?"),
            ("Hvilken påstand om kongens makt er riktig?", "Which statement about the king's power is correct?"),
            ("Hvem styrer den daglige politikken, kongen eller de folkevalgte?", "Who runs day-to-day politics, the king or the elected?"),
            ("Hvorfor kalles monarkiet konstitusjonelt?", "Why is the monarchy called constitutional?"),
        ],
    },
    {
        "correct": ("Norge er et demokrati med frie valg", "Norway is a democracy with free elections"),
        "wrongs": [
            ("Bare adelen kan stemme", "Only the nobility can vote"),
            ("Valg er forbudt etter Grunnloven", "Elections are forbidden under the Constitution"),
            ("Ett parti er lovpålagt å vinne alle valg", "One party is legally required to win all elections"),
        ],
        "exp": (
            "Innbyggere velger representanter til Storting, fylkesting og kommunestyre etter fastsatte regler.",
            "Residents elect representatives to the Storting, county councils and municipal councils under set rules.",
        ),
        "stems": [
            ("Hva kjennetegner det politiske systemet i Norge?", "What characterises the political system in Norway?"),
            ("Hvilken påstand om demokrati i Norge er riktig?", "Which statement about democracy in Norway is correct?"),
            ("Hvorfor holdes det jevnlige valg til folkevalgte organer?", "Why are regular elections held to elected bodies?"),
            ("Hva betyr det at makten kommer fra folket gjennom valg?", "What does it mean that power comes from the people through elections?"),
        ],
    },
    {
        "correct": ("Norge er et langstrakt nordisk land som strekker seg langt mot nord", "Norway is a long Nordic country that stretches far to the north"),
        "wrongs": [
            ("Norge ligger i Sør-Amerika", "Norway is in South America"),
            ("Hele Norge ligger sør for Danmark", "All of Norway lies south of Denmark"),
            ("Norge er en øy i Middelhavet", "Norway is an island in the Mediterranean"),
        ],
        "exp": (
            "Norge ligger i Nord-Europa. Landet er langstrakt fra sør til nord, med områder nord for polarsirkelen.",
            "Norway is in Northern Europe. The country is elongated from south to north, with areas north of the Arctic Circle.",
        ),
        "stems": [
            ("Hvor ligger Norge, og hvordan er landets form?", "Where is Norway, and what is the country's shape like?"),
            ("Hvilken påstand om Norges geografi er riktig?", "Which statement about Norway's geography is correct?"),
            ("Deler av landet ligger nord for polarsirkelen. Hva sier det?", "Parts of the country lie north of the Arctic Circle. What does that say?"),
            ("Hvorfor beskrives Norge som et langstrakt nordisk kystland?", "Why is Norway described as a long Nordic coastal country?"),
        ],
    },
    {
        "correct": ("Sametinget er et folkevalgt organ for samene", "The Sámi Parliament is an elected body for the Sami"),
        "wrongs": [
            ("Sametinget erstatter Stortinget for hele Norge", "The Sámi Parliament replaces the Storting for all of Norway"),
            ("Sametinget er en del av EU-kommisjonen", "The Sámi Parliament is part of the European Commission"),
            ("Sametinget finnes bare i Sverige, ikke i Norge", "The Sámi Parliament exists only in Sweden, not in Norway"),
        ],
        "exp": (
            "Sametinget (Sámediggi) er valgt av samer og arbeider med saker som særlig gjelder samisk samfunn, språk og kultur.",
            "The Sámi Parliament (Sámediggi) is elected by Sami people and works on matters that particularly concern Sami society, language and culture.",
        ),
        "stems": [
            ("Hva er Sametinget?", "What is the Sámi Parliament?"),
            ("Hvilken påstand om Sametinget er riktig?", "Which statement about the Sámi Parliament is correct?"),
            ("Hvem velger representanter til Sametinget?", "Who elects representatives to the Sámi Parliament?"),
            ("Hvorfor finnes et eget samisk folkevalgt organ?", "Why does a separate Sami elected body exist?"),
        ],
    },
    {
        "correct": ("Allemannsretten gir rett til å ferdes i utmark, med plikt til å ta hensyn", "The right of public access allows travel in uncultivated land, with a duty to show consideration"),
        "wrongs": [
            ("Allemannsretten gir rett til å bygge hus hvor som helst", "The right of public access gives a right to build a house anywhere"),
            ("Det er forbudt å gå i norsk natur for alle", "It is forbidden for everyone to walk in Norwegian nature"),
            ("Allemannsretten gjelder bare i Oslo sentrum", "The right of public access applies only in central Oslo"),
        ],
        "exp": (
            "Du kan ferdes og høste begrenset i utmark, men du skal ikke skade natur, dyr eller privat eiendom.",
            "You may travel and harvest in a limited way in uncultivated land, but you must not harm nature, animals or private property.",
        ),
        "stems": [
            ("Hva er allemannsretten?", "What is the right of public access (allemannsretten)?"),
            ("Hvilken påstand om ferdsel i naturen er riktig?", "Which statement about travel in nature is correct?"),
            ("Du vil gå tur i skog og fjell uten å eie grunnen. Hva gjør det mulig, med plikter?", "You want to hike in forest and mountains without owning the land. What makes that possible, with duties?"),
            ("Hvorfor følger det plikter med allemannsretten?", "Why do duties come with the right of public access?"),
        ],
    },
    {
        "correct": ("Den norske kronen er valutaen i Norge", "The Norwegian krone is the currency in Norway"),
        "wrongs": [
            ("Norge bruker bare amerikanske dollar", "Norway uses only US dollars"),
            ("Norge har ingen pengeenhet", "Norway has no unit of money"),
            ("Euro er eneste lovlige betalingsmiddel overalt i Norge", "The euro is the only legal tender everywhere in Norway"),
        ],
        "exp": (
            "Norge har egen valuta, norske kroner. Du trenger ikke å huske vekslingskurser til eksamen.",
            "Norway has its own currency, Norwegian kroner. You do not need to memorise exchange rates for the exam.",
        ),
        "stems": [
            ("Hvilken valuta brukes i Norge?", "Which currency is used in Norway?"),
            ("Hvilken påstand om norske penger er riktig?", "Which statement about Norwegian money is correct?"),
            ("I butikken betaler du vanligvis med hva?", "In the shop you usually pay with what?"),
            ("Hvorfor er kronen et kjennetegn ved Norge som eget land?", "Why is the krone a feature of Norway as its own country?"),
        ],
    },
    {
        "correct": ("17. mai er Norges nasjonaldag", "17 May is Norway's national day"),
        "wrongs": [
            ("Nasjonaldagen er 4. juli", "The national day is 4 July"),
            ("Norge har ingen nasjonaldag", "Norway has no national day"),
            ("Nasjonaldagen er 24. desember", "The national day is 24 December"),
        ],
        "exp": (
            "17. mai feires som grunnlovsdag og nasjonaldag, med tog og offentlige arrangementer.",
            "17 May is celebrated as Constitution Day and the national day, with parades and public events.",
        ),
        "stems": [
            ("Hvilken dato er Norges nasjonaldag?", "Which date is Norway's national day?"),
            ("Hvilken påstand om 17. mai er riktig?", "Which statement about 17 May is correct?"),
            ("Barn går i tog med flagg en dag i mai. Hvilken dato er nasjonaldagen?", "Children walk in a parade with flags one day in May. Which date is the national day?"),
            ("Hvilken dag feires som Norges nasjonaldag?", "Which day is celebrated as Norway's national day?"),
        ],
    },
    {
        "correct": ("Staten, fylkeskommunen og kommunen deler offentlige oppgaver", "The state, the county authority and the municipality share public tasks"),
        "wrongs": [
            ("Bare NATO driver alle skoler og sykehus i Norge", "Only NATO runs all schools and hospitals in Norway"),
            ("Det finnes ingen offentlig forvaltning", "There is no public administration"),
            ("EU-kommisjonen er Norges eneste kommune", "The European Commission is Norway's only municipality"),
        ],
        "exp": (
            "Offentlig styring skjer på flere nivåer: nasjonalt, regionalt og lokalt.",
            "Public government happens at several levels: national, regional and local.",
        ),
        "stems": [
            ("Hvordan er offentlig styring delt i Norge?", "How is public government divided in Norway?"),
            ("Hvilken påstand om forvaltningsnivåer er riktig?", "Which statement about levels of administration is correct?"),
            ("Hvem har oppgaver i tillegg til staten: bare privat næringsliv?", "Who has tasks in addition to the state: only private business?"),
            ("Hvorfor møter innbyggere både kommune og stat?", "Why do residents encounter both municipality and state?"),
        ],
    },
    {
        "correct": ("Norge har et kystklima i vest og kaldere innland, med store naturkontraster", "Norway has a coastal climate in the west and a colder interior, with large natural contrasts"),
        "wrongs": [
            ("Hele Norge har tropisk regnskogsklima hele året", "All of Norway has a tropical rainforest climate all year"),
            ("Det snør aldri noe sted i Norge", "It never snows anywhere in Norway"),
            ("Naturen er identisk fra sør til nord uten forskjell", "Nature is identical from south to north with no difference"),
        ],
        "exp": (
            "Golfstrømmen gir mildere kyst enn breddegraden skulle tilsi, mens innlandet og nord kan være kaldere. Naturen varierer.",
            "The Gulf Stream makes the coast milder than the latitude would suggest, while the interior and the north can be colder. Nature varies.",
        ),
        "stems": [
            ("Hva kjennetegner klima og naturvariasjon i Norge på et overordnet nivå?", "What characterises climate and natural variation in Norway at a high level?"),
            ("Hvilken påstand om norsk klima er riktig?", "Which statement about Norway's climate is correct?"),
            ("Kysten kan være mildere enn innlandet på samme bredde. Hva er et trekk ved landet?", "The coast can be milder than the interior at the same latitude. What is a feature of the country?"),
            ("Hvorfor er det store forskjeller mellom kyst, fjell og nord?", "Why are there large differences between coast, mountains and the north?"),
        ],
    },
]
