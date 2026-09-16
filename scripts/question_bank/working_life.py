"""25 exam-stable facts × 4 stems = 100 questions for working-life."""

FACTS = [
    {
        "correct": ("Den beskytter arbeidstakere", "It protects employees"),
        "wrongs": [
            ("Den gjelder bare for arbeidsgivere i staten", "It applies only to employers in the state"),
            ("Den erstatter all skatt for ansatte", "It replaces all tax for employees"),
            ("Den forbyr fagforeninger", "It bans trade unions"),
        ],
        "exp": (
            "Arbeidsmiljøloven beskytter arbeidstakere og handler blant annet om arbeidstid, ferie, sikkerhet og et forsvarlig arbeidsmiljø.",
            "The Working Environment Act protects employees and covers working hours, holiday, safety, and a sound working environment.",
        ),
        "stems": [
            ("Hva gjør arbeidsmiljøloven blant annet?", "What does the Working Environment Act do, among other things?"),
            ("Hvilken påstand om arbeidsmiljøloven er riktig?", "Which statement about the Working Environment Act is correct?"),
            ("En kollega spør hvilken lov som skal gi et trygt arbeidsmiljø. Hva er det beste svaret?", "A colleague asks which law should provide a safe working environment. What is the best answer?"),
            ("Hvorfor er arbeidsmiljøloven viktig for ansatte?", "Why is the Working Environment Act important for employees?"),
        ],
    },
    {
        "correct": ("Følge loven og sørge for et forsvarlig arbeidsmiljø", "Follow the law and ensure a sound working environment"),
        "wrongs": [
            ("La ansatte selv velge om sikkerhetsregler gjelder", "Let employees decide whether safety rules apply"),
            ("Betale skatt bare hvis de ønsker det", "Pay tax only if they wish"),
            ("Forby sykmelding uansett situasjon", "Forbid sick leave in every situation"),
        ],
        "exp": (
            "Arbeidsgiver har plikt til å følge arbeidsmiljøloven og sørge for et forsvarlig arbeidsmiljø.",
            "The employer has a duty to follow the Working Environment Act and ensure a sound working environment.",
        ),
        "stems": [
            ("Hva er en sentral plikt for arbeidsgiver?", "What is a central duty of the employer?"),
            ("Hvilken påstand om arbeidsgivers ansvar er riktig?", "Which statement about the employer's responsibility is correct?"),
            ("Du starter i ny jobb. Hva må arbeidsgiver blant annet sørge for?", "You start a new job. What must the employer ensure, among other things?"),
            ("Hva må arbeidsgiver sørge for når det gjelder arbeidsmiljøet?", "What must the employer ensure regarding the working environment?"),
        ],
    },
    {
        "correct": ("Gjøre jobben, følge sikkerhetsregler og bidra til et godt arbeidsmiljø", "Do the job, follow safety rules, and contribute to a good workplace"),
        "wrongs": [
            ("Bestemme lønn uten avtale", "Set their own pay without an agreement"),
            ("Ignorere sikkerhetsregler hvis de har dårlig tid", "Ignore safety rules if they are in a hurry"),
            ("Kun møte opp når det passer, uten avtale", "Only show up when it suits them, without agreement"),
        ],
        "exp": (
            "Arbeidstaker har plikt til å gjøre jobben, følge sikkerhetsregler og bidra til et godt arbeidsmiljø.",
            "Employees must do their job, follow safety rules, and contribute to a good workplace.",
        ),
        "stems": [
            ("Hva er en sentral plikt for arbeidstaker?", "What is a central duty of the employee?"),
            ("Hvilken påstand om arbeidstakers plikter er riktig?", "Which statement about employee duties is correct?"),
            ("Du er ansatt. Hva forventes av deg på jobben, i tillegg til selve arbeidet?", "You are employed. What is expected of you at work, in addition to the work itself?"),
            ("Hvorfor må ansatte følge sikkerhetsregler på arbeidsplassen?", "Why must employees follow safety rules at the workplace?"),
        ],
    },
    {
        "correct": ("Det er lovlig å være medlem", "It is legal to be a member"),
        "wrongs": [
            ("Bare statsansatte kan være medlem", "Only state employees may be members"),
            ("Arbeidsgiver kan forby all fagorganisering", "The employer may ban all union membership"),
            ("Medlemskap er ulovlig i privat sektor", "Membership is illegal in the private sector"),
        ],
        "exp": (
            "Det er lovlig å være medlem i en fagforening. Fagforeninger forhandler blant annet lønn og vilkår.",
            "Membership in a trade union is legal. Unions negotiate pay and conditions, among other things.",
        ),
        "stems": [
            ("Hva gjelder for medlemskap i fagforening i Norge?", "What applies to trade union membership in Norway?"),
            ("Hvilken påstand om fagforeninger er riktig?", "Which statement about trade unions is correct?"),
            ("En kollega vil melde seg inn i en fagforening. Er det tillatt?", "A colleague wants to join a trade union. Is that allowed?"),
            ("Hvem kan vanligvis organisere seg i en fagforening?", "Who can usually organise in a trade union?"),
        ],
    },
    {
        "correct": ("Avtaler mellom arbeidsgiverorganisasjoner og fagforeninger", "Agreements between employer organisations and trade unions"),
        "wrongs": [
            ("Personlige lån fra NAV", "Personal loans from NAV"),
            ("Kommunale parkeringsregler", "Municipal parking rules"),
            ("Avtaler bare mellom to naboer", "Agreements only between two neighbours"),
        ],
        "exp": (
            "Mange arbeidsforhold er regulert gjennom tariffavtaler mellom arbeidsgiverorganisasjoner og fagforeninger.",
            "Many jobs are regulated by collective agreements between employer organisations and trade unions.",
        ),
        "stems": [
            ("Hva er en tariffavtale?", "What is a collective agreement?"),
            ("Hvilken påstand om tariffavtaler er riktig?", "Which statement about collective agreements is correct?"),
            ("Lønn og vilkår på mange arbeidsplasser følger en avtale. Hva kalles slike avtaler ofte?", "Pay and conditions in many workplaces follow an agreement. What are such agreements often called?"),
            ("Hvem inngår vanligvis tariffavtaler?", "Who usually enters into collective agreements?"),
        ],
    },
    {
        "correct": ("Staten, arbeidsgiverorganisasjoner og fagforeninger samarbeider", "The state, employer organisations, and trade unions cooperate"),
        "wrongs": [
            ("Bare politiet og bankene samarbeider om lønn", "Only the police and banks cooperate on pay"),
            ("Bare Stortinget setter all lønn uten parter", "Only the Storting sets all pay without the parties"),
            ("Arbeidslivet styres uten organisasjoner", "Working life is run without organisations"),
        ],
        "exp": (
            "Norge beskrives ofte med en trepartsmodell: staten, arbeidsgiverorganisasjoner og fagforeninger samarbeider om viktige spørsmål.",
            "Norway is often described with a tripartite model: the state, employer organisations, and trade unions cooperate on important issues.",
        ),
        "stems": [
            ("Hva kjennetegner trepartssamarbeidet i arbeidslivet?", "What characterises the tripartite cooperation in working life?"),
            ("Hvilken påstand om den norske arbeidslivsmodellen er riktig?", "Which statement about the Norwegian labour-market model is correct?"),
            ("Hvem er de tre partene i trepartssamarbeidet?", "Who are the three parties in the tripartite cooperation?"),
            ("Hvorfor beskrives norsk arbeidsliv ofte som trepartssamarbeid?", "Why is Norwegian working life often described as tripartite cooperation?"),
        ],
    },
    {
        "correct": ("De finansierer blant annet skole, helse og trygd", "They fund school, health care, and social benefits, among other things"),
        "wrongs": [
            ("De går bare til private klubber", "They go only to private clubs"),
            ("De erstatter all lønn fra arbeidsgiver", "They replace all pay from the employer"),
            ("De brukes bare til feriereiser for politikere", "They are used only for politicians' holidays"),
        ],
        "exp": (
            "Skatt og avgifter finansierer blant annet skole, helse, politi og trygdeordninger. Velferden avhenger av at mange arbeider og betaler skatt.",
            "Taxes and fees fund school, health care, police, and social benefits. Welfare depends on many people working and paying tax.",
        ),
        "stems": [
            ("Hvorfor betaler mange skatt når de jobber i Norge?", "Why do many people pay tax when they work in Norway?"),
            ("Hvilken påstand om skatt og velferd er riktig?", "Which statement about tax and welfare is correct?"),
            ("En venn spør hva skatten brukes til. Hva er det beste svaret?", "A friend asks what tax is used for. What is the best answer?"),
            ("Hva finansierer skatt blant annet i velferdsstaten?", "What does tax fund, among other things, in the welfare state?"),
        ],
    },
    {
        "correct": ("Høyere inntekt kan gi høyere skattesats", "Higher income can mean a higher tax rate"),
        "wrongs": [
            ("Bare de med lavest inntekt betaler skatt", "Only those with the lowest income pay tax"),
            ("Alle betaler nøyaktig samme beløp uansett inntekt", "Everyone pays exactly the same amount regardless of income"),
            ("Skatt gjelder bare for pensjonister", "Tax applies only to pensioners"),
        ],
        "exp": (
            "Norge har et progressivt skattesystem: høyere inntekt kan gi høyere skattesats. Eksakte satser endres, så husk prinsippet.",
            "Norway has a progressive tax system: higher income can mean a higher tax rate. Exact rates change, so remember the principle.",
        ),
        "stems": [
            ("Hva betyr progressiv skatt som prinsipp?", "What does progressive tax mean as a principle?"),
            ("Hvilken påstand om skattesystemet er riktig?", "Which statement about the tax system is correct?"),
            ("To personer har ulik inntekt. Hva kan gjelde for skattesatsen?", "Two people have different incomes. What can apply to the tax rate?"),
            ("Hva kan skje med skattesatsen når inntekten stiger?", "What can happen to the tax rate when income rises?"),
        ],
    },
    {
        "correct": ("Arbeid, sykepenger og andre ytelser", "Work, sick pay, and other benefits"),
        "wrongs": [
            ("Bare pass og visum til alle", "Only passports and visas for everyone"),
            ("Gratis bolig til alle uten søknad", "Free housing for everyone without an application"),
            ("Skolekarakterer i grunnskolen", "School grades in compulsory school"),
        ],
        "exp": (
            "NAV hjelper blant annet med arbeid, sykepenger, dagpenger, foreldrepenger, pensjon og andre ytelser. Sjekk nav.no for din sak.",
            "NAV helps with work, sick pay, unemployment benefits, parental benefits, pensions, and other benefits. Check nav.no for your case.",
        ),
        "stems": [
            ("Hva hjelper NAV blant annet med?", "What does NAV help with, among other things?"),
            ("Hvilken påstand om NAVs oppgaver er riktig?", "Which statement about NAV's tasks is correct?"),
            ("Du trenger råd om jobb og trygd. Hvilken etat er mest relevant?", "You need advice about work and benefits. Which agency is most relevant?"),
            ("Hva kan NAV bistå med utover å formidle arbeid?", "What can NAV assist with beyond helping people find work?"),
        ],
    },
    {
        "correct": ("Hver kommune har et NAV-kontor", "Every municipality has a NAV office"),
        "wrongs": [
            ("NAV finnes bare i hovedstaden", "NAV exists only in the capital"),
            ("NAV-kontor finnes bare i utlandet", "NAV offices exist only abroad"),
            ("Kommuner har aldri NAV-kontor", "Municipalities never have a NAV office"),
        ],
        "exp": (
            "Hver kommune har et NAV-kontor. NAV vurderer om vilkårene for en ytelse er oppfylt.",
            "Every municipality has a NAV office. NAV checks whether the conditions for a benefit are met.",
        ),
        "stems": [
            ("Hvor finner du vanligvis et lokalt NAV-kontor?", "Where do you usually find a local NAV office?"),
            ("Hvilken påstand om NAV-kontor er riktig?", "Which statement about NAV offices is correct?"),
            ("Du flytter til en ny kommune. Hva gjelder for NAV der?", "You move to a new municipality. What applies to NAV there?"),
            ("Finnes det NAV-kontor i kommunene, ikke bare i de største byene?", "Are there NAV offices in the municipalities, not only in the largest cities?"),
        ],
    },
    {
        "correct": ("Mange har rett til ferie med lønn", "Many people have a right to paid holiday"),
        "wrongs": [
            ("Ferie er alltid uten lønn", "Holiday is always unpaid"),
            ("Bare eiere av bedrifter får ferie", "Only business owners get holiday"),
            ("Ferie er forbudt i arbeidsmiljøloven", "Holiday is banned in the Working Environment Act"),
        ],
        "exp": (
            "Arbeidstid er regulert, og mange har rett til ferie med lønn etter gjeldende regler.",
            "Working hours are regulated, and many people have a right to paid holiday under the applicable rules.",
        ),
        "stems": [
            ("Hva gjelder for ferie for mange arbeidstakere?", "What applies to holiday for many employees?"),
            ("Hvilken påstand om ferie i arbeidslivet er riktig?", "Which statement about holiday in working life is correct?"),
            ("Du har vært ansatt en stund. Hva kan du ha rett til om sommeren?", "You have been employed for a while. What might you have a right to in summer?"),
            ("Er ferie med lønn vanlig for mange ansatte?", "Is paid holiday common for many employees?"),
        ],
    },
    {
        "correct": ("Du kan ha rett til sykepenger etter vilkår", "You may be entitled to sick pay under conditions"),
        "wrongs": [
            ("Sykepenger gis alltid uten noen vilkår", "Sick pay is always given with no conditions"),
            ("Sykepenger er bare for arbeidsgivere", "Sick pay is only for employers"),
            ("Sykdom gir aldri inntektssikring", "Illness never provides income security"),
        ],
        "exp": (
            "Ved sykdom kan du ha rett til sykepenger etter vilkår. Beløp og detaljer endres, så sjekk NAV for din situasjon.",
            "In illness you may be entitled to sick pay under conditions. Amounts and details change, so check NAV for your situation.",
        ),
        "stems": [
            ("Hva kan gjelde hvis du blir syk og ikke kan jobbe?", "What can apply if you become ill and cannot work?"),
            ("Hvilken påstand om sykepenger er riktig?", "Which statement about sick pay is correct?"),
            ("En ansatt blir sykmeldt. Hva kan personen ha rett til?", "An employee is signed off sick. What may the person be entitled to?"),
            ("Hvorfor må du sjekke vilkår hos NAV ved sykdom?", "Why must you check the conditions with NAV in case of illness?"),
        ],
    },
    {
        "correct": ("Fører tilsyn med arbeidsmiljøet", "Supervises the working environment"),
        "wrongs": [
            ("Setter skattesatser for alle", "Sets tax rates for everyone"),
            ("Utsteder pass", "Issues passports"),
            ("Driver all barnehage i kommunen", "Runs all kindergartens in the municipality"),
        ],
        "exp": (
            "Arbeidstilsynet fører tilsyn med arbeidsmiljøet. Ved mistanke om lovbrudd kan du søke råd der, hos fagforening eller rettshjelp.",
            "The Labour Inspection Authority supervises the working environment. If you suspect breaches of the law, you can seek advice there, from a union, or from legal aid.",
        ),
        "stems": [
            ("Hva gjør Arbeidstilsynet?", "What does the Labour Inspection Authority do?"),
            ("Hvilken påstand om Arbeidstilsynet er riktig?", "Which statement about the Labour Inspection Authority is correct?"),
            ("Du mistenker farlige forhold på jobben. Hvilken tilsynsmyndighet er relevant?", "You suspect dangerous conditions at work. Which supervisory authority is relevant?"),
            ("Hvem fører tilsyn med at arbeidsmiljøloven følges?", "Who supervises that the Working Environment Act is followed?"),
        ],
    },
    {
        "correct": ("Det er forbudt", "It is prohibited"),
        "wrongs": [
            ("Det er tillatt hvis sjefen godtar det", "It is allowed if the boss accepts it"),
            ("Det gjelder bare i skolen, ikke på jobb", "It applies only in school, not at work"),
            ("Bare utenlandske ansatte kan diskrimineres", "Only foreign employees may be discriminated against"),
        ],
        "exp": (
            "Diskriminering i arbeidslivet er forbudt.",
            "Discrimination at work is illegal.",
        ),
        "stems": [
            ("Hva gjelder for diskriminering på jobben?", "What applies to discrimination at work?"),
            ("Hvilken påstand om diskriminering i arbeidslivet er riktig?", "Which statement about discrimination in working life is correct?"),
            ("En søker avvises bare på grunn av bakgrunn. Hva sier loven?", "An applicant is rejected only because of background. What does the law say?"),
            ("Er det lov å forskjellsbehandle ansatte på ulovlig grunnlag?", "Is it legal to treat employees differently on unlawful grounds?"),
        ],
    },
    {
        "correct": ("Utnytting av arbeidstakere med dårligere vilkår enn det som er lovlig", "Exploitation of workers with worse conditions than what is lawful"),
        "wrongs": [
            ("Når alle får mer ferie enn loven krever", "When everyone gets more holiday than the law requires"),
            ("Når skatt betales i tide", "When tax is paid on time"),
            ("Når fagforeninger forhandler tariff", "When unions negotiate a collective agreement"),
        ],
        "exp": (
            "Sosial dumping og utnytting er problemer myndighetene bekjemper. Utenlandske arbeidstakere har også rettigheter.",
            "Social dumping and exploitation are problems the authorities combat. Foreign workers also have rights.",
        ),
        "stems": [
            ("Hva menes ofte med sosial dumping?", "What is often meant by social dumping?"),
            ("Hvilken påstand om sosial dumping er riktig?", "Which statement about social dumping is correct?"),
            ("Hvorfor bekjemper myndighetene sosial dumping?", "Why do the authorities combat social dumping?"),
            ("En arbeidsgiver gir utenlandske ansatte ulovlig dårlige vilkår. Hva kalles dette ofte?", "An employer gives foreign employees unlawfully poor conditions. What is this often called?"),
        ],
    },
    {
        "correct": ("Hold orden på kontrakt, lønnsslipp og skattekort", "Keep your contract, payslips, and tax deduction card in order"),
        "wrongs": [
            ("Kast lønnsslippen med en gang uten å lese den", "Throw away the payslip at once without reading it"),
            ("Skattekort trengs aldri i Norge", "A tax deduction card is never needed in Norway"),
            ("Altinn brukes bare av politiet", "Altinn is used only by the police"),
        ],
        "exp": (
            "Skatteetaten og Altinn er digitale innganger for skattemelding og arbeidsgiverforhold. Hold orden på kontrakt, lønnsslipp og skattekort.",
            "The Tax Administration and Altinn are digital gateways for tax returns and employer matters. Keep your contract, payslips, and tax deduction card in order.",
        ),
        "stems": [
            ("Hva bør du ha orden på som lønnsmottaker?", "What should you keep in order as a wage earner?"),
            ("Hvilken påstand om skattekort og lønnsslipp er riktig?", "Which statement about the tax card and payslip is correct?"),
            ("Du får ny jobb. Hva er lurt å sjekke i papirene?", "You get a new job. What is wise to check in the papers?"),
            ("Hva brukes Altinn blant annet til i arbeidslivet?", "What is Altinn used for, among other things, in working life?"),
        ],
    },
    {
        "correct": ("Jobber utlyses ofte digitalt, og CV og kompetanse teller", "Jobs are often advertised online, and CVs and qualifications matter"),
        "wrongs": [
            ("Alle jobber tildeles bare av politiet", "All jobs are assigned only by the police"),
            ("Språk og kompetanse har ingen betydning", "Language and qualifications have no importance"),
            ("Bare familie kan gi deg jobb i Norge", "Only family can give you a job in Norway"),
        ],
        "exp": (
            "Jobber utlyses ofte digitalt. CV, attest, språk og formell kompetanse teller når du søker.",
            "Jobs are often advertised online. CVs, references, language skills, and formal qualifications matter when you apply.",
        ),
        "stems": [
            ("Hvordan finner mange jobb i Norge?", "How do many people find a job in Norway?"),
            ("Hvilken påstand om jobbsøking er riktig?", "Which statement about job hunting is correct?"),
            ("Du vil søke arbeid. Hva teller ofte hos arbeidsgiver?", "You want to apply for work. What often counts with the employer?"),
            ("Hvor utlyses jobber ofte?", "Where are jobs often advertised?"),
        ],
    },
    {
        "correct": ("Mange yrker krever dokumentert kompetanse eller autorisasjon", "Many occupations require documented competence or authorisation"),
        "wrongs": [
            ("Ingen yrker krever dokumentasjon", "No occupations require documentation"),
            ("Autorisasjon gjelder bare for idrett", "Authorisation applies only to sport"),
            ("Du kan praktisere alle yrker uten krav", "You can practise all occupations with no requirements"),
        ],
        "exp": (
            "Mange yrker krever dokumentert kompetanse eller autorisasjon.",
            "Many occupations require documented competence or authorisation.",
        ),
        "stems": [
            ("Hva gjelder for noen yrker før du kan praktisere dem?", "What applies to some occupations before you can practise them?"),
            ("Hvilken påstand om autorisasjon i arbeidslivet er riktig?", "Which statement about authorisation in working life is correct?"),
            ("Du vil jobbe i et regulert yrke. Hva kan kreves?", "You want to work in a regulated occupation. What may be required?"),
            ("Hvorfor kan medbrakt utdanning trenge godkjenning?", "Why may education from abroad need recognition?"),
        ],
    },
    {
        "correct": ("De kan hjelpe nyankomne inn i arbeid", "They can help newcomers into work"),
        "wrongs": [
            ("De erstatter all skatt for alltid", "They replace all tax forever"),
            ("De gjelder bare for turister på ferie", "They apply only to tourists on holiday"),
            ("De forbyr norskopplæring", "They ban Norwegian language training"),
        ],
        "exp": (
            "Introduksjonsprogram og norskopplæring kan hjelpe nyankomne inn i arbeid. Reglene avhenger av situasjonen.",
            "Introduction programmes and Norwegian language training can help newcomers into work. The rules depend on the situation.",
        ),
        "stems": [
            ("Hvordan kan introduksjonsprogram hjelpe nyankomne?", "How can an introduction programme help newcomers?"),
            ("Hvilken påstand om introduksjonsprogram og arbeid er riktig?", "Which statement about the introduction programme and work is correct?"),
            ("En nyankommen vil inn i arbeidslivet. Hva kan hjelpe?", "A newcomer wants to enter working life. What can help?"),
            ("Hvorfor er norskopplæring relevant for jobb?", "Why is Norwegian language training relevant for work?"),
        ],
    },
    {
        "correct": ("Streikerett finnes, selv om trepartssamarbeid er vanlig", "A right to strike exists, even though tripartite cooperation is common"),
        "wrongs": [
            ("Streik er alltid ulovlig for alle", "Strike is always illegal for everyone"),
            ("Bare arbeidsgivere kan streike", "Only employers may strike"),
            ("Norge har aldri konflikter i arbeidslivet", "Norway never has conflicts in working life"),
        ],
        "exp": (
            "Trepartssamarbeid har bidratt til relativt stabile forhold, men det finnes også konflikter og streikerett.",
            "Tripartite cooperation has contributed to relatively stable conditions, but conflicts and the right to strike also exist.",
        ),
        "stems": [
            ("Finnes det streikerett i norsk arbeidsliv?", "Does a right to strike exist in Norwegian working life?"),
            ("Hvilken påstand om streik er riktig?", "Which statement about strikes is correct?"),
            ("Hvorfor kan det likevel bli arbeidskonflikt i Norge?", "Why can there still be a labour conflict in Norway?"),
            ("Hva gjelder for streik ved siden av samarbeid mellom partene?", "What applies to strikes alongside cooperation between the parties?"),
        ],
    },
    {
        "correct": ("De har også rettigheter", "They also have rights"),
        "wrongs": [
            ("De har ingen arbeidsrettigheter", "They have no labour rights"),
            ("De kan lovlig betales under alle minstekrav uten unntak", "They may legally be paid below all minimum standards with no exceptions"),
            ("De er unntatt arbeidsmiljøloven alltid", "They are always exempt from the Working Environment Act"),
        ],
        "exp": (
            "Utenlandske arbeidstakere har også rettigheter. Ulovlig arbeid og utnytting bekjempes av myndighetene.",
            "Foreign workers also have rights. Illegal work and exploitation are combated by the authorities.",
        ),
        "stems": [
            ("Hva gjelder for utenlandske arbeidstakere i Norge?", "What applies to foreign workers in Norway?"),
            ("Hvilken påstand om utenlandske arbeidstakere er riktig?", "Which statement about foreign workers is correct?"),
            ("En utenlandsk kollega spør om hen har rettigheter på jobben. Hva er sant?", "A foreign colleague asks whether they have rights at work. What is true?"),
            ("Hvorfor er ulovlig arbeid et problem myndighetene bekjemper?", "Why is illegal work a problem the authorities combat?"),
        ],
    },
    {
        "correct": ("Arbeidstid er regulert", "Working hours are regulated"),
        "wrongs": [
            ("Arbeidstid er helt uten regler", "Working hours have no rules at all"),
            ("Bare barn bestemmer arbeidstid for voksne", "Only children set working hours for adults"),
            ("Arbeidsmiljøloven gjelder ikke arbeidstid", "The Working Environment Act does not cover working hours"),
        ],
        "exp": (
            "Arbeidsmiljøloven handler blant annet om arbeidstid. Arbeidstid er regulert.",
            "The Working Environment Act covers working hours, among other things. Working hours are regulated.",
        ),
        "stems": [
            ("Hva gjelder for arbeidstid i Norge?", "What applies to working hours in Norway?"),
            ("Hvilken påstand om arbeidstid er riktig?", "Which statement about working hours is correct?"),
            ("Kan arbeidsgiver fritt sette ubegrenset arbeidstid uten regler?", "May the employer freely set unlimited working hours with no rules?"),
            ("Hva regulerer arbeidsmiljøloven blant annet, i tillegg til sikkerhet?", "What does the Working Environment Act regulate, among other things, in addition to safety?"),
        ],
    },
    {
        "correct": ("Dagpenger kan være aktuelt etter vilkår", "Unemployment benefit may apply under conditions"),
        "wrongs": [
            ("Alle får dagpenger uten søknad og vilkår", "Everyone gets unemployment benefit with no application or conditions"),
            ("Dagpenger utbetales av skolen", "Unemployment benefit is paid by the school"),
            ("Ledighet gir aldri noen ytelse", "Unemployment never gives any benefit"),
        ],
        "exp": (
            "Ved permittering eller ledighet kan dagpenger være aktuelt. Ordningen har vilkår, så sjekk NAV.",
            "In layoffs or unemployment, unemployment benefit may apply. The scheme has conditions, so check NAV.",
        ),
        "stems": [
            ("Hva kan være aktuelt hvis du mister jobben?", "What may apply if you lose your job?"),
            ("Hvilken påstand om dagpenger er riktig?", "Which statement about unemployment benefit is correct?"),
            ("Du blir permittert. Hvem bør du kontakte om mulig ytelse?", "You are laid off. Whom should you contact about a possible benefit?"),
            ("Hvorfor må du sjekke NAV ved arbeidsledighet?", "Why must you check NAV in case of unemployment?"),
        ],
    },
    {
        "correct": ("NAV kan hjelpe med foreldrepenger etter vilkår", "NAV can help with parental benefits under conditions"),
        "wrongs": [
            ("Foreldrepenger gis bare av arbeidsgiver uten regler", "Parental benefits are given only by the employer with no rules"),
            ("NAV har ingen rolle ved fødsel og omsorg", "NAV has no role in birth and care"),
            ("Foreldrepenger gjelder bare for besteforeldre", "Parental benefits apply only to grandparents"),
        ],
        "exp": (
            "NAV hjelper blant annet med foreldrepenger. Vilkår og detaljer må sjekkes hos NAV.",
            "NAV helps with parental benefits, among other things. Conditions and details must be checked with NAV.",
        ),
        "stems": [
            ("Hvem kan hjelpe med foreldrepenger?", "Who can help with parental benefits?"),
            ("Hvilken påstand om foreldrepenger er riktig?", "Which statement about parental benefits is correct?"),
            ("Dere venter barn og trenger inntektssikring. Hva er en relevant etat?", "You are expecting a child and need income security. Which agency is relevant?"),
            ("Hva kan NAV bidra med knyttet til omsorg for barn?", "What can NAV contribute related to care for children?"),
        ],
    },
    {
        "correct": ("NAV kan hjelpe med pensjon etter vilkår", "NAV can help with pensions under conditions"),
        "wrongs": [
            ("Pensjon finnes ikke i Norge", "Pensions do not exist in Norway"),
            ("Bare private klubber utbetaler all pensjon", "Only private clubs pay all pensions"),
            ("Pensjon erstatter skatt for alle unge", "Pensions replace tax for all young people"),
        ],
        "exp": (
            "Norge er en velferdsstat med ordninger ved alderdom. NAV hjelper blant annet med pensjon; sjekk vilkår.",
            "Norway is a welfare state with schemes in old age. NAV helps with pensions, among other things; check the conditions.",
        ),
        "stems": [
            ("Hvem kan hjelpe med pensjon?", "Who can help with pensions?"),
            ("Hvilken påstand om pensjon og NAV er riktig?", "Which statement about pensions and NAV is correct?"),
            ("En eldre arbeidstaker spør om alderdom og trygd. Hva er sant?", "An older employee asks about old age and social security. What is true?"),
            ("Hva er en del av velferden ved alderdom?", "What is part of welfare in old age?"),
        ],
    },
]
