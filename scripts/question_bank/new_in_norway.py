"""25 exam-stable facts × 4 stems = 100 questions for new-in-norway."""

FACTS = [
    {
        "correct": ("Norge er delt inn i kommuner og fylker", "Norway is divided into municipalities and counties"),
        "wrongs": [
            ("Norge har bare fylker, ikke kommuner", "Norway has only counties, not municipalities"),
            ("Kommuner finnes bare i utlandet", "Municipalities exist only abroad"),
            ("Fylker erstatter alle nabolag uten unntak", "Counties replace all neighbourhoods with no exceptions"),
        ],
        "exp": (
            "Norge er delt inn i kommuner og fylker. Kommunen er nærmeste offentlige myndighet for mange tjenester.",
            "Norway is divided into municipalities and counties. The municipality is the closest public authority for many services.",
        ),
        "stems": [
            ("Hvordan er Norge administrativt delt inn?", "How is Norway divided administratively?"),
            ("Hvilken påstand om kommuner og fylker er riktig?", "Which statement about municipalities and counties is correct?"),
            ("Du flytter til Norge og skal forstå forvaltningen. Hva er grunninndelingen?", "You move to Norway and need to understand government. What is the basic division?"),
            ("Hvilke to forvaltningsnivåer møter innbyggere lokalt og regionalt?", "Which two levels of government do residents meet locally and regionally?"),
        ],
    },
    {
        "correct": ("Kommunen", "The municipality"),
        "wrongs": [
            ("Bare Stortinget alene uten lokal forvaltning", "The Storting alone, with no local administration"),
            ("NAV i et annet land", "NAV in another country"),
            ("UDI for all barnehageplass", "UDI for all kindergarten places"),
        ],
        "exp": (
            "Kommunen er nærmeste offentlige myndighet for blant annet barnehage.",
            "The municipality is the closest public authority for kindergarten, among other things.",
        ),
        "stems": [
            ("Hvem har hovedansvar for barnehagetilbudet der du bor?", "Who has main responsibility for kindergarten provision where you live?"),
            ("Hvilken påstand om barnehage og kommune er riktig?", "Which statement about kindergarten and the municipality is correct?"),
            ("Dere trenger barnehageplass. Hvem bør dere kontakte først?", "You need a kindergarten place. Whom should you contact first?"),
            ("Hvilket forvaltningsnivå er nærmest for barnehage?", "Which level of government is closest for kindergarten?"),
        ],
    },
    {
        "correct": ("Kommunen har ansvar for grunnskolen", "The municipality is responsible for compulsory school"),
        "wrongs": [
            ("Fylkeskommunen driver all barneskole", "The county authority runs all primary school"),
            ("UDI driver alle grunnskoler", "UDI runs all compulsory schools"),
            ("Grunnskole er bare et privat ansvar uten kommune", "Compulsory school is only a private responsibility with no municipality"),
        ],
        "exp": (
            "Kommunen er nærmeste myndighet for grunnskole, i tillegg til barnehage og flere lokale tjenester.",
            "The municipality is the closest authority for compulsory school, in addition to kindergarten and several local services.",
        ),
        "stems": [
            ("Hvem har ansvar for grunnskolen i nærmiljøet?", "Who is responsible for compulsory school in the local area?"),
            ("Hvilken påstand om grunnskole og kommune er riktig?", "Which statement about compulsory school and the municipality is correct?"),
            ("Et barn skal starte på barneskolen. Hvem har ansvaret for tilbudet?", "A child will start primary school. Who is responsible for the provision?"),
            ("Hvilket forvaltningsnivå er nærmest for grunnskole?", "Which level of government is closest for compulsory school?"),
        ],
    },
    {
        "correct": ("Kommunen kan hjelpe med sosialhjelp", "The municipality can help with social assistance"),
        "wrongs": [
            ("Sosialhjelp gis bare av utenlandske ambassader", "Social assistance is given only by foreign embassies"),
            ("Kommunen har aldri rolle ved økonomisk nød", "The municipality never has a role in financial hardship"),
            ("Sosialhjelp erstatter all skatt for alle", "Social assistance replaces all tax for everyone"),
        ],
        "exp": (
            "Kommunen er nærmeste offentlige myndighet for blant annet sosialhjelp. Bruk kommunens nettsider eller servicesenter.",
            "The municipality is the closest public authority for social assistance, among other things. Use the municipality’s website or service centre.",
        ),
        "stems": [
            ("Hvem er nærmest ved behov for sosialhjelp?", "Who is closest if you need social assistance?"),
            ("Hvilken påstand om sosialhjelp er riktig?", "Which statement about social assistance is correct?"),
            ("En husstand har akutt behov for økonomisk støtte. Hvem er en relevant lokal instans?", "A household urgently needs financial support. Which local body is relevant?"),
            ("Hvor bør du starte hvis du trenger kommunal sosialhjelp?", "Where should you start if you need municipal social assistance?"),
        ],
    },
    {
        "correct": ("Kommunen har ansvar for lokal helse blant annet", "The municipality is responsible for local health, among other things"),
        "wrongs": [
            ("Lokal helse styres bare av UDI", "Local health is run only by UDI"),
            ("Kommunen har aldri noe med helse å gjøre", "The municipality never has anything to do with health"),
            ("All lokal helsehjelp gis bare av Stortinget direkte", "All local health care is given only by the Storting directly"),
        ],
        "exp": (
            "Kommunen er nærmeste myndighet for lokal helse, i tillegg til barnehage, grunnskole og sosialhjelp.",
            "The municipality is the closest authority for local health, in addition to kindergarten, compulsory school, and social assistance.",
        ),
        "stems": [
            ("Hvilket forvaltningsnivå har ansvar for mange lokale helsetjenester?", "Which level of government is responsible for many local health services?"),
            ("Hvilken påstand om kommune og helse er riktig?", "Which statement about the municipality and health is correct?"),
            ("Du er ny og trenger lokale helsetjenester. Hvem har en sentral rolle?", "You are new and need local health services. Who has a central role?"),
            ("Hvilket forvaltningsnivå er nærmest for lokal helse?", "Which level of government is closest for local health?"),
        ],
    },
    {
        "correct": ("Fødselsnummer eller D-nummer", "A national identity number or a D-number"),
        "wrongs": [
            ("Bare et kallenavn uten registrering", "Only a nickname with no registration"),
            ("Et medlemskort i en idrettsklubb alene", "A sports-club membership card alone"),
            ("En utenlandsk parkeringsbot", "A foreign parking fine"),
        ],
        "exp": (
            "Mange offentlige tjenester krever fødselsnummer eller D-nummer. Disse brukes blant annet til skatt, bank, helse og NAV.",
            "Many public services require a national identity number or a D-number. These are used for tax, banking, health, and NAV, among other things.",
        ),
        "stems": [
            ("Hvilket nummer trengs ofte til offentlige tjenester i Norge?", "Which number is often needed for public services in Norway?"),
            ("Hvilken påstand om identifikasjonsnummer er riktig?", "Which statement about identity numbers is correct?"),
            ("Du skal opprette bankkonto og bruke NAV. Hva trengs vanligvis?", "You will open a bank account and use NAV. What is usually needed?"),
            ("Hva er D-nummer et alternativ til for mange nyankomne?", "What is a D-number an alternative to for many newcomers?"),
        ],
    },
    {
        "correct": ("Skatt, bank, helse og NAV", "Tax, banking, health, and NAV"),
        "wrongs": [
            ("Bare private hobbyklubber", "Private hobby clubs only"),
            ("Bare utenlandske valg", "Foreign elections only"),
            ("Bare turistkort uten tjenester", "Tourist cards only, with no services"),
        ],
        "exp": (
            "Fødselsnummer eller D-nummer brukes blant annet til skatt, bank, helse og NAV.",
            "A national identity number or a D-number is used for tax, banking, health, and NAV, among other things.",
        ),
        "stems": [
            ("Hva brukes fødselsnummer eller D-nummer blant annet til?", "What is a national ID number or D-number used for, among other things?"),
            ("Hvilken påstand om bruk av identifikasjonsnummer er riktig?", "Which statement about the use of identity numbers is correct?"),
            ("Du får D-nummer. Hvilke områder kan det åpne for?", "You receive a D-number. Which areas can it open up?"),
            ("Hvorfor er identifikasjonsnummer viktig i hverdagen?", "Why is an identity number important in everyday life?"),
        ],
    },
    {
        "correct": ("Opplysninger om deg føres i folkeregisteret", "Your details are recorded in the National Population Register"),
        "wrongs": [
            ("Folkeregisteret lagrer bare værdata", "The Population Register stores only weather data"),
            ("Ingen register føres over innbyggere", "No register of residents is kept"),
            ("Bare idrettslag fører folkeregister", "Only sports clubs keep a population register"),
        ],
        "exp": (
            "Opplysninger om deg føres i folkeregisteret. Hold adressen oppdatert.",
            "Your details are recorded in the National Population Register. Keep your address up to date.",
        ),
        "stems": [
            ("Hvor føres opplysninger om deg som innbygger?", "Where are details about you as a resident recorded?"),
            ("Hvilken påstand om folkeregisteret er riktig?", "Which statement about the National Population Register is correct?"),
            ("Du er ny i Norge. Hvilket register er sentralt for adresse og identitet?", "You are new in Norway. Which register is central for address and identity?"),
            ("Hva er folkeregisteret?", "What is the National Population Register?"),
        ],
    },
    {
        "correct": ("Hold adressen oppdatert", "Keep your address up to date"),
        "wrongs": [
            ("La gammel adresse stå selv om du flytter", "Leave the old address even if you move"),
            ("Adresse i registeret trengs aldri", "An address in the register is never needed"),
            ("Bare naboen skal vite ny adresse, ikke registeret", "Only the neighbour should know the new address, not the register"),
        ],
        "exp": (
            "Hold adressen i folkeregisteret oppdatert når du flytter.",
            "Keep your address in the National Population Register updated when you move.",
        ),
        "stems": [
            ("Hva bør du gjøre med adressen i folkeregisteret når du flytter?", "What should you do with the address in the Population Register when you move?"),
            ("Hvilken påstand om folkeregisteradresse er riktig?", "Which statement about the Population Register address is correct?"),
            ("Du skifter bolig. Hva er en viktig plikt?", "You change home. What is an important duty?"),
            ("Hvorfor skal folkeregisteradressen være riktig?", "Why should the Population Register address be correct?"),
        ],
    },
    {
        "correct": ("Folkeregisteret administreres via Skatteetaten", "The National Population Register is administered via the Tax Administration"),
        "wrongs": [
            ("Bare politiet i utlandet fører folkeregisteret", "Only the police abroad keep the Population Register"),
            ("UDI eier alle adresser uten Skatteetaten", "UDI owns all addresses without the Tax Administration"),
            ("Folkeregisteret er et privat kjøpesenter", "The Population Register is a private shopping centre"),
        ],
        "exp": (
            "Folkeregisteret hører til Skatteetatens ansvar. Bruk offisielle sider der for registeropplysninger.",
            "The National Population Register falls under the Tax Administration. Use official pages there for register details.",
        ),
        "stems": [
            ("Hvilken etat er folkeregisteret knyttet til?", "Which agency is the Population Register linked to?"),
            ("Hvilken påstand om folkeregisteret og Skatteetaten er riktig?", "Which statement about the Population Register and the Tax Administration is correct?"),
            ("Du skal oppdatere folkeregisteropplysninger. Hvor er en offisiell inngang?", "You will update Population Register details. Where is an official gateway?"),
            ("Hvem administrerer folkeregisteret?", "Who administers the National Population Register?"),
        ],
    },
    {
        "correct": ("Både leietaker og utleier har rettigheter og plikter", "Both tenant and landlord have rights and duties"),
        "wrongs": [
            ("Bare utleier har rettigheter, aldri leietaker", "Only the landlord has rights, never the tenant"),
            ("Leiekontrakter er alltid uten plikter", "Tenancy contracts always have no duties"),
            ("Husleieavtaler er forbudt i Norge", "Tenancy agreements are banned in Norway"),
        ],
        "exp": (
            "Leiekontrakter er vanlige. Både leietaker og utleier har rettigheter og plikter. Les kontrakten og vær forsiktig med avtaler uten skriftlighet.",
            "Tenancy contracts are common. Both tenants and landlords have rights and duties. Read the contract and be careful with agreements that are not in writing.",
        ),
        "stems": [
            ("Hva gjelder i et vanlig leieforhold?", "What applies in a typical tenancy?"),
            ("Hvilken påstand om leiekontrakt er riktig?", "Which statement about a tenancy contract is correct?"),
            ("Du skal leie bolig. Hva bør du vite om partene?", "You will rent a home. What should you know about the parties?"),
            ("Hvorfor er det lurt å lese leiekontrakten?", "Why is it wise to read the tenancy contract?"),
        ],
    },
    {
        "correct": ("Vær forsiktig med avtaler som ikke er skriftlige", "Be careful with agreements that are not in writing"),
        "wrongs": [
            ("Muntlige avtaler uten spor er alltid like trygge", "Oral agreements with no record are always equally safe"),
            ("Du trenger aldri å lese kontrakten", "You never need to read the contract"),
            ("Depositum og oppsigelse er uten betydning", "Deposit and notice period have no importance"),
        ],
        "exp": (
            "Les leiekontrakten, forstå depositum og oppsigelsestid, og vær forsiktig med avtaler uten skriftlighet. Husleietvistutvalget kan hjelpe i noen konflikter.",
            "Read the tenancy contract, understand the deposit and notice period, and be careful with agreements that are not in writing. The Rent Disputes Tribunal can help in some conflicts.",
        ),
        "stems": [
            ("Hva er lurt når du inngår leieavtale?", "What is wise when you enter a tenancy agreement?"),
            ("Hvilken påstand om skriftlig leieavtale er riktig?", "Which statement about a written tenancy agreement is correct?"),
            ("En utleier vil bare avtale muntlig. Hva bør du tenke på?", "A landlord wants only an oral agreement. What should you consider?"),
            ("Hvorfor er depositum og oppsigelsestid viktig å forstå?", "Why is it important to understand the deposit and notice period?"),
        ],
    },
    {
        "correct": ("Norge har høye levekostnader sammenliknet med mange land", "Norway has high living costs compared with many countries"),
        "wrongs": [
            ("Levekostnader i Norge er alltid de laveste i verden", "Living costs in Norway are always the lowest in the world"),
            ("Strøm og forsikring er aldri tilleggskostnader", "Electricity and insurance are never extra costs"),
            ("Boliger har ingen kostnader utover lommepenger", "Homes have no costs beyond pocket money"),
        ],
        "exp": (
            "Norge har høye levekostnader sammenliknet med mange land, og mange husstander har to inntekter. Strøm, internett og forsikring er typiske tilleggskostnader.",
            "Norway has high living costs compared with many countries, and many households have two incomes. Electricity, internet, and insurance are typical extra costs.",
        ),
        "stems": [
            ("Hva kjennetegner levekostnader i Norge som prinsipp?", "What characterises living costs in Norway as a principle?"),
            ("Hvilken påstand om levekostnader er riktig?", "Which statement about living costs is correct?"),
            ("Du planlegger budsjett som nyankommen. Hva bør du forvente?", "You plan a budget as a newcomer. What should you expect?"),
            ("Hvorfor har mange husstander to inntekter?", "Why do many households have two incomes?"),
        ],
    },
    {
        "correct": ("Norsk språk åpner dører til arbeid, utdanning og sosialt liv", "Norwegian opens doors to work, education, and social life"),
        "wrongs": [
            ("Norsk språk er uten betydning for jobb og skole", "Norwegian has no importance for work and school"),
            ("Bare engelsk er tillatt i alle offentlige tjenester uten unntak", "Only English is allowed in all public services with no exceptions"),
            ("Språkopplæring er forbudt for nyankomne", "Language training is banned for newcomers"),
        ],
        "exp": (
            "Norsk språk åpner dører til arbeid, utdanning og sosialt liv. Mange har rett eller plikt til opplæring i norsk og samfunnskunnskap etter regelverket.",
            "Norwegian opens doors to work, education, and social life. Many people have a right or a duty to Norwegian language and social studies training under the rules.",
        ),
        "stems": [
            ("Hvorfor er norsk språk viktig for mange nyankomne?", "Why is the Norwegian language important for many newcomers?"),
            ("Hvilken påstand om norsk språk og integrering er riktig?", "Which statement about Norwegian language and integration is correct?"),
            ("Du vil inn i arbeidslivet. Hva kan språket hjelpe med?", "You want to enter working life. How can the language help?"),
            ("Hva kan norskopplæring gi tilgang til?", "What can Norwegian language training give access to?"),
        ],
    },
    {
        "correct": ("Introduksjonsprogram kan omfatte språk, samfunnskunnskap og tiltak mot arbeid", "An introduction programme may include language, social studies, and measures toward work"),
        "wrongs": [
            ("Introduksjonsprogram erstatter all oppholdstillatelse uten søknad", "An introduction programme replaces all residence permits with no application"),
            ("Programmet er bare en ferie uten opplæring", "The programme is only a holiday with no training"),
            ("Introduksjon gjelder bare turister på cruise", "Introduction applies only to tourists on a cruise"),
        ],
        "exp": (
            "Introduksjonsprogram kan omfatte språk, samfunnskunnskap og tiltak mot arbeid eller utdanning. Reglene avhenger av oppholdsgrunnlag og alder.",
            "An introduction programme may include language, social studies, and measures toward work or education. Rules depend on residence basis and age.",
        ),
        "stems": [
            ("Hva kan et introduksjonsprogram inneholde?", "What can an introduction programme include?"),
            ("Hvilken påstand om introduksjonsprogram er riktig?", "Which statement about the introduction programme is correct?"),
            ("En nyankommen får tilbud om introduksjon. Hva er typisk innhold?", "A newcomer is offered introduction training. What is typical content?"),
            ("Hva kan introduksjonsopplæring rette seg mot, i tillegg til språk?", "What can introduction training aim toward, in addition to language?"),
        ],
    },
    {
        "correct": ("Rettigheter og plikter avhenger av oppholdsgrunnlag", "Rights and duties depend on residence basis"),
        "wrongs": [
            ("Alle har identiske rettigheter uansett opphold, uten unntak", "Everyone has identical rights regardless of residence, with no exceptions"),
            ("Oppholdsgrunnlag betyr ingenting for rettigheter", "Residence basis means nothing for rights"),
            ("Bare turistvisum gir alle velferdsrettigheter automatisk", "Only a tourist visa automatically gives all welfare rights"),
        ],
        "exp": (
            "Rettigheter og plikter avhenger av oppholdsgrunnlag og alder. Sjekk offisielle kilder for din situasjon.",
            "Rights and duties depend on residence basis and age. Check official sources for your situation.",
        ),
        "stems": [
            ("Hva avhenger rettigheter og plikter blant annet av?", "What do rights and duties depend on, among other things?"),
            ("Hvilken påstand om oppholdsgrunnlag er riktig?", "Which statement about residence basis is correct?"),
            ("To personer har ulik oppholdstillatelse. Hva kan gjelde?", "Two people have different residence permits. What can apply?"),
            ("Hvorfor er det viktig å kjenne sitt oppholdsgrunnlag?", "Why is it important to know your residence basis?"),
        ],
    },
    {
        "correct": ("Sjekk offisielle kilder som IMDi, UDI og kommunen", "Check official sources such as IMDi, UDI, and the municipality"),
        "wrongs": [
            ("Stol bare på betalte agenter som lover snarveier", "Trust only paid agents who promise shortcuts"),
            ("Unngå alle offentlige nettsider", "Avoid all public websites"),
            ("Bruk bare anonyme chattegrupper som eneste kilde", "Use only anonymous chat groups as the only source"),
        ],
        "exp": (
            "Reglene avhenger av din situasjon. Sjekk IMDi, UDI og kommunen. Vær kritisk til betalte agenter som lover snarveier.",
            "The rules depend on your situation. Check IMDi, UDI, and the municipality. Be critical of paid agents who promise shortcuts.",
        ),
        "stems": [
            ("Hvor bør du sjekke regler om opphold og introduksjon?", "Where should you check rules on residence and introduction?"),
            ("Hvilken påstand om offisielle kilder for nyankomne er riktig?", "Which statement about official sources for newcomers is correct?"),
            ("Noen lover rask oppholdstillatelse mot høy betaling uten papirer. Hva bør du gjøre?", "Someone promises a fast residence permit for high pay with no papers. What should you do?"),
            ("Hvorfor er offisielle kilder bedre enn uoffisielle løfter?", "Why are official sources better than unofficial promises?"),
        ],
    },
    {
        "correct": ("IMDi er en relevant etat for integrering på overordnet nivå", "IMDi is a relevant agency for integration at a high level"),
        "wrongs": [
            ("IMDi utsteder alle pass i stedet for politiet", "IMDi issues all passports instead of the police"),
            ("IMDi erstatter alle kommuner", "IMDi replaces all municipalities"),
            ("IMDi er en privat matbutikk", "IMDi is a private grocery store"),
        ],
        "exp": (
            "IMDi er en relevant etat for integrering. Sjekk IMDi, UDI og kommunen for din situasjon.",
            "IMDi is a relevant agency for integration. Check IMDi, UDI, and the municipality for your situation.",
        ),
        "stems": [
            ("Hva er IMDi relevant for?", "What is IMDi relevant for?"),
            ("Hvilken påstand om IMDi er riktig?", "Which statement about IMDi is correct?"),
            ("Du vil lese overordnet informasjon om integrering. Hvilken etat er relevant?", "You want high-level information about integration. Which agency is relevant?"),
            ("Hvem kan være aktuell ved spørsmål om introduksjon og integrering?", "Who may be relevant for questions about introduction and integration?"),
        ],
    },
    {
        "correct": ("UDI behandler blant annet oppholdstillatelse etter egne regler", "UDI handles residence permits, among other things, under its own rules"),
        "wrongs": [
            ("UDI driver all barnehage i kommunene", "UDI runs all kindergartens in the municipalities"),
            ("UDI erstatter folkeregisteret hos Skatteetaten", "UDI replaces the Population Register at the Tax Administration"),
            ("UDI har ingen rolle ved opphold", "UDI has no role in residence"),
        ],
        "exp": (
            "Oppholdstillatelse, statsborgerskap og familiegjenforening følger egne regler hos UDI. Leksjonen erstatter ikke juridisk rådgivning.",
            "Residence permits, citizenship, and family immigration follow separate rules at UDI. The lesson does not replace legal advice.",
        ),
        "stems": [
            ("Hva er UDI blant annet ansvarlig for?", "What is UDI responsible for, among other things?"),
            ("Hvilken påstand om UDI er riktig?", "Which statement about UDI is correct?"),
            ("Du har spørsmål om oppholdstillatelse. Hvilken etat er mest relevant?", "You have questions about a residence permit. Which agency is most relevant?"),
            ("Hvor følger saker om opphold og statsborgerskap egne regler?", "Where do cases on residence and citizenship follow their own rules?"),
        ],
    },
    {
        "correct": ("En bankkonto krever vanligvis norsk identifikasjonsnummer", "A bank account usually requires a Norwegian identity number"),
        "wrongs": [
            ("Bankkonto krever aldri identifikasjon", "A bank account never requires identification"),
            ("Lønn utbetales alltid bare kontant uten konto", "Wages are always paid only in cash with no account"),
            ("Digitale betalinger er uvanlige i Norge", "Digital payments are unusual in Norway"),
        ],
        "exp": (
            "Bankkonto krever vanligvis norsk identifikasjonsnummer. Lønn og ytelser utbetales som regel til konto. Digitale betalinger er svært vanlige.",
            "A bank account usually requires a Norwegian identity number. Wages and benefits are normally paid into an account. Digital payments are very common.",
        ),
        "stems": [
            ("Hva kreves vanligvis for å åpne bankkonto i Norge?", "What is usually required to open a bank account in Norway?"),
            ("Hvilken påstand om bank og identifikasjonsnummer er riktig?", "Which statement about banks and identity numbers is correct?"),
            ("Du vil åpne konto i en norsk bank. Hva kreves vanligvis?", "You want to open an account in a Norwegian bank. What is usually required?"),
            ("Hvorfor er identifikasjonsnummer viktig for bank?", "Why is an identity number important for banking?"),
        ],
    },
    {
        "correct": ("Det er vanlig at både kvinner og menn deltar i arbeidslivet", "It is common for both women and men to take part in working life"),
        "wrongs": [
            ("Bare menn forventes å jobbe", "Only men are expected to work"),
            ("Kvinner har forbud mot lønnet arbeid", "Women are banned from paid work"),
            ("Offentlige ansatte kan fritt forskjellsbehandle etter kjønn", "Public employees may freely treat people differently by gender"),
        ],
        "exp": (
            "Punktlighet, likeverd og respekt for lover er sterke forventninger. Det er vanlig at både kvinner og menn deltar i arbeidslivet. Offentlige ansatte skal behandle folk likt.",
            "Punctuality, equality, and respect for the law are strong expectations. It is common for both women and men to take part in working life. Public employees must treat people equally.",
        ),
        "stems": [
            ("Hva er vanlig for kvinner og menn i arbeidslivet?", "What is common for women and men in working life?"),
            ("Hvilken påstand om likeverd i hverdagen er riktig?", "Which statement about equality in everyday life is correct?"),
            ("Du møter kolleger av begge kjønn på jobb. Hva er en vanlig norm?", "You meet colleagues of both genders at work. What is a common norm?"),
            ("Hvorfor forventes likebehandling av offentlige ansatte?", "Why is equal treatment expected of public employees?"),
        ],
    },
    {
        "correct": ("Du kan klage på mange offentlige vedtak etter faste regler", "You can appeal many public decisions under set rules"),
        "wrongs": [
            ("Offentlige vedtak kan aldri påklages", "Public decisions can never be appealed"),
            ("Klage er bare tillatt for turister", "Appeals are allowed only for tourists"),
            ("Du må true saksbehandler for å få klage", "You must threaten the case officer to get an appeal"),
        ],
        "exp": (
            "Du kan klage på mange offentlige vedtak etter faste regler.",
            "You can appeal many public decisions under set rules.",
        ),
        "stems": [
            ("Hva kan du ofte gjøre hvis du er uenig i et offentlig vedtak?", "What can you often do if you disagree with a public decision?"),
            ("Hvilken påstand om klage på vedtak er riktig?", "Which statement about appealing a decision is correct?"),
            ("Kommunen gir et avslag du mener er feil. Hva kan være neste steg?", "The municipality gives a refusal you believe is wrong. What may be the next step?"),
            ("Hvorfor finnes det klageordninger?", "Why do appeal procedures exist?"),
        ],
    },
    {
        "correct": ("Punktlighet, likeverd og respekt for lover er sterke forventninger", "Punctuality, equality, and respect for the law are strong expectations"),
        "wrongs": [
            ("Lover gjelder bare hvis du har lyst", "Laws apply only if you feel like it"),
            ("Punktlighet har ingen verdi i arbeid og skole", "Punctuality has no value at work and school"),
            ("Likeverd gjelder aldri i møte med offentlige ansatte", "Equality never applies when meeting public employees"),
        ],
        "exp": (
            "Punktlighet, likeverd og respekt for lover er sterke forventninger i hverdagen.",
            "Punctuality, equality, and respect for the law are strong expectations in everyday life.",
        ),
        "stems": [
            ("Hvilke normer er sterke i norsk hverdag?", "Which norms are strong in everyday Norwegian life?"),
            ("Hvilken påstand om forventninger i hverdagen er riktig?", "Which statement about everyday expectations is correct?"),
            ("Du kommer for sent uten avtale flere ganger. Hva kan arbeidsgiver forvente?", "You arrive late without agreement several times. What may the employer expect?"),
            ("Hvorfor er respekt for lover viktig når du er ny i Norge?", "Why is respect for the law important when you are new in Norway?"),
        ],
    },
    {
        "correct": ("Registrer deg hos fastlege og finn lokale tjenester", "Register with a GP and find local services"),
        "wrongs": [
            ("Unngå all kontakt med kommune og helse", "Avoid all contact with the municipality and health services"),
            ("Fastlege finnes bare for turister", "GPs exist only for tourists"),
            ("Skole og barnehage trenger du aldri å finne", "You never need to find school or kindergarten"),
        ],
        "exp": (
            "Når du er ny, er det lurt å registrere deg hos fastlege, finne nærmeste skole eller barnehage, og lære lokale ordninger. Kommunen og frivillige kan tilby veiledning.",
            "When you are new, it helps to register with a GP, find the nearest school or kindergarten, and learn local arrangements. The municipality and volunteers can offer guidance.",
        ),
        "stems": [
            ("Hva er lurt å gjøre tidlig når du er ny i en kommune?", "What is wise to do early when you are new in a municipality?"),
            ("Hvilken påstand om å etablere seg lokalt er riktig?", "Which statement about settling in locally is correct?"),
            ("Familien er nettopp flyttet. Hva er et praktisk første steg for helse?", "The family has just moved. What is a practical first step for health?"),
            ("Hvorfor bør nyankomne kjenne nærmiljøets tjenester?", "Why should newcomers know local services?"),
        ],
    },
    {
        "correct": ("Kjenn hvilken kommune du bor i, og bruk nettsider eller servicesenter", "Know which municipality you live in, and use its website or service centre"),
        "wrongs": [
            ("Kommunen din har ingen betydning for tjenester", "Your municipality has no importance for services"),
            ("Bare fylket håndterer barnehage og sosialhjelp", "Only the county handles kindergarten and social assistance"),
            ("Du trenger aldri å vite hvor du er folkeregistrert", "You never need to know where you are registered"),
        ],
        "exp": (
            "Du bør vite hvilken kommune du bor i, og bruke kommunens nettsider eller servicesenter.",
            "Know which municipality you live in, and use its website or service centre.",
        ),
        "stems": [
            ("Hva bør du vite om kommunen du bor i?", "What should you know about the municipality you live in?"),
            ("Hvilken påstand om kontakt med kommunen er riktig?", "Which statement about contacting the municipality is correct?"),
            ("Du trenger lokale tjenester. Hva er et godt første steg?", "You need local services. What is a good first step?"),
            ("Hvorfor er kommunens nettsider nyttige for nyankomne?", "Why are the municipality’s web pages useful for newcomers?"),
        ],
    },
]
