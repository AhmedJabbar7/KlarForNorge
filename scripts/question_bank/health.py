"""25 exam-stable facts × 4 stems = 100 questions for health."""

FACTS = [
    {
        "correct": ("Fastlegen er vanligvis første kontakt ved vanlige helseplager", "The GP is usually the first contact for ordinary health problems"),
        "wrongs": [
            ("Man skal alltid ringe 113 først ved forkjølelse", "One should always call 113 first for a cold"),
            ("Bare sykehuset kan gi time ved vanlige plager", "Only the hospital can give an appointment for ordinary problems"),
            ("Fastlegen er bare for barn", "The GP is only for children"),
        ],
        "exp": (
            "Fastlegen er vanligvis den første du kontakter ved vanlige sykdommer og oppfølging.",
            "The GP is usually the first person you contact for ordinary illness and follow-up.",
        ),
        "stems": [
            ("Hvem er vanligvis første kontakt ved vanlige helseplager?", "Who is usually the first contact for ordinary health problems?"),
            ("Hvilken påstand om fastlegen er riktig?", "Which statement about the GP is correct?"),
            ("Du har vondt i halsen og trenger råd. Hvem kontakter du vanligvis først?", "You have a sore throat and need advice. Whom do you usually contact first?"),
            ("Hvorfor er fastlegen sentral i helsetjenesten?", "Why is the GP central in the health service?"),
        ],
    },
    {
        "correct": ("Du bør være tilknyttet en fastlege", "You should be registered with a GP"),
        "wrongs": [
            ("Fastlegeordning finnes ikke i Norge", "There is no GP scheme in Norway"),
            ("Bare pensjonister kan ha fastlege", "Only pensioners can have a GP"),
            ("Man må bytte fastlege hver uke", "One must change GP every week"),
        ],
        "exp": (
            "De fleste innbyggere bør ha en fastlege som kjenner pasienten og kan følge opp.",
            "Most residents should have a GP who knows the patient and can provide follow-up.",
        ),
        "stems": [
            ("Hva er sant om å ha fastlege?", "What is true about having a GP?"),
            ("Hvilken påstand om fastlegeordningen er riktig?", "Which statement about the GP scheme is correct?"),
            ("Du har nylig flyttet til Norge. Hva bør du sørge for i helsetjenesten?", "You have recently moved to Norway. What should you arrange in the health service?"),
            ("Hvorfor er det lurt å ha en fastlege?", "Why is it wise to have a GP?"),
        ],
    },
    {
        "correct": ("Legevakt nås på 116 117", "The out-of-hours medical service is reached on 116 117"),
        "wrongs": [
            ("Legevakt er nummer 110", "The out-of-hours medical service is number 110"),
            ("Legevakt er nummer 112", "The out-of-hours medical service is number 112"),
            ("Legevakt har ikke telefonnummer", "The out-of-hours medical service has no telephone number"),
        ],
        "exp": (
            "Når fastlegen har stengt og du trenger medisinsk hjelp som ikke er livstruende, kan du kontakte legevakt på 116 117.",
            "When the GP is closed and you need medical help that is not life-threatening, you can contact the out-of-hours service on 116 117.",
        ),
        "stems": [
            ("Hvilket nummer ringer du til legevakt?", "Which number do you call for the out-of-hours medical service?"),
            ("Hvilken påstand om legevaktnummeret er riktig?", "Which statement about the out-of-hours number is correct?"),
            ("Det er kveld, barnet har høy feber, men puster. Hvem ringer du ofte?", "It is evening, the child has a high fever but is breathing. Whom do you often call?"),
            ("Når fastlegen er stengt, hvilket nummer er aktuelt for legevakt?", "When the GP is closed, which number is relevant for out-of-hours care?"),
        ],
    },
    {
        "correct": ("Ved akutt, livstruende sykdom eller skade ringer du 113", "In acute, life-threatening illness or injury you call 113"),
        "wrongs": [
            ("Medisinsk nødtelefon er 110", "The medical emergency number is 110"),
            ("Medisinsk nødtelefon er 112", "The medical emergency number is 112"),
            ("Man skal aldri ringe 113", "One should never call 113"),
        ],
        "exp": (
            "113 er medisinsk nødtelefon ved akutt fare for liv og helse.",
            "113 is the medical emergency number when life and health are in acute danger.",
        ),
        "stems": [
            ("Hvilket nummer ringer du ved medisinsk nød?", "Which number do you call in a medical emergency?"),
            ("Hvilken påstand om 113 er riktig?", "Which statement about 113 is correct?"),
            ("En person faller om og puster ikke normalt. Hva ringer du?", "A person collapses and is not breathing normally. What do you call?"),
            ("Hvorfor skal man ikke bruke 113 til vanlige timebestillinger?", "Why should one not use 113 for ordinary appointments?"),
        ],
    },
    {
        "correct": ("Politiets nødnummer er 112", "The police emergency number is 112"),
        "wrongs": [
            ("Politiets nødnummer er 113", "The police emergency number is 113"),
            ("Politiets nødnummer er 110", "The police emergency number is 110"),
            ("Politiets nødnummer er 116 117", "The police emergency number is 116 117"),
        ],
        "exp": (
            "112 er politiets nødnummer. 110 er brann, 113 er medisinsk nød.",
            "112 is the police emergency number. 110 is fire, 113 is medical emergency.",
        ),
        "stems": [
            ("Hvilket nummer ringer du til politiet i en nødsituasjon?", "Which number do you call for the police in an emergency?"),
            ("Hvilken påstand om politiets nødnummer er riktig?", "Which statement about the police emergency number is correct?"),
            ("Du ser en alvorlig kriminell handling som pågår. Hvem ringer du?", "You see a serious crime in progress. Whom do you call?"),
            ("Hvorfor er 112 ikke det samme som legevakt?", "Why is 112 not the same as the out-of-hours medical service?"),
        ],
    },
    {
        "correct": ("Brannvesenets nødnummer er 110", "The fire service emergency number is 110"),
        "wrongs": [
            ("Brannvesenets nødnummer er 113", "The fire service emergency number is 113"),
            ("Brannvesenets nødnummer er 112", "The fire service emergency number is 112"),
            ("Brannvesenets nødnummer er 116 117", "The fire service emergency number is 116 117"),
        ],
        "exp": (
            "110 er nødnummer til brannvesenet.",
            "110 is the emergency number for the fire service.",
        ),
        "stems": [
            ("Hvilket nummer ringer du ved brann?", "Which number do you call in case of fire?"),
            ("Hvilken påstand om brannvesenets nummer er riktig?", "Which statement about the fire service number is correct?"),
            ("Det brenner i en bygning. Hva ringer du?", "A building is on fire. What do you call?"),
            ("Hvem svarer på 110?", "Who answers 110?"),
        ],
    },
    {
        "correct": ("Offentlig sykehusbehandling er i hovedsak dekket av det offentlige", "Public hospital treatment is mainly covered by the public system"),
        "wrongs": [
            ("Offentlig sykehus krever alltid full privat forsikring først", "Public hospital always requires full private insurance first"),
            ("Bare statsborgere kan få sykehusbehandling", "Only citizens can get hospital treatment"),
            ("Sykehus er alltid like dyre som privatklinikker i utlandet", "Hospitals are always as expensive as private clinics abroad"),
        ],
        "exp": (
            "Offentlig sykehus er i hovedsak finansiert over skatt. Det kan likevel finnes egenandeler i andre deler av helsetjenesten.",
            "Public hospitals are mainly financed through tax. There may still be copayments in other parts of the health service.",
        ),
        "stems": [
            ("Hva er sant om offentlig sykehus i Norge?", "What is true about public hospitals in Norway?"),
            ("Hvilken påstand om sykehuskostnad er riktig?", "Which statement about hospital cost is correct?"),
            ("Du trenger innleggelse på offentlig sykehus. Hva er utgangspunktet om betaling?", "You need admission to a public hospital. What is the starting point about payment?"),
            ("Hvorfor sies det at sykehus i hovedsak er «gratis» for pasienten?", "Why is it said that hospital is mainly “free” for the patient?"),
        ],
    },
    {
        "correct": ("Hos fastlegen er egenandel vanlig; beløp sjekkes på helsenorge.no", "At the GP a copayment is common; amounts are checked on helsenorge.no"),
        "wrongs": [
            ("Fastlege er alltid helt uten egenandel for alle", "The GP is always completely without copayment for everyone"),
            ("Egenandel er et fast kronebeløp som aldri endres", "The copayment is a fixed krone amount that never changes"),
            ("Bare barn over 18 betaler hos legen", "Only children over 18 pay at the doctor"),
        ],
        "exp": (
            "Det er vanlig med egenandel hos fastlege. Nøyaktige beløp og frikortordninger endres og må sjekkes på helsenorge.no.",
            "A copayment at the GP is common. Exact amounts and exemption-card schemes change and must be checked on helsenorge.no.",
        ),
        "stems": [
            ("Hva er sant om betaling hos fastlegen?", "What is true about payment at the GP?"),
            ("Hvilken påstand om egenandel er riktig?", "Which statement about copayment is correct?"),
            ("Du skal til fastlegen og lurer på om det koster noe. Hva er et godt svar?", "You will see the GP and wonder if it costs something. What is a good answer?"),
            ("Hvor sjekker man oppdaterte regler om egenandel og frikort?", "Where does one check up-to-date rules on copayment and exemption cards?"),
        ],
    },
    {
        "correct": ("helsenorge.no er et offentlig sted for pasientinformasjon", "helsenorge.no is a public place for patient information"),
        "wrongs": [
            ("helsenorge.no er en privat nettbutikk for medisiner", "helsenorge.no is a private webshop for medicines"),
            ("Offentlig helseinfo finnes bare på papir hos politiet", "Public health information exists only on paper at the police"),
            ("Pasienter har ikke digitale helsetjenester", "Patients have no digital health services"),
        ],
        "exp": (
            "På helsenorge.no finner du informasjon om helsetjenester, time, resepter og pasientrettigheter.",
            "On helsenorge.no you find information about health services, appointments, prescriptions and patient rights.",
        ),
        "stems": [
            ("Hvor kan du finne offisiell pasientinformasjon digitalt?", "Where can you find official patient information digitally?"),
            ("Hvilken påstand om helsenorge.no er riktig?", "Which statement about helsenorge.no is correct?"),
            ("Du vil lese om time og pasientrettigheter på nett. Hvilken side er sentral?", "You want to read about appointments and patient rights online. Which site is central?"),
            ("Hvorfor vises helsenorge.no ofte som kilde?", "Why is helsenorge.no often shown as a source?"),
        ],
    },
    {
        "correct": ("Helsepersonell har taushetsplikt", "Health personnel have a duty of confidentiality"),
        "wrongs": [
            ("Legen kan fortelle naboene om sykdommen din fritt", "The doctor may freely tell the neighbours about your illness"),
            ("Taushetsplikt gjelder bare for prester", "The duty of confidentiality applies only to priests"),
            ("Pasientjournaler er åpne for alle på internett", "Patient records are open to everyone on the internet"),
        ],
        "exp": (
            "Helsepersonell skal ikke spre opplysninger om pasienten uten lovlig grunn. Taushetsplikt er et grunnprinsipp.",
            "Health personnel shall not spread information about the patient without a lawful reason. Confidentiality is a basic principle.",
        ),
        "stems": [
            ("Hva gjelder for helsepersonells taushetsplikt?", "What applies to health personnel's duty of confidentiality?"),
            ("Hvilken påstand om taushetsplikt er riktig?", "Which statement about confidentiality is correct?"),
            ("Du forteller legen noe privat. Kan legen sladre til naboen?", "You tell the doctor something private. May the doctor gossip to the neighbour?"),
            ("Hvorfor kan du snakke åpent med legen?", "Why can you speak openly with the doctor?"),
        ],
    },
    {
        "correct": ("Det finnes hjelp ved psykiske plager", "Help exists for mental health problems"),
        "wrongs": [
            ("Psykisk helse er ikke et tema i norsk helsetjeneste", "Mental health is not a topic in the Norwegian health service"),
            ("Bare fysiske skader kan behandles", "Only physical injuries can be treated"),
            ("Det er forbudt å søke hjelp for angst og depresjon", "It is forbidden to seek help for anxiety and depression"),
        ],
        "exp": (
            "Ved psykiske plager kan du kontakte fastlege, legevakt eller andre hjelpetilbud. Hjelp finnes.",
            "For mental health problems you can contact a GP, out-of-hours care or other help services. Help exists.",
        ),
        "stems": [
            ("Hva er sant om psykisk helse i Norge?", "What is true about mental health in Norway?"),
            ("Hvilken påstand om hjelp ved psykiske plager er riktig?", "Which statement about help for mental health problems is correct?"),
            ("En person har vedvarende angst og søvnproblemer. Kan personen søke helsehjelp?", "A person has lasting anxiety and sleep problems. Can they seek health care?"),
            ("Hvem kan ofte være første vei inn ved psykiske plager?", "Who can often be the first way in for mental health problems?"),
        ],
    },
    {
        "correct": ("Reseptpliktige medisiner kjøpes vanligvis på apotek", "Prescription medicines are usually bought at a pharmacy"),
        "wrongs": [
            ("Reseptmedisiner deles ut fritt på bensinstasjonen", "Prescription medicines are handed out freely at the petrol station"),
            ("Bare sykehuset kan noen gang utlevere medisin", "Only the hospital can ever dispense medicine"),
            ("Apotek finnes ikke i Norge", "Pharmacies do not exist in Norway"),
        ],
        "exp": (
            "Apotek utleverer medisiner. Mange legemidler krever resept fra lege.",
            "Pharmacies dispense medicines. Many medicines require a prescription from a doctor.",
        ),
        "stems": [
            ("Hvor henter man vanligvis reseptmedisiner?", "Where does one usually collect prescription medicines?"),
            ("Hvilken påstand om apotek er riktig?", "Which statement about pharmacies is correct?"),
            ("Legen har skrevet resept. Hvor går du vanligvis videre?", "The doctor has written a prescription. Where do you usually go next?"),
            ("Hvorfor kan man ikke kjøpe alle medisiner fritt i butikken?", "Why can one not buy all medicines freely in the shop?"),
        ],
    },
    {
        "correct": ("Kommunen har ansvar for mange lokale helsetjenester", "The municipality is responsible for many local health services"),
        "wrongs": [
            ("Bare Stortinget driver helsestasjon og fastlegekontor lokalt", "Only the Storting runs health clinics and GP offices locally"),
            ("Kommunen har ingen rolle i folkehelse", "The municipality has no role in public health"),
            ("NAV erstatter all kommunal helse", "NAV replaces all municipal health"),
        ],
        "exp": (
            "Kommunen har ansvar for blant annet fastlegeordning lokalt, helsestasjon og folkehelsearbeid.",
            "The municipality is responsible for among other things the local GP scheme, health clinics and public health work.",
        ),
        "stems": [
            ("Hvem har ansvar for mange lokale helsetjenester?", "Who is responsible for many local health services?"),
            ("Hvilken påstand om kommunen og helse er riktig?", "Which statement about the municipality and health is correct?"),
            ("Du lurer på helsestasjon for barn. Hvilket forvaltningsnivå er sentralt?", "You wonder about a child health clinic. Which level of government is central?"),
            ("Hvorfor er kommunen viktig for folkehelse?", "Why is the municipality important for public health?"),
        ],
    },
    {
        "correct": ("Tolk kan være aktuelt i helsetjenesten når språket er en barriere", "An interpreter can be relevant in the health service when language is a barrier"),
        "wrongs": [
            ("Tolk i helsevesenet er alltid forbudt", "An interpreter in health care is always forbidden"),
            ("Bare ektefellen kan oversette, aldri tolk", "Only the spouse may translate, never an interpreter"),
            ("Barn skal alltid tolke for foreldrene hos legen", "Children shall always interpret for parents at the doctor"),
        ],
        "exp": (
            "God kommunikasjon er viktig. Tolk kan være aktuelt når pasient og helsepersonell ikke deler språk.",
            "Good communication is important. An interpreter can be relevant when patient and health staff do not share a language.",
        ),
        "stems": [
            ("Hva er sant om tolk i helsetjenesten?", "What is true about interpreters in the health service?"),
            ("Hvilken påstand om språk og legebesøk er riktig?", "Which statement about language and doctor visits is correct?"),
            ("Du forstår ikke legen godt nok. Hva kan være aktuelt?", "You do not understand the doctor well enough. What may be relevant?"),
            ("Hvorfor er tolk noen ganger nødvendig hos legen?", "Why is an interpreter sometimes necessary at the doctor?"),
        ],
    },
    {
        "correct": ("Det finnes vaksinasjonsprogrammer; detaljerte lister endres og må sjekkes offisielt", "Vaccination programmes exist; detailed lists change and must be checked officially"),
        "wrongs": [
            ("Norge har ingen vaksinasjonsprogrammer", "Norway has no vaccination programmes"),
            ("Vaksiner er forbudt for barn", "Vaccines are forbidden for children"),
            ("Eksamensoppgaven fastsetter hele barnevaksinasjonsprogrammet for alltid", "The exam paper fixes the entire childhood vaccination programme forever"),
        ],
        "exp": (
            "Norge har vaksinasjonsprogrammer. Hvilke vaksiner som tilbys når, må sjekkes hos helsemyndighetene, fordi programmene kan endres.",
            "Norway has vaccination programmes. Which vaccines are offered when must be checked with health authorities, because programmes can change.",
        ),
        "stems": [
            ("Hva er sant om vaksinasjon i Norge?", "What is true about vaccination in Norway?"),
            ("Hvilken påstand om vaksinasjonsprogrammer er riktig?", "Which statement about vaccination programmes is correct?"),
            ("Foreldre spør om barnevaksiner. Hva er et stabilt svar?", "Parents ask about childhood vaccines. What is a stable answer?"),
            ("Hvorfor skal man ikke pugge hele vaksinelisten som evig fasit?", "Why should one not memorise the entire vaccine list as a forever answer key?"),
        ],
    },
    {
        "correct": ("Henvisning til spesialist går ofte via fastlegen", "Referral to a specialist often goes via the GP"),
        "wrongs": [
            ("Alle må alltid møte uanmeldt på sykehuset uten henvisning", "Everyone must always turn up unannounced at the hospital without referral"),
            ("Spesialist kan bare nås via politiet", "A specialist can only be reached via the police"),
            ("Fastlegen kan aldri henvise videre", "The GP can never refer onwards"),
        ],
        "exp": (
            "Ved behov for spesialist går veien ofte gjennom fastlegen, som henviser videre.",
            "When a specialist is needed, the path often goes through the GP, who refers onwards.",
        ),
        "stems": [
            ("Hvordan kommer man ofte til spesialist?", "How does one often get to a specialist?"),
            ("Hvilken påstand om henvisning er riktig?", "Which statement about referral is correct?"),
            ("Du trenger øyelege utover vanlig undersøkelse. Hvem starter du ofte hos?", "You need an eye specialist beyond an ordinary check. Whom do you often start with?"),
            ("Hvorfor er fastlegen en «port» til mer spesialisert behandling?", "Why is the GP a “gate” to more specialised treatment?"),
        ],
    },
    {
        "correct": ("Ved livstruende situasjon skal du ikke vente på fastlegetime", "In a life-threatening situation you should not wait for a GP appointment"),
        "wrongs": [
            ("113 brukes bare etter at fastlegen har svart uken etter", "113 is used only after the GP has answered the week after"),
            ("Alle akutte tilfeller skal først til biblioteket", "All acute cases should first go to the library"),
            ("Legevakt erstatter brannvesenet", "The out-of-hours medical service replaces the fire service"),
        ],
        "exp": (
            "Livstruende tilstander: ring 113. Fastlege og legevakt er for mindre akutte behov.",
            "Life-threatening conditions: call 113. GP and out-of-hours care are for less acute needs.",
        ),
        "stems": [
            ("Hva gjør du ved akutt livsfare?", "What do you do in acute danger to life?"),
            ("Hvilken påstand om valg mellom 113 og fastlege er riktig?", "Which statement about choosing between 113 and the GP is correct?"),
            ("Noen har sterke brystsmerter og blir bevisstløs. Skal du vente til mandag hos fastlegen?", "Someone has severe chest pain and becomes unconscious. Should you wait until Monday at the GP?"),
            ("Når er 113 riktig valg fremfor timebestilling?", "When is 113 the right choice rather than booking an appointment?"),
        ],
    },
    {
        "correct": ("Helsestasjon følger ofte opp barn og gravide i kommunen", "The health clinic often follows up children and pregnant people in the municipality"),
        "wrongs": [
            ("Helsestasjon er bare for eldre på sykehjem", "The health clinic is only for older people in nursing homes"),
            ("Helsestasjon erstatter politiet", "The health clinic replaces the police"),
            ("Det finnes ingen kommunal oppfølging av spedbarn", "There is no municipal follow-up of infants"),
        ],
        "exp": (
            "Helsestasjon er et kommunalt tilbud som blant annet følger barn og svangerskap, ved siden av fastlegen.",
            "The health clinic is a municipal service that among other things follows children and pregnancy, alongside the GP.",
        ),
        "stems": [
            ("Hva er helsestasjon blant annet?", "What is the health clinic among other things?"),
            ("Hvilken påstand om helsestasjon er riktig?", "Which statement about the health clinic is correct?"),
            ("Et spedbarn skal til rutineoppfølging. Hvor kan familien ofte møte helsepersonell?", "An infant needs routine follow-up. Where can the family often meet health staff?"),
            ("Hvem driver vanligvis helsestasjon?", "Who usually runs the health clinic?"),
        ],
    },
    {
        "correct": ("Pasienter har rettigheter i møte med helsetjenesten", "Patients have rights in contact with the health service"),
        "wrongs": [
            ("Pasienter har ingen rett til informasjon", "Patients have no right to information"),
            ("Helsepersonell kan tvinge all behandling uten unntak og uten rammer", "Health personnel may force all treatment without exception and without frames"),
            ("Barn har aldri pasientrettigheter", "Children never have patient rights"),
        ],
        "exp": (
            "Pasient- og brukerrettigheter omfatter blant annet informasjon og medvirkning. Detaljer finnes på helsenorge.no.",
            "Patient and user rights include among other things information and participation. Details are on helsenorge.no.",
        ),
        "stems": [
            ("Hva er sant om pasientrettigheter?", "What is true about patient rights?"),
            ("Hvilken påstand om rettigheter i helsetjenesten er riktig?", "Which statement about rights in the health service is correct?"),
            ("Du er pasient og vil forstå behandlingen. Hva har du blant annet krav på?", "You are a patient and want to understand the treatment. What are you among other things entitled to?"),
            ("Hvor kan du lese mer om pasientrettigheter?", "Where can you read more about patient rights?"),
        ],
    },
    {
        "correct": ("Legevakt er for behov når fastlegen ikke er tilgjengelig, ikke for all planlagt kontroll", "Out-of-hours care is for needs when the GP is unavailable, not for all planned check-ups"),
        "wrongs": [
            ("Legevakt erstatter all fastlege hele året", "Out-of-hours care replaces all GP care all year"),
            ("Legevakt er bare for dyr", "Out-of-hours care is only for animals"),
            ("116 117 er brannvesenet", "116 117 is the fire service"),
        ],
        "exp": (
            "Legevakt dekker øyeblikkelig hjelp utenom fastlegens åpningstid. Planlagte kontroller hører vanligvis til fastlegen.",
            "Out-of-hours care covers urgent help outside GP opening hours. Planned check-ups usually belong with the GP.",
        ),
        "stems": [
            ("Når bruker du vanligvis legevakt fremfor fastlege?", "When do you usually use out-of-hours care rather than the GP?"),
            ("Hvilken påstand om legevaktens rolle er riktig?", "Which statement about the role of out-of-hours care is correct?"),
            ("Du trenger årskontroll uten hastepreg. Er legevakt førstevalg?", "You need a yearly check-up with no urgency. Is out-of-hours care the first choice?"),
            ("Hvorfor finnes både fastlege og legevakt?", "Why do both GP and out-of-hours care exist?"),
        ],
    },
    {
        "correct": ("Du kan vanligvis bytte fastlege etter gjeldende regler", "You can usually change GP according to the applicable rules"),
        "wrongs": [
            ("Fastlege er livsvarig og kan aldri byttes", "A GP is for life and can never be changed"),
            ("Bare arbeidsgiver velger fastlegen din", "Only the employer chooses your GP"),
            ("Bytte av fastlege er forbudt", "Changing GP is forbidden"),
        ],
        "exp": (
            "Innenfor fastlegeordningen kan man vanligvis bytte lege etter de til enhver tid gjeldende reglene. Sjekk helsenorge.no.",
            "Within the GP scheme one can usually change doctor according to the rules in force at any time. Check helsenorge.no.",
        ),
        "stems": [
            ("Hva er sant om å bytte fastlege?", "What is true about changing GP?"),
            ("Hvilken påstand om valg av fastlege er riktig?", "Which statement about choosing a GP is correct?"),
            ("Du er misfornøyd med legen og vil bytte. Hva er utgangspunktet?", "You are dissatisfied with the doctor and want to change. What is the starting point?"),
            ("Hvor sjekker du hvordan bytte av fastlege gjøres?", "Where do you check how changing GP is done?"),
        ],
    },
    {
        "correct": ("Smittevern og folkehelse er del av det offentlige ansvaret", "Infection control and public health are part of the public responsibility"),
        "wrongs": [
            ("Smittevern er bare hver enkelt persons privatsak utenfor loven", "Infection control is only each person's private matter outside the law"),
            ("Kommunen kan aldri ha oppgaver ved smitte", "The municipality can never have tasks in case of infection"),
            ("Folkehelse betyr at sykehus er stengt", "Public health means that hospitals are closed"),
        ],
        "exp": (
            "Myndighetene har ansvar for folkehelse og smittevern, i tillegg til den enkeltes ansvar for å følge råd.",
            "The authorities have responsibility for public health and infection control, in addition to each person's responsibility to follow advice.",
        ),
        "stems": [
            ("Hva er sant om folkehelse og smittevern?", "What is true about public health and infection control?"),
            ("Hvilken påstand om myndighetenes rolle ved smitte er riktig?", "Which statement about the authorities' role in infection is correct?"),
            ("Det kommer råd om hygiene og vaksiner fra helsemyndighetene. Hvorfor?", "Advice on hygiene and vaccines comes from health authorities. Why?"),
            ("Hvem har et offentlig ansvar for folkehelse lokalt og nasjonalt?", "Who has a public responsibility for public health locally and nationally?"),
        ],
    },
    {
        "correct": ("Akuttmedisin, politi og brann har ulike nødnummer", "Emergency medicine, police and fire have different emergency numbers"),
        "wrongs": [
            ("110, 112 og 113 er det samme nummeret", "110, 112 and 113 are the same number"),
            ("Alle nødsituasjoner skal til 116 117", "All emergencies should go to 116 117"),
            ("Nødnummer brukes bare på dagtid", "Emergency numbers are used only in daytime"),
        ],
        "exp": (
            "Husk: 113 medisinsk nød, 112 politi, 110 brann. Legevakt er 116 117.",
            "Remember: 113 medical emergency, 112 police, 110 fire. Out-of-hours medical care is 116 117.",
        ),
        "stems": [
            ("Hva er sant om de norske nødnumrene?", "What is true about the Norwegian emergency numbers?"),
            ("Hvilken påstand om 110, 112 og 113 er riktig?", "Which statement about 110, 112 and 113 is correct?"),
            ("Du må velge mellom brann, politi og ambulanse. Hva gjelder?", "You must choose between fire, police and ambulance. What applies?"),
            ("Hvorfor er det flere nødnummer, ikke bare ett?", "Why are there several emergency numbers, not just one?"),
        ],
    },
    {
        "correct": ("Resept skrives vanligvis av lege; apoteket utleverer", "A prescription is usually written by a doctor; the pharmacy dispenses"),
        "wrongs": [
            ("Pasienten skriver selv alle resepter uten helsepersonell", "The patient writes all prescriptions themselves without health personnel"),
            ("Politiet skriver resepter på legevakt", "The police write prescriptions at the out-of-hours service"),
            ("Apoteket kan aldri utlevere reseptmedisin", "The pharmacy can never dispense prescription medicine"),
        ],
        "exp": (
            "Legen vurderer og skriver ofte resept. Apoteket kontrollerer og utleverer legemiddelet.",
            "The doctor assesses and often writes a prescription. The pharmacy checks and dispenses the medicine.",
        ),
        "stems": [
            ("Hvem skriver vanligvis resept?", "Who usually writes a prescription?"),
            ("Hvilken påstand om resept og apotek er riktig?", "Which statement about prescriptions and pharmacies is correct?"),
            ("Du trenger et reseptpliktig legemiddel. Hva er vanlig rekkefølge?", "You need a prescription-only medicine. What is the usual sequence?"),
            ("Hvorfor er ikke resept og utlevering den samme rollen?", "Why are prescribing and dispensing not the same role?"),
        ],
    },
    {
        "correct": ("Psykisk og fysisk helse hører begge hjemme i helsetjenesten", "Mental and physical health both belong in the health service"),
        "wrongs": [
            ("Bare synlige skader teller som helse", "Only visible injuries count as health"),
            ("Psykiske plager skal skjules og aldri nevnes for legen", "Mental problems shall be hidden and never mentioned to the doctor"),
            ("Fastlegen kan aldri snakke om psykisk helse", "The GP may never talk about mental health"),
        ],
        "exp": (
            "Helsetjenesten omfatter både kropp og psykisk helse. Fastlegen kan være første kontakt for begge.",
            "The health service covers both the body and mental health. The GP can be the first contact for both.",
        ),
        "stems": [
            ("Hva inngår i helsetjenestens ansvar?", "What is included in the health service's responsibility?"),
            ("Hvilken påstand om fysisk og psykisk helse er riktig?", "Which statement about physical and mental health is correct?"),
            ("Du har både vondt i ryggen og nedstemthet. Kan fastlegen være relevant for begge?", "You have both back pain and low mood. Can the GP be relevant for both?"),
            ("Hvorfor er psykisk helse ikke «utenfor» legen?", "Why is mental health not “outside” the doctor?"),
        ],
    },
]
