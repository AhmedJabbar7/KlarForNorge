"""25 exam-stable facts × 4 stems = 100 questions for free-independent-life."""

FACTS = [
    {
        "correct": ("Voksne bestemmer over eget liv innenfor loven", "Adults decide over their own lives within the law"),
        "wrongs": [
            ("Familien kan alltid overstyre en voksen, også mot loven", "The family can always overrule an adult, even against the law"),
            ("Bare menn har rett til å ta egne valg", "Only men have the right to make their own choices"),
            ("Voksne må spørre arbeidsgiveren før de gifter seg", "Adults must ask their employer before they marry"),
        ],
        "exp": (
            "Myndige personer har rett til å styre eget liv, så lenge de følger norsk lov.",
            "Adults of legal age have the right to run their own lives, as long as they follow Norwegian law.",
        ),
        "stems": [
            ("Hva gjelder for voksnes rett til å styre eget liv i Norge?", "What applies to adults' right to run their own lives in Norway?"),
            ("Hvilken påstand om selvbestemmelse for voksne er riktig?", "Which statement about self-determination for adults is correct?"),
            ("En voksen vil flytte og ta utdanning. Hvem har hovedansvaret for valget?", "An adult wants to move and study. Who has the main responsibility for the choice?"),
            ("Hvorfor kan ikke slektninger lovlig tvinge en voksen til livsvalg?", "Why can relatives not legally force an adult into life choices?"),
        ],
    },
    {
        "correct": ("Tvangsekteskap er forbudt", "Forced marriage is forbidden"),
        "wrongs": [
            ("Tvangsekteskap er tillatt hvis familien er enig", "Forced marriage is allowed if the family agrees"),
            ("Tvangsekteskap er bare forbudt for norske statsborgere", "Forced marriage is forbidden only for Norwegian citizens"),
            ("Tvangsekteskap er en privatsak politiet ikke kan røre", "Forced marriage is a private matter the police cannot touch"),
        ],
        "exp": (
            "Ekteskap skal inngås frivillig. Å tvinge noen til å gifte seg er straffbart.",
            "Marriage must be entered into voluntarily. Forcing someone to marry is a criminal offence.",
        ),
        "stems": [
            ("Hva er sant om tvangsekteskap i Norge?", "What is true about forced marriage in Norway?"),
            ("Hvilken påstand om ekteskap og tvang er riktig?", "Which statement about marriage and coercion is correct?"),
            ("Familien sier at du må gifte deg mot din vilje. Hva gjelder i loven?", "The family says you must marry against your will. What does the law say?"),
            ("Hvorfor er samtykke nødvendig for et gyldig, lovlig ekteskap?", "Why is consent necessary for a valid, lawful marriage?"),
        ],
    },
    {
        "correct": ("Kjønnslemlestelse er forbudt", "Female genital mutilation is forbidden"),
        "wrongs": [
            ("Kjønnslemlestelse er tillatt som religiøs rett", "Female genital mutilation is allowed as a religious right"),
            ("Kjønnslemlestelse er bare forbudt på sykehus, ikke hjemme", "Female genital mutilation is forbidden only in hospitals, not at home"),
            ("Foreldre kan fritt velge kjønnslemlestelse for døtre", "Parents may freely choose female genital mutilation for daughters"),
        ],
        "exp": (
            "Kjønnslemlestelse av jenter og kvinner er forbudt i Norge, også hvis det planlegges i utlandet.",
            "Female genital mutilation of girls and women is forbidden in Norway, including if it is planned abroad.",
        ),
        "stems": [
            ("Hva er sant om kjønnslemlestelse i Norge?", "What is true about female genital mutilation in Norway?"),
            ("Hvilken påstand om kjønnslemlestelse er riktig?", "Which statement about female genital mutilation is correct?"),
            ("Noen vil ta en jente til utlandet for inngrep på kjønnsorganene. Hva gjelder?", "Someone wants to take a girl abroad for genital cutting. What applies?"),
            ("Hvorfor kan ikke tradisjon gjøre kjønnslemlestelse lovlig?", "Why can tradition not make female genital mutilation legal?"),
        ],
    },
    {
        "correct": ("Vold i nære relasjoner er straffbart", "Domestic violence is a criminal offence"),
        "wrongs": [
            ("Vold mot ektefelle er en privatsak uten straff", "Violence against a spouse is a private matter without punishment"),
            ("Bare fysisk vold mellom fremmede er ulovlig", "Only physical violence between strangers is illegal"),
            ("Offeret må alltid anmelde via arbeidsgiver", "The victim must always report via the employer"),
        ],
        "exp": (
            "Vold, trusler og mishandling i hjemmet er straffbart. Ingen har rett til å slå partner eller barn.",
            "Violence, threats and abuse in the home are criminal. No one has the right to hit a partner or child.",
        ),
        "stems": [
            ("Hva er sant om vold i nære relasjoner?", "What is true about domestic violence?"),
            ("Hvilken påstand om familievold er riktig?", "Which statement about family violence is correct?"),
            ("En ektefelle slår den andre hjemme. Er dette lovlig?", "One spouse hits the other at home. Is this legal?"),
            ("Hvorfor er hjemmet ikke et fristed for vold?", "Why is the home not a sanctuary for violence?"),
        ],
    },
    {
        "correct": ("Ved akutt fare kan du ringe politiet på 112", "In acute danger you can call the police on 112"),
        "wrongs": [
            ("112 er bare for å bestille pass", "112 is only for ordering a passport"),
            ("Politiet kan ikke hjelpe ved vold i hjemmet", "The police cannot help with violence in the home"),
            ("Du må ha advokat før du ringer 112", "You must have a lawyer before you call 112"),
        ],
        "exp": (
            "112 er nødnummer til politiet. Ved fare for liv og helse skal du varsle nødetatene.",
            "112 is the emergency number for the police. If life and health are in danger, you should alert the emergency services.",
        ),
        "stems": [
            ("Hvem ringer du ved akutt fare og behov for politi?", "Whom do you call in acute danger when you need the police?"),
            ("Hvilken påstand om nødnummer 112 er riktig?", "Which statement about emergency number 112 is correct?"),
            ("Noen truer deg med vold akkurat nå. Hva kan du gjøre?", "Someone is threatening you with violence right now. What can you do?"),
            ("Hvorfor finnes et eget nødnummer til politiet?", "Why is there a dedicated emergency number for the police?"),
        ],
    },
    {
        "correct": ("Krisesentre kan gi beskyttelse og hjelp til voldsutsatte", "Crisis centres can give protection and help to people exposed to violence"),
        "wrongs": [
            ("Krisesentre tar bare imot menn uten barn", "Crisis centres only receive men without children"),
            ("Krisesentre krever at familien godkjenner oppholdet", "Crisis centres require the family to approve the stay"),
            ("Krisesentre er bare åpne for statsansatte", "Crisis centres are only open to state employees"),
        ],
        "exp": (
            "Kommunene har krisesentertilbud. Dit kan voldsutsatte henvende seg for råd, beskyttelse og praktisk hjelp.",
            "Municipalities have crisis-centre services. People exposed to violence can go there for advice, protection and practical help.",
        ),
        "stems": [
            ("Hva kan et krisesenter bidra med?", "What can a crisis centre provide?"),
            ("Hvilken påstand om krisesentre er riktig?", "Which statement about crisis centres is correct?"),
            ("Du blir utsatt for vold hjemme og trenger et trygt sted. Hvor kan du søke hjelp?", "You are exposed to violence at home and need a safe place. Where can you seek help?"),
            ("Hvorfor finnes krisesentre i tillegg til politiet?", "Why do crisis centres exist in addition to the police?"),
        ],
    },
    {
        "correct": ("Negativ sosial kontroll er uakseptabelt og kan være straffbart", "Negative social control is unacceptable and can be criminal"),
        "wrongs": [
            ("Negativ sosial kontroll er en plikt i alle familier", "Negative social control is a duty in all families"),
            ("Å isolere noen fra venner er alltid lovlig oppdragelse", "Isolating someone from friends is always lawful upbringing"),
            ("Bare skolen kan utøve negativ sosial kontroll", "Only the school can exercise negative social control"),
        ],
        "exp": (
            "Press, isolasjon og kontroll som hindrer en person i å bruke sine rettigheter, kalles ofte negativ sosial kontroll.",
            "Pressure, isolation and control that stop a person from using their rights are often called negative social control.",
        ),
        "stems": [
            ("Hva er sant om negativ sosial kontroll?", "What is true about negative social control?"),
            ("Hvilken påstand om kontroll i familien er riktig?", "Which statement about control in the family is correct?"),
            ("Noen tar mobilen og nekter deg å treffe venner for å styre deg. Hva kan dette være?", "Someone takes your phone and forbids you from seeing friends in order to control you. What can this be?"),
            ("Hvorfor er det galt å hindre andre i å bruke lovlige rettigheter?", "Why is it wrong to stop others from using lawful rights?"),
        ],
    },
    {
        "correct": ("Du har religionsfrihet", "You have freedom of religion"),
        "wrongs": [
            ("Staten velger religion for alle innbyggere", "The state chooses religion for all residents"),
            ("Bare én religion er tillatt i Norge", "Only one religion is allowed in Norway"),
            ("Religionsfrihet gjelder bare menn over 50", "Freedom of religion applies only to men over 50"),
        ],
        "exp": (
            "Du kan ha en religion, bytte religion eller ikke ha noen religion, innenfor loven.",
            "You may have a religion, change religion or have no religion, within the law.",
        ),
        "stems": [
            ("Hva gjelder for religion i Norge?", "What applies to religion in Norway?"),
            ("Hvilken påstand om religionsfrihet er riktig?", "Which statement about freedom of religion is correct?"),
            ("En voksen vil praktisere en annen tro enn familiens. Hva har personen rett til?", "An adult wants to practise a faith other than the family's. What right does the person have?"),
            ("Hvorfor kan ikke myndighetene pålegge deg en tro?", "Why can the authorities not impose a faith on you?"),
        ],
    },
    {
        "correct": ("Du har rett til å forlate en religion", "You have the right to leave a religion"),
        "wrongs": [
            ("Det er ulovlig å melde seg ut av et trossamfunn", "It is illegal to leave a faith community"),
            ("Bare presten kan tillate utmelding", "Only a priest can allow withdrawal"),
            ("Barn av medlemmer kan aldri velge annerledes som voksne", "Children of members can never choose differently as adults"),
        ],
        "exp": (
            "Religionsfrihet omfatter også retten til å ikke tro, og til å melde seg ut.",
            "Freedom of religion also includes the right not to believe, and to resign membership.",
        ),
        "stems": [
            ("Hva er sant om å forlate en religion?", "What is true about leaving a religion?"),
            ("Hvilken påstand om utmelding av trossamfunn er riktig?", "Which statement about leaving a faith community is correct?"),
            ("En voksen vil ikke lenger tilhøre familiens trossamfunn. Hva gjelder?", "An adult no longer wants to belong to the family's faith community. What applies?"),
            ("Hvorfor er retten til å tre ut en del av religionsfriheten?", "Why is the right to leave part of freedom of religion?"),
        ],
    },
    {
        "correct": ("Du bestemmer selv over din seksualitet og kropp, med samtykke mellom voksne", "You decide over your own sexuality and body, with consent between adults"),
        "wrongs": [
            ("Familien eier den voksnes kropp og seksualitet", "The family owns the adult's body and sexuality"),
            ("Samtykke er unødvendig mellom ektefeller", "Consent is unnecessary between spouses"),
            ("Bare menn har seksuell selvbestemmelse", "Only men have sexual self-determination"),
        ],
        "exp": (
            "Seksuell omgang krever frivillighet. Voldtekt og seksuell tvang er straffbart, også i ekteskap.",
            "Sexual activity requires willingness. Rape and sexual coercion are criminal, including in marriage.",
        ),
        "stems": [
            ("Hva gjelder for seksuell selvbestemmelse?", "What applies to sexual self-determination?"),
            ("Hvilken påstand om samtykke er riktig?", "Which statement about consent is correct?"),
            ("En ektefelle sier nei til sex. Hva har den andre rett til?", "A spouse says no to sex. What right does the other person have?"),
            ("Hvorfor er samtykke nødvendig også mellom partnere?", "Why is consent necessary also between partners?"),
        ],
    },
    {
        "correct": ("Æresrelatert vold er ulovlig", "Honour-related violence is illegal"),
        "wrongs": [
            ("Vold er tillatt for å beskytte familiens ære", "Violence is allowed to protect the family's honour"),
            ("Ære går foran norsk straffelov", "Honour ranks above the Norwegian Penal Code"),
            ("Bare kvinner kan straffes for æresvold", "Only women can be punished for honour-related violence"),
        ],
        "exp": (
            "Ingen kan bruke «ære» som unnskyldning for trusler, vold eller tvang. Det er straffbart.",
            "No one may use “honour” as an excuse for threats, violence or coercion. It is a criminal offence.",
        ),
        "stems": [
            ("Hva er sant om æresrelatert vold?", "What is true about honour-related violence?"),
            ("Hvilken påstand om ære og vold er riktig?", "Which statement about honour and violence is correct?"),
            ("Noen truer med vold fordi de mener du har skjemt ut slekten. Hva gjelder?", "Someone threatens violence because they think you have shamed the family. What applies?"),
            ("Hvorfor kan ikke ære gjøre vold lovlig?", "Why can honour not make violence legal?"),
        ],
    },
    {
        "correct": ("Du har rett til å velge ektefelle eller samboer selv", "You have the right to choose your spouse or partner yourself"),
        "wrongs": [
            ("Bare faren kan velge ektefelle for voksne barn", "Only the father may choose a spouse for adult children"),
            ("Kommunen gifter bort alle innbyggere", "The municipality marries off all residents"),
            ("Kjærlighetsekteskap er forbudt", "Love marriages are forbidden"),
        ],
        "exp": (
            "Voksne velger selv om og hvem de vil gifte seg eller bo sammen med, så lenge ekteskapet er frivillig og lovlig.",
            "Adults choose for themselves whether and whom to marry or live with, as long as the marriage is voluntary and lawful.",
        ),
        "stems": [
            ("Hvem velger ektefelle for en voksen i Norge?", "Who chooses a spouse for an adult in Norway?"),
            ("Hvilken påstand om valg av partner er riktig?", "Which statement about choosing a partner is correct?"),
            ("Foreldrene har funnet en ektefelle du ikke vil ha. Hva har du rett til?", "The parents have found a spouse you do not want. What right do you have?"),
            ("Hvorfor er fritt partnervalg en del av et fritt liv?", "Why is free choice of partner part of an independent life?"),
        ],
    },
    {
        "correct": ("Trusler og tvang er straffbare", "Threats and coercion are criminal offences"),
        "wrongs": [
            ("Trusler er tillatt hvis de skjer i familien", "Threats are allowed if they happen in the family"),
            ("Tvang er lov når målet er ekteskap", "Coercion is legal when the goal is marriage"),
            ("Bare fysiske slag kan være ulovlige, aldri trusler", "Only physical blows can be illegal, never threats"),
        ],
        "exp": (
            "Å true eller tvinge noen for å styre livet deres er ulovlig, også uten slag.",
            "Threatening or forcing someone in order to control their life is illegal, even without blows.",
        ),
        "stems": [
            ("Hva er sant om trusler og tvang?", "What is true about threats and coercion?"),
            ("Hvilken påstand om psykisk press og straff er riktig?", "Which statement about psychological pressure and punishment is correct?"),
            ("Noen sier at de vil skade deg hvis du ikke adlyder. Hva kan dette være?", "Someone says they will harm you if you do not obey. What can this be?"),
            ("Hvorfor er trusler mer enn «bare ord» i loven?", "Why are threats more than “just words” in the law?"),
        ],
    },
    {
        "correct": ("Det er lov å skilles", "It is legal to divorce"),
        "wrongs": [
            ("Skilsmisse er forbudt for alle", "Divorce is forbidden for everyone"),
            ("Bare menn kan søke om skilsmisse", "Only men can apply for divorce"),
            ("Skilsmisse krever samtykke fra hele slekten", "Divorce requires consent from the whole family"),
        ],
        "exp": (
            "Ekteskap kan oppløses etter reglene i ekteskapsloven. Ingen kan tvinges til å bli i et ekteskap.",
            "Marriage can be dissolved under the Marriage Act. No one can be forced to stay in a marriage.",
        ),
        "stems": [
            ("Er det lov å skilles i Norge?", "Is it legal to divorce in Norway?"),
            ("Hvilken påstand om å avslutte ekteskap er riktig?", "Which statement about ending a marriage is correct?"),
            ("En person vil ut av et ulykkelig ekteskap. Hva er mulig?", "A person wants out of an unhappy marriage. What is possible?"),
            ("Hvorfor kan ikke familien forby en lovlig skilsmisse?", "Why can the family not forbid a lawful divorce?"),
        ],
    },
    {
        "correct": ("Barn kan ikke giftes bort", "Children cannot be married off"),
        "wrongs": [
            ("Barneekteskap er tillatt med foreldrenes signatur", "Child marriage is allowed with the parents' signature"),
            ("Jenter kan giftes bort fra 12-årsalderen", "Girls may be married off from the age of 12"),
            ("Utenlandske barneekteskap må alltid godtas i Norge", "Foreign child marriages must always be accepted in Norway"),
        ],
        "exp": (
            "Ekteskap krever at partene er gamle nok etter norsk lov. Barn skal ikke tvinges inn i ekteskap.",
            "Marriage requires that the parties are old enough under Norwegian law. Children must not be forced into marriage.",
        ),
        "stems": [
            ("Hva gjelder for ekteskap og barn?", "What applies to marriage and children?"),
            ("Hvilken påstand om barneekteskap er riktig?", "Which statement about child marriage is correct?"),
            ("Noen planlegger å gifte bort en mindreårig. Hva er utgangspunktet i loven?", "Someone plans to marry off a minor. What is the starting point in the law?"),
            ("Hvorfor er ekteskap for barn ulovlig?", "Why is marriage for children illegal?"),
        ],
    },
    {
        "correct": ("Du kan søke hjelp selv om familien er imot det", "You can seek help even if the family is against it"),
        "wrongs": [
            ("Hjelpeapparatet krever skriftlig ja fra slekten", "Support services require written yes from the relatives"),
            ("Politiet avviser deg hvis familien ringer først", "The police turn you away if the family calls first"),
            ("Bare ektefellen kan kontakte krisesenter for deg", "Only a spouse can contact a crisis centre for you"),
        ],
        "exp": (
            "Retten til beskyttelse og råd avhenger ikke av familiens tillatelse.",
            "The right to protection and advice does not depend on the family's permission.",
        ),
        "stems": [
            ("Kan du kontakte politi eller krisesenter uten familiens samtykke?", "Can you contact the police or a crisis centre without the family's consent?"),
            ("Hvilken påstand om å søke hjelp er riktig?", "Which statement about seeking help is correct?"),
            ("Familien forbyr deg å ringe etter hjelp. Hva har du likevel rett til?", "The family forbids you to call for help. What right do you still have?"),
            ("Hvorfor trenger du ikke familiens godkjenning for å få beskyttelse?", "Why do you not need the family's approval to get protection?"),
        ],
    },
    {
        "correct": ("Kvinner og menn har like rettigheter", "Women and men have equal rights"),
        "wrongs": [
            ("Menn bestemmer alltid over kvinners pass og penger", "Men always decide over women's passports and money"),
            ("Kvinner har ikke rett til arbeid uten ektemannens ja", "Women have no right to work without the husband's yes"),
            ("Loven gir faren vetorett over datterens utdanning som voksen", "The law gives the father a veto over an adult daughter's education"),
        ],
        "exp": (
            "Likestilling betyr at kjønn ikke skal avgjøre grunnleggende rettigheter i samfunnet.",
            "Equality means that gender should not decide basic rights in society.",
        ),
        "stems": [
            ("Hva gjelder for kvinners og menns rettigheter?", "What applies to women's and men's rights?"),
            ("Hvilken påstand om likestilling i privatlivet er riktig?", "Which statement about equality in private life is correct?"),
            ("En mann nekter kona å ta jobb fordi hun er kvinne. Hva sier prinsippet om like rettigheter?", "A man forbids his wife to take a job because she is a woman. What does the principle of equal rights say?"),
            ("Hvorfor kan ikke kjønn alene frata noen retten til å styre eget liv?", "Why can gender alone not take away someone's right to run their own life?"),
        ],
    },
    {
        "correct": ("Å kontrollere noens telefon, penger eller bevegelsesfrihet kan være vold eller tvang", "Controlling someone's phone, money or freedom of movement can be violence or coercion"),
        "wrongs": [
            ("Å ta passet til en voksen er alltid lovlig omsorg", "Taking an adult's passport is always lawful care"),
            ("Bare slag teller, aldri økonomisk kontroll", "Only blows count, never economic control"),
            ("Å stenge noen inne hjemme er en rett for ektefellen", "Locking someone in at home is a right of the spouse"),
        ],
        "exp": (
            "Isolasjon, overvåking og økonomisk kontroll kan inngå i mishandling og negativ sosial kontroll.",
            "Isolation, surveillance and economic control can form part of abuse and negative social control.",
        ),
        "stems": [
            ("Hva kan kontroll av telefon, penger og bevegelse være?", "What can control of phone, money and movement be?"),
            ("Hvilken påstand om isolasjon og kontroll er riktig?", "Which statement about isolation and control is correct?"),
            ("Partneren tar BankID og passet ditt og nekter deg å gå ut. Hva kan dette være?", "Your partner takes your BankID and passport and forbids you to go out. What can this be?"),
            ("Hvorfor er det ikke «bare familie» når noen stenges inne?", "Why is it not “just family” when someone is locked in?"),
        ],
    },
    {
        "correct": ("Religion kan ikke rettferdiggjøre vold eller tvang", "Religion cannot justify violence or coercion"),
        "wrongs": [
            ("Straffeloven viker alltid for religiøse påbud om vold", "The Penal Code always yields to religious commands to use violence"),
            ("Trossamfunn står over politiet", "Faith communities rank above the police"),
            ("Vold i religionens navn er unntatt straff", "Violence in the name of religion is exempt from punishment"),
        ],
        "exp": (
            "Trosfrihet gir ikke rett til å skade andre. Norsk lov gjelder for alle.",
            "Freedom of belief does not give a right to harm others. Norwegian law applies to everyone.",
        ),
        "stems": [
            ("Kan religion gjøre vold lovlig i Norge?", "Can religion make violence legal in Norway?"),
            ("Hvilken påstand om tro og straffelov er riktig?", "Which statement about faith and the Penal Code is correct?"),
            ("Noen sier at troen krever at de straffer et familiemedlem. Hva gjelder?", "Someone says their faith requires them to punish a family member. What applies?"),
            ("Hvorfor stopper trosfriheten der andres kropp og frihet krenkes?", "Why does freedom of belief stop where others' bodies and freedom are violated?"),
        ],
    },
    {
        "correct": ("Du bestemmer over din egen kropp", "You decide over your own body"),
        "wrongs": [
            ("Slekten eier kroppene til voksne kvinner", "The relatives own the bodies of adult women"),
            ("Arbeidsgiveren kan kreve medisinske inngrep uten grunn", "The employer can demand medical procedures without reason"),
            ("Barnas kropper tilhører naboene", "Children's bodies belong to the neighbours"),
        ],
        "exp": (
            "Inngrep, sex og medisinske valg skal bygge på samtykke, med de unntak loven setter for barn og nødssituasjoner.",
            "Procedures, sex and medical choices should be based on consent, with the exceptions the law sets for children and emergencies.",
        ),
        "stems": [
            ("Hvem bestemmer over din kropp som voksen?", "Who decides over your body as an adult?"),
            ("Hvilken påstand om kroppslig selvbestemmelse er riktig?", "Which statement about bodily self-determination is correct?"),
            ("Noen vil tvinge deg til et inngrep du ikke vil ha. Hva er utgangspunktet?", "Someone wants to force you into a procedure you do not want. What is the starting point?"),
            ("Hvorfor er tvang mot kroppen i strid med et fritt liv?", "Why is coercion against the body contrary to a free life?"),
        ],
    },
    {
        "correct": ("Både kvinner og menn kan få hjelp mot vold", "Both women and men can get help against violence"),
        "wrongs": [
            ("Bare kvinner kan være ofre i loven", "Only women can be victims in the law"),
            ("Menn har ikke adgang til krisehjelp", "Men have no access to emergency help"),
            ("Politiet hjelper bare hvis offeret er norsk statsborger", "The police help only if the victim is a Norwegian citizen"),
        ],
        "exp": (
            "Vold er ulovlig uansett hvem som rammes. Hjelpetilbudet er ikke forbeholdt ett kjønn.",
            "Violence is illegal no matter who is affected. Support services are not reserved for one gender.",
        ),
        "stems": [
            ("Hvem kan søke hjelp mot vold i nære relasjoner?", "Who can seek help against domestic violence?"),
            ("Hvilken påstand om hjelp til voldsutsatte er riktig?", "Which statement about help for people exposed to violence is correct?"),
            ("En mann blir slått av partneren. Kan han kontakte politi og hjelpeapparat?", "A man is beaten by his partner. Can he contact the police and support services?"),
            ("Hvorfor er beskyttelse ikke bare for ett kjønn?", "Why is protection not only for one gender?"),
        ],
    },
    {
        "correct": ("Du har rett til å velge utdanning og arbeid innenfor loven, uten ulovlig tvang fra familien", "You have the right to choose education and work within the law, without unlawful family coercion"),
        "wrongs": [
            ("Familien kan lovlig stenge en voksen ute fra all utdanning", "The family may legally bar an adult from all education"),
            ("Bare sønner kan ta videregående skole", "Only sons may attend upper secondary school"),
            ("Arbeid krever skriftlig ja fra alle onkler", "Work requires written yes from all uncles"),
        ],
        "exp": (
            "Negativ sosial kontroll skal ikke hindre utdanning og deltakelse i arbeidslivet.",
            "Negative social control should not block education and participation in working life.",
        ),
        "stems": [
            ("Hva gjelder for valg av utdanning og jobb?", "What applies to choosing education and a job?"),
            ("Hvilken påstand om familiepress og arbeid er riktig?", "Which statement about family pressure and work is correct?"),
            ("Familien forbyr en voksen datter å ta fagbrev. Hva er i strid med et fritt liv?", "The family forbids an adult daughter from getting a trade certificate. What conflicts with an independent life?"),
            ("Hvorfor er utdanning en del av retten til å styre eget liv?", "Why is education part of the right to run your own life?"),
        ],
    },
    {
        "correct": ("Du har rett til beskyttelse mot vold, uavhengig av oppholdsgrunnlag i en nødssituasjon", "You have a right to protection against violence, regardless of residence status in an emergency"),
        "wrongs": [
            ("Uten pass kan politiet aldri varsles ved vold", "Without a passport the police can never be alerted in case of violence"),
            ("Bare de med fast jobb får krisehjelp", "Only those with a permanent job get emergency help"),
            ("Voldsutsatte uten norsk statsborgerskap har null rettigheter", "People exposed to violence without Norwegian citizenship have zero rights"),
        ],
        "exp": (
            "Ved fare skal du kunne varsle politiet. Retten til liv og sikkerhet gjelder, og hjelpeapparatet kan veilede videre.",
            "In danger you should be able to alert the police. The right to life and safety applies, and support services can guide you further.",
        ),
        "stems": [
            ("Hva gjelder for beskyttelse mot vold i en nødssituasjon?", "What applies to protection against violence in an emergency?"),
            ("Hvilken påstand om politihjelp ved vold er riktig?", "Which statement about police help in case of violence is correct?"),
            ("Du er redd for å anmelde fordi oppholdet er uavklart. Hva er likevel viktig ved akutt fare?", "You are afraid to report because your residence is unclear. What is still important in acute danger?"),
            ("Hvorfor skal nødssituasjoner håndteres av politiet uavhengig av papirene dine?", "Why should emergencies be handled by the police regardless of your papers?"),
        ],
    },
    {
        "correct": ("Ingen kan tvinges til å bli i et forhold", "No one can be forced to stay in a relationship"),
        "wrongs": [
            ("Samboere må ha familiens tillatelse for å flytte fra hverandre", "Cohabitants must have the family's permission to move apart"),
            ("Politiet kan tvinge deg tilbake til ektefellen", "The police can force you back to your spouse"),
            ("Å forlate en voldelig partner er ulovlig", "Leaving a violent partner is illegal"),
        ],
        "exp": (
            "Både ekteskap og samboerskap bygger på frivillighet. Du kan gå, og du kan søke hjelp.",
            "Both marriage and cohabitation are based on willingness. You can leave, and you can seek help.",
        ),
        "stems": [
            ("Hva er sant om å avslutte et parforhold?", "What is true about ending a relationship?"),
            ("Hvilken påstand om å forlate partneren er riktig?", "Which statement about leaving a partner is correct?"),
            ("En samboer nekter deg å flytte og tar nøklene. Hva har du rett til?", "A cohabitant forbids you to move and takes the keys. What right do you have?"),
            ("Hvorfor er det ulovlig å holde noen fast i et forhold med tvang?", "Why is it illegal to keep someone in a relationship by force?"),
        ],
    },
    {
        "correct": ("Hjelpetelefoner og krisehjelp kan brukes i tillegg til 112 når situasjonen ikke er akutt nød", "Helplines and crisis help can be used in addition to 112 when the situation is not acute emergency"),
        "wrongs": [
            ("Du må aldri kontakte andre enn naboen", "You must never contact anyone except the neighbour"),
            ("Bare Facebook-grupper er godkjent hjelp", "Only Facebook groups are approved help"),
            ("112 er det eneste nummeret som finnes i Norge", "112 is the only number that exists in Norway"),
        ],
        "exp": (
            "Ved fare for liv: 112. For råd og krisehjelp finnes også krisesentre og hjelpetelefoner; sjekk oppdaterte nummer hos offentlige sider.",
            "If life is in danger: 112. For advice and crisis help there are also crisis centres and helplines; check updated numbers on official pages.",
        ),
        "stems": [
            ("Hva kan du bruke når du trenger råd mot vold, men det ikke er akutt nød?", "What can you use when you need advice about violence but it is not an acute emergency?"),
            ("Hvilken påstand om hjelpetelefoner og 112 er riktig?", "Which statement about helplines and 112 is correct?"),
            ("Situasjonen er alvorlig, men ikke livstruende akkurat nå. Hva er et fornuftig steg?", "The situation is serious but not life-threatening right now. What is a sensible step?"),
            ("Hvorfor skilles akutt nødnummer fra annen kriseveiledning?", "Why is the acute emergency number separate from other crisis guidance?"),
        ],
    },
]
