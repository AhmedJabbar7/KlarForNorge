"""25 exam-stable facts × 4 stems = 100 questions for school-education."""

FACTS = [
    {
        "correct": ("Ti år (1.–10. trinn)", "Ten years (years 1–10)"),
        "wrongs": [
            ("Tolv år", "Twelve years"),
            ("Åtte år", "Eight years"),
            ("Bare sju år barneskole", "Only seven years of primary school"),
        ],
        "exp": (
            "Grunnskolen er tiårig: barneskole 1.–7. trinn og ungdomsskole 8.–10. trinn.",
            "Compulsory school lasts ten years: primary years 1–7 and lower secondary years 8–10.",
        ),
        "stems": [
            ("Hvor lang er den norske grunnskolen?", "How long is Norwegian compulsory school?"),
            ("Hvilken påstand om lengden på grunnskolen er riktig?", "Which statement about the length of compulsory school is correct?"),
            ("Et barn fullfører 10. trinn. Hvor lang grunnskoleopplæring har barnet da hatt?", "A child finishes year 10. How long has their compulsory schooling lasted?"),
            ("Grunnskolen i Norge består av hvor mange år?", "How many years does compulsory school in Norway consist of?"),
        ],
    },
    {
        "correct": ("Både rett og plikt", "Both a right and a duty"),
        "wrongs": [
            ("Bare en rett, ikke plikt", "Only a right, not a duty"),
            ("Bare en plikt for norske statsborgere", "Only a duty for Norwegian citizens"),
            ("Valgfritt for alle barn", "Optional for all children"),
        ],
        "exp": (
            "Barn har både rett og plikt til grunnskoleopplæring.",
            "Children have both a right and a duty to compulsory education.",
        ),
        "stems": [
            ("Hva gjelder for barns rett og plikt til grunnskole?", "What applies to children's right and duty to compulsory school?"),
            ("Hvordan beskrives barns forhold til grunnskoleopplæring?", "How is children's relationship to compulsory education described?"),
            ("Kan foreldre fritt velge at barnet ikke skal gå på grunnskole?", "May parents freely choose that a child will not attend compulsory school?"),
            ("Hvilken påstand om opplæringsplikt er riktig?", "Which statement about the duty to attend school is correct?"),
        ],
    },
    {
        "correct": ("Den er gratis", "It is free"),
        "wrongs": [
            ("Bare norske borgere får gå gratis", "Only Norwegian citizens attend for free"),
            ("Den koster det samme som universitet", "It costs the same as university"),
            ("Foreldre betaler skolepenger til kommunen", "Parents pay tuition to the municipality"),
        ],
        "exp": (
            "Offentlig grunnskole er gratis.",
            "Public primary and lower secondary school is free.",
        ),
        "stems": [
            ("Hva er sant om grunnskolen i Norge?", "What is true about primary school in Norway?"),
            ("Må familier betale skolepenger for offentlig barneskole?", "Must families pay tuition for public primary school?"),
            ("Hvilken påstand om kostnad ved offentlig grunnskole er riktig?", "Which statement about the cost of public compulsory school is correct?"),
            ("Offentlig grunnskole i Norge er i hovedsak:", "Public compulsory school in Norway is mainly:"),
        ],
    },
    {
        "correct": ("1.–7. trinn", "Years 1–7"),
        "wrongs": [
            ("1.–10. trinn", "Years 1–10"),
            ("8.–10. trinn", "Years 8–10"),
            ("1.–13. trinn", "Years 1–13"),
        ],
        "exp": (
            "Barneskolen er 1.–7. trinn. Ungdomsskolen er 8.–10. trinn.",
            "Primary school is years 1–7. Lower secondary school is years 8–10.",
        ),
        "stems": [
            ("Hvilke trinn inngår i barneskolen?", "Which years are part of primary school?"),
            ("Hva dekker barneskolen i det norske systemet?", "What does primary school cover in the Norwegian system?"),
            ("Et barn går i 6. klasse. Hvilken del av grunnskolen er det?", "A child is in year 6. Which part of compulsory school is that?"),
            ("Hvilken påstand om barneskolen er riktig?", "Which statement about primary school is correct?"),
        ],
    },
    {
        "correct": ("8.–10. trinn", "Years 8–10"),
        "wrongs": [
            ("1.–7. trinn", "Years 1–7"),
            ("11.–13. trinn", "Years 11–13"),
            ("Bare 10. trinn", "Year 10 only"),
        ],
        "exp": (
            "Ungdomsskolen er de tre siste årene av grunnskolen, 8.–10. trinn.",
            "Lower secondary school is the last three years of compulsory school, years 8–10.",
        ),
        "stems": [
            ("Hvilke trinn inngår i ungdomsskolen?", "Which years are part of lower secondary school?"),
            ("Når starter ungdomsskolen vanligvis?", "When does lower secondary school usually start?"),
            ("Et barn går i 9. klasse. Hvilken del av grunnskolen er det?", "A child is in year 9. Which part of compulsory school is that?"),
            ("Hvilken påstand om ungdomsskolen er riktig?", "Which statement about lower secondary school is correct?"),
        ],
    },
    {
        "correct": ("Det året de fyller seks", "The year they turn six"),
        "wrongs": [
            ("Det året de fyller fire", "The year they turn four"),
            ("Det året de fyller åtte", "The year they turn eight"),
            ("Når foreldrene selv velger, uten alder", "Whenever parents choose, with no age rule"),
        ],
        "exp": (
            "Barn starter vanligvis på skolen det året de fyller seks.",
            "Children usually start school the year they turn six.",
        ),
        "stems": [
            ("Når starter barn vanligvis på skolen i Norge?", "When do children usually start school in Norway?"),
            ("Hvilken alder er vanlig skolestart?", "What age is the usual school start?"),
            ("Et barn fyller seks år i 2026. Når starter barnet vanligvis på skolen?", "A child turns six in 2026. When do they usually start school?"),
            ("Hvilken påstand om skolestart er riktig?", "Which statement about starting school is correct?"),
        ],
    },
    {
        "correct": ("Kommunen", "The municipality"),
        "wrongs": [
            ("Stortinget alene", "The Storting alone"),
            ("Fylkeskommunen", "The county authority"),
            ("NAV", "NAV"),
        ],
        "exp": (
            "Kommunen har ansvar for barnehage og grunnskole. Fylkeskommunen har ansvar for videregående.",
            "The municipality is responsible for kindergarten and compulsory school. The county authority is responsible for upper secondary school.",
        ),
        "stems": [
            ("Hvem har hovedansvar for barnehage og grunnskole?", "Who has main responsibility for kindergarten and compulsory school?"),
            ("Hvilket forvaltningsnivå driver vanligvis barneskolen?", "Which level of government usually runs primary school?"),
            ("Du lurer på barnehageplass. Hvem har ansvaret for tilbudet?", "You need a kindergarten place. Who is responsible for provision?"),
            ("Hvilken påstand om ansvar for grunnskole er riktig?", "Which statement about responsibility for compulsory school is correct?"),
        ],
    },
    {
        "correct": ("Fylkeskommunen", "The county authority"),
        "wrongs": [
            ("Bare kommunen", "The municipality only"),
            ("Lånekassen", "Lånekassen"),
            ("Politiet", "The police"),
        ],
        "exp": (
            "Fylkeskommunen har ansvar for videregående opplæring.",
            "The county authority is responsible for upper secondary education.",
        ),
        "stems": [
            ("Hvem har hovedansvar for videregående opplæring?", "Who has main responsibility for upper secondary education?"),
            ("Hvilket forvaltningsnivå driver vanligvis videregående skoler?", "Which level of government usually runs upper secondary schools?"),
            ("En 16-åring skal søke videregående. Hvem har ansvaret for tilbudet?", "A 16-year-old will apply to upper secondary school. Who is responsible for the provision?"),
            ("Hvilken påstand om ansvar for videregående skole er riktig?", "Which statement about responsibility for upper secondary school is correct?"),
        ],
    },
    {
        "correct": ("Den er i hovedsak gratis", "It is mainly free"),
        "wrongs": [
            ("Den koster like mye som privatskole i utlandet", "It costs as much as a private school abroad"),
            ("Bare elever med statsborgerskap går gratis", "Only pupils with citizenship attend for free"),
            ("Alle må betale skolepenger til fylket", "Everyone must pay tuition to the county"),
        ],
        "exp": (
            "Offentlig videregående opplæring er i hovedsak gratis.",
            "Public upper secondary education is mainly free.",
        ),
        "stems": [
            ("Hva er sant om offentlig videregående skole og betaling?", "What is true about public upper secondary school and payment?"),
            ("Må elever vanligvis betale skolepenger i offentlig videregående?", "Must pupils usually pay tuition in public upper secondary school?"),
            ("Hvilken påstand om kostnad ved offentlig videregående er riktig?", "Which statement about the cost of public upper secondary school is correct?"),
            ("Offentlig videregående opplæring i Norge er:", "Public upper secondary education in Norway is:"),
        ],
    },
    {
        "correct": ("Studieforberedende og yrkesfaglige løp", "General studies and vocational programmes"),
        "wrongs": [
            ("Bare universitetsspor fra 8. trinn", "Only a university track from year 8"),
            ("Bare militær utdanning", "Only military education"),
            ("Bare privatkurs uten valg", "Only private courses with no choice"),
        ],
        "exp": (
            "Etter grunnskolen velger elevene mellom studieforberedende og yrkesfaglige løp.",
            "After compulsory school, pupils choose between general studies and vocational programmes.",
        ),
        "stems": [
            ("Hvilke hovedtyper løp finnes i videregående opplæring?", "What are the main types of programmes in upper secondary education?"),
            ("Hva velger elever mellom etter grunnskolen?", "What do pupils choose between after compulsory school?"),
            ("En ungdom er ferdig med 10. trinn. Hva slags videregående løp er vanlige?", "A young person has finished year 10. What kinds of upper secondary programmes are common?"),
            ("Hvilken påstand om videregående programtyper er riktig?", "Which statement about upper secondary programme types is correct?"),
        ],
    },
    {
        "correct": ("Fagbrev og arbeid, med veier videre", "A trade certificate and work, with pathways onwards"),
        "wrongs": [
            ("Bare arbeid uten opplæring", "Work only, with no training"),
            ("Automatisk doktorgrad", "An automatic doctorate"),
            ("Forbud mot videre utdanning", "A ban on further education"),
        ],
        "exp": (
            "Yrkesfag leder ofte til fagbrev og arbeid, men kan også gi veier til høyere utdanning.",
            "Vocational programmes often lead to a trade certificate and work, and can also lead on to higher education.",
        ),
        "stems": [
            ("Hva leder yrkesfaglige løp ofte til?", "What do vocational programmes often lead to?"),
            ("Hva er et vanlig mål med yrkesfag?", "What is a common aim of vocational programmes?"),
            ("En elev velger yrkesfag. Hva er en typisk utgang?", "A pupil chooses a vocational programme. What is a typical outcome?"),
            ("Hvilken påstand om yrkesfag er riktig?", "Which statement about vocational programmes is correct?"),
        ],
    },
    {
        "correct": ("Generell studiekompetanse til universitet og høyskole", "General university admissions certification"),
        "wrongs": [
            ("Bare rett til dagpenger", "Only a right to unemployment benefit"),
            ("Automatisk jobb i kommunen", "An automatic municipal job"),
            ("Forbud mot høyere utdanning", "A ban on higher education"),
        ],
        "exp": (
            "Studieforberedende gir vanligvis generell studiekompetanse til universitet og høyskole.",
            "General studies typically give university admissions certification for universities and university colleges.",
        ),
        "stems": [
            ("Hva gir studieforberedende videregående vanligvis?", "What does the general-studies upper secondary programme usually give?"),
            ("Hvilken kompetanse trengs ofte for å søke universitet?", "What qualification is often needed to apply to university?"),
            ("En elev vil studere på universitet. Hvilket videregående løp gir vanligvis studiekompetanse?", "A pupil wants to study at university. Which upper secondary path usually gives admissions certification?"),
            ("Hvilken påstand om studieforberedende løp er riktig?", "Which statement about general-studies programmes is correct?"),
        ],
    },
    {
        "correct": ("Vanligvis ikke høye skolepenger, men semesteravgift og levekostnader", "Usually not high tuition, but a semester fee and living costs"),
        "wrongs": [
            ("Alltid dyre skolepenger som i mange andre land", "Always high tuition as in many other countries"),
            ("Helt uten noen avgifter eller bokostnader", "With no fees or living costs at all"),
            ("Gratis bolig til alle studenter", "Free housing for all students"),
        ],
        "exp": (
            "Offentlige universiteter og høyskoler har vanligvis ikke høye skolepenger, men studentene betaler semesteravgift og dekker egne bokostnader.",
            "Public universities and university colleges usually do not charge high tuition, but students pay a semester fee and cover living costs.",
        ),
        "stems": [
            ("Hva er typisk for kostnadene ved offentlig høyere utdanning?", "What is typical of the costs of public higher education?"),
            ("Betaler studenter vanligvis høye skolepenger ved offentlige universiteter?", "Do students usually pay high tuition at public universities?"),
            ("Du starter på en offentlig høyskole. Hva må du vanligvis regne med å betale?", "You start at a public university college. What should you usually expect to pay?"),
            ("Hvilken påstand om høyere utdanning og penger er riktig?", "Which statement about higher education and money is correct?"),
        ],
    },
    {
        "correct": ("Statens lånekasse for utdanning (Lånekassen)", "The Norwegian State Educational Loan Fund (Lånekassen)"),
        "wrongs": [
            ("Bare private banker uten statlig ordning", "Only private banks with no state scheme"),
            ("Kommunens barnevern", "The municipal child welfare service"),
            ("Politiet", "The police"),
        ],
        "exp": (
            "Mange studenter får støtte gjennom Lånekassen.",
            "Many students receive support through Lånekassen.",
        ),
        "stems": [
            ("Hva er Lånekassen?", "What is Lånekassen?"),
            ("Hvor kan studenter søke statlig utdanningsstøtte?", "Where can students apply for state education support?"),
            ("En student trenger lån og stipend til utdanning. Hvilken etat er mest relevant?", "A student needs a loan and grant for education. Which agency is most relevant?"),
            ("Hvilken påstand om Lånekassen er riktig?", "Which statement about Lånekassen is correct?"),
        ],
    },
    {
        "correct": ("De finnes, men er et mindretall", "They exist, but they are a minority"),
        "wrongs": [
            ("De fleste barn går på privatskole", "Most children attend private school"),
            ("Private skoler er forbudt", "Private schools are banned"),
            ("Det finnes bare privatskoler", "There are only private schools"),
        ],
        "exp": (
            "De fleste barn går på offentlig skole nær der de bor. Private skoler finnes, men er et mindretall.",
            "Most children attend a public school near where they live. Private schools exist, but they are a minority.",
        ),
        "stems": [
            ("Hva er sant om private skoler i Norge?", "What is true about private schools in Norway?"),
            ("Hvor går de fleste barn på skole?", "Where do most children go to school?"),
            ("En familie lurer på om nesten alle skoler er private. Hva er riktig?", "A family wonders whether almost all schools are private. What is correct?"),
            ("Hvilken påstand om offentlig og privat skole er riktig?", "Which statement about public and private school is correct?"),
        ],
    },
    {
        "correct": ("Rett til tilpasset opplæring", "A right to adapted education"),
        "wrongs": [
            ("Ingen rett til ekstra støtte", "No right to extra support"),
            ("Støtte bare mot full betaling", "Support only if they pay in full"),
            ("Automatisk flytting til privatskole", "Automatic transfer to a private school"),
        ],
        "exp": (
            "Elever som trenger ekstra støtte, har rett til tilpasset opplæring.",
            "Pupils who need extra support have a right to adapted education.",
        ),
        "stems": [
            ("Hva har elever som trenger ekstra støtte rett til?", "What right do pupils who need extra support have?"),
            ("Hva betyr tilpasset opplæring i skolen?", "What does adapted education mean in school?"),
            ("Et barn sliter faglig. Hva har barnet krav på i norsk skole?", "A child is struggling academically. What is the child entitled to in Norwegian school?"),
            ("Hvilken påstand om tilpasset opplæring er riktig?", "Which statement about adapted education is correct?"),
        ],
    },
    {
        "correct": ("At flest mulig går på nærskolen, med tilrettelegging", "That as many as possible attend their local school, with adaptation"),
        "wrongs": [
            ("At de fleste barn med behov må gå på egne spesialskoler", "That most children with needs must attend separate special schools"),
            ("At skolen kan nekte alle med funksjonsnedsettelse", "That the school may refuse everyone with a disability"),
            ("At inkludering ikke er et mål", "That inclusion is not a goal"),
        ],
        "exp": (
            "Målet er en inkluderende skole. Egne spesialskoler er ikke normen for de fleste; flest mulig skal gå på nærskolen.",
            "The goal is an inclusive school. Separate special schools are not the norm for most children; as many as possible should attend their local school.",
        ),
        "stems": [
            ("Hva er målet for elever med funksjonsnedsettelse i skolen?", "What is the goal for pupils with disabilities in school?"),
            ("Er egne spesialskoler det vanlige for de fleste barn med behov?", "Are separate special schools the usual path for most children with needs?"),
            ("Et barn har nedsatt funksjonsevne. Hva er hovedlinjen i norsk skole?", "A child has a disability. What is the main approach in Norwegian school?"),
            ("Hvilken påstand om inkluderende skole er riktig?", "Which statement about inclusive schooling is correct?"),
        ],
    },
    {
        "correct": ("Fra 1 til 6, der 6 er best", "From 1 to 6, where 6 is best"),
        "wrongs": [
            ("Fra A til F som i noen andre land, uten tall", "From A to F as in some other countries, with no numbers"),
            ("Bare godkjent eller ikke godkjent i ungdomsskolen", "Only pass or fail in lower secondary school"),
            ("Fra 0 til 100 poeng som eneste skala", "From 0 to 100 points as the only scale"),
        ],
        "exp": (
            "Karakterer gis vanligvis fra ungdomsskolen. Skalaen går fra 1 til 6, der 6 er best.",
            "Grades are usually given from lower secondary school. The scale runs from 1 to 6, where 6 is best.",
        ),
        "stems": [
            ("Hvordan er karakterskalaen i ungdomsskolen?", "What is the grade scale in lower secondary school?"),
            ("Hvilken karakter er best på skalaen 1–6?", "Which grade is best on the 1–6 scale?"),
            ("En elev får karakteren 6. Hva betyr det?", "A pupil gets grade 6. What does that mean?"),
            ("Hvilken påstand om karakterer i grunnskolen er riktig?", "Which statement about grades in compulsory school is correct?"),
        ],
    },
    {
        "correct": ("Vanligvis fra ungdomsskolen", "Usually from lower secondary school"),
        "wrongs": [
            ("Alltid med tallkarakter fra 1. trinn", "Always with numbered grades from year 1"),
            ("Aldri i offentlig skole", "Never in public school"),
            ("Bare på universitetet", "Only at university"),
        ],
        "exp": (
            "Karakterer gis vanligvis fra ungdomsskolen, ikke fra første klasse.",
            "Grades are usually given from lower secondary school, not from the first year.",
        ),
        "stems": [
            ("Når gis det vanligvis tallkarakterer i grunnskolen?", "When are numbered grades usually given in compulsory school?"),
            ("Får barn i 2. klasse vanligvis karakterer fra 1 til 6?", "Do children in year 2 usually get grades from 1 to 6?"),
            ("Hvilken påstand om når karakterer gis er riktig?", "Which statement about when grades are given is correct?"),
            ("Tallkarakterer i grunnskolen starter vanligvis:", "Numbered grades in compulsory school usually start:"),
        ],
    },
    {
        "correct": ("Foreldre skal følge opp og samarbeide med skolen", "Parents should follow up and cooperate with the school"),
        "wrongs": [
            ("Skolen skal aldri kontakte hjemmet", "The school should never contact the home"),
            ("Bare skolen har ansvar, ikke foreldre", "Only the school is responsible, not parents"),
            ("Samarbeid er forbudt", "Cooperation is banned"),
        ],
        "exp": (
            "Foreldre forventes å følge opp barnas skolegang og samarbeide med skolen.",
            "Parents are expected to follow up on schooling and cooperate with the school.",
        ),
        "stems": [
            ("Hva forventes av foreldre når det gjelder skolen?", "What is expected of parents regarding school?"),
            ("Hva menes med skole–hjem-samarbeid?", "What does school–home cooperation mean?"),
            ("En lærer kaller inn til foreldremøte. Hva er poenget i norsk skole?", "A teacher invites parents to a meeting. What is the point in Norwegian school?"),
            ("Hvilken påstand om foreldre og skole er riktig?", "Which statement about parents and school is correct?"),
        ],
    },
    {
        "correct": ("Elevråd og medbestemmelse", "A pupil council and co-determination"),
        "wrongs": [
            ("At elever ikke skal ha noen stemme", "That pupils should have no say"),
            ("At bare rektor bestemmer uten elevinnspill", "That only the head teacher decides with no pupil input"),
            ("At demokrati ikke hører hjemme i skolen", "That democracy does not belong in school"),
        ],
        "exp": (
            "Skolen skal bygge demokratisk deltakelse gjennom blant annet elevråd og medbestemmelse.",
            "School should build democratic participation through pupil councils and co-determination, among other things.",
        ),
        "stems": [
            ("Hvordan øver skolen ofte demokrati i praksis?", "How does school often practise democracy?"),
            ("Hva er et elevråd?", "What is a pupil council?"),
            ("Elever vil påvirke skolemiljøet. Hvilken ordning er vanlig?", "Pupils want to influence the school environment. Which arrangement is common?"),
            ("Hvilken påstand om demokrati i skolen er riktig?", "Which statement about democracy in school is correct?"),
        ],
    },
    {
        "correct": ("Kunnskap og kritisk tenkning, ikke forkynnelse", "Knowledge and critical thinking, not preaching"),
        "wrongs": [
            ("Skolen skal omvende alle til én religion", "The school should convert everyone to one religion"),
            ("Religionsundervisning er alltid forbudt", "Religious education is always banned"),
            ("Ingen regler om fritak finnes", "No exemption rules exist"),
        ],
        "exp": (
            "Det finnes religions- og livssynsundervisning med regler for fritak. Skolen skal ikke drive forkynnelse.",
            "Religion and ethics teaching exists, with rules for exemption. School must not preach.",
        ),
        "stems": [
            ("Hva er skolens rolle i religions- og livssynsundervisning?", "What is the school's role in religion and ethics teaching?"),
            ("Skal skolen forkynne en bestemt religion?", "Should the school preach a particular religion?"),
            ("En familie vil ha fritak fra deler av livssynsundervisningen. Hva gjelder i hovedsak?", "A family wants exemption from parts of ethics teaching. What generally applies?"),
            ("Hvilken påstand om religion i skolen er riktig?", "Which statement about religion in school is correct?"),
        ],
    },
    {
        "correct": ("De kan ha rett til opplæring for voksne", "They may have a right to adult education"),
        "wrongs": [
            ("De har aldri rett til mer opplæring", "They never have a right to more education"),
            ("Bare barn kan få grunnskole", "Only children can get compulsory education"),
            ("Voksne må alltid betale full pris uten rettigheter", "Adults must always pay full price with no rights"),
        ],
        "exp": (
            "Voksne som mangler grunnskole eller videregående, kan ha rett til opplæring for voksne. Kommuner og fylkeskommuner har roller her.",
            "Adults who lack compulsory or upper secondary education may have a right to adult education. Municipalities and county authorities have roles here.",
        ),
        "stems": [
            ("Hva kan gjelde for voksne som mangler grunnskole eller videregående?", "What may apply to adults who lack compulsory or upper secondary education?"),
            ("Finnes det opplæring for voksne i Norge?", "Does adult education exist in Norway?"),
            ("En voksen innvandrer mangler videregående. Hva kan være aktuelt?", "An adult immigrant lacks upper secondary education. What may be relevant?"),
            ("Hvilken påstand om voksenopplæring er riktig?", "Which statement about adult education is correct?"),
        ],
    },
    {
        "correct": ("Utdanningen kan vurderes, for eksempel via NOKUT eller fylkeskommunen", "The education can be assessed, for example via NOKUT or the county authority"),
        "wrongs": [
            ("Utenlandsk utdanning teller aldri", "Foreign education never counts"),
            ("Bare kongen kan godkjenne vitnemål", "Only the king can approve diplomas"),
            ("Det finnes ingen prosedyrer", "There are no procedures"),
        ],
        "exp": (
            "Medbrakt utdanning kan vurderes. Det finnes veier til godkjenning eller realkompetansevurdering. Sjekk NOKUT og fylkeskommunen.",
            "Prior education can be assessed. There are paths to recognition or prior-learning assessment. Check NOKUT and the county authority.",
        ),
        "stems": [
            ("Hva kan du gjøre med utdanning fra et annet land?", "What can you do with education from another country?"),
            ("Hva er NOKUT relevant for i utdanningssammenheng?", "What is NOKUT relevant for in an education context?"),
            ("Du har vitnemål fra utlandet og vil bruke det i Norge. Hva er en fornuftig neste steg?", "You have a diploma from abroad and want to use it in Norway. What is a sensible next step?"),
            ("Hvilken påstand om godkjenning av utenlandsk utdanning er riktig?", "Which statement about recognition of foreign education is correct?"),
        ],
    },
    {
        "correct": ("Likeverdig tilbud uavhengig av økonomi, kjønn eller bakgrunn", "Equal education regardless of income, gender, or background"),
        "wrongs": [
            ("Bedre skole bare til familier med høy inntekt", "Better school only for high-income families"),
            ("Gutter og jenter skal ha helt adskilte rettigheter", "Boys and girls should have completely separate rights"),
            ("Skolen kan avvise barn på grunn av bakgrunn", "The school may reject children because of background"),
        ],
        "exp": (
            "Skolen skal gi et likeverdig tilbud uavhengig av familiens økonomi, kjønn eller bakgrunn.",
            "Schools should offer equal education regardless of family income, gender, or background.",
        ),
        "stems": [
            ("Hva skal skolen gi uavhengig av familiens økonomi og bakgrunn?", "What should school provide regardless of family income and background?"),
            ("Hvilket prinsipp gjelder for likeverdig opplæring?", "Which principle applies to equal education?"),
            ("En familie har dårlig råd. Hva gjelder for barnets rett til offentlig grunnskole?", "A family has little money. What applies to the child's right to public compulsory school?"),
            ("Hvilken påstand om likeverd i skolen er riktig?", "Which statement about equality in school is correct?"),
        ],
    },
]
