"""25 exam-stable facts × 4 stems = 100 questions for human-rights-democracy."""

FACTS = [
    {
        "correct": ("Norges nasjonalforsamling", "Norway's national parliament"),
        "wrongs": [
            ("Norges høyesterett", "Norway's Supreme Court"),
            ("EUs parlament", "The EU parliament"),
            ("Bare et annet navn på regjeringen", "Only another name for the government"),
        ],
        "exp": (
            "Stortinget er den folkevalgte nasjonalforsamlingen. Der vedtas lover og statsbudsjett.",
            "The Storting is the elected national assembly. Laws and the national budget are passed there.",
        ),
        "stems": [
            ("Hva er Stortinget?", "What is the Storting?"),
            ("Hvilken påstand om Stortinget er riktig?", "Which statement about the Storting is correct?"),
            ("Hvilket organ er Norges nasjonalforsamling?", "Which body is Norway's national parliament?"),
            ("Hvorfor kalles Stortinget et parlament?", "Why is the Storting called a parliament?"),
        ],
    },
    {
        "correct": ("Norske statsborgere som er 18 år eller eldre", "Norwegian citizens aged 18 or older"),
        "wrongs": [
            ("Alle som bor i Norge, uansett alder og statsborgerskap", "Everyone living in Norway, regardless of age and citizenship"),
            ("Bare menn over 21 år", "Only men over 21"),
            ("Bare de som eier bolig", "Only those who own a home"),
        ],
        "exp": (
            "Ved stortingsvalg er det norske statsborgere som har fylt 18 år som har stemmerett.",
            "In parliamentary elections, Norwegian citizens who have turned 18 have the right to vote.",
        ),
        "stems": [
            ("Hvem kan stemme ved stortingsvalg i Norge?", "Who can vote in Norwegian parliamentary elections?"),
            ("Hvilken påstand om stemmerett til Stortinget er riktig?", "Which statement about the right to vote for the Storting is correct?"),
            ("En 17-åring uten norsk statsborgerskap vil stemme til Stortinget. Hva gjelder?", "A 17-year-old without Norwegian citizenship wants to vote for the Storting. What applies?"),
            ("Hvilke to hovedvilkår gjelder for å stemme ved stortingsvalg?", "Which two main conditions apply for voting in parliamentary elections?"),
        ],
    },
    {
        "correct": ("Det er forbudt", "It is illegal"),
        "wrongs": [
            ("Det er tillatt i arbeidslivet", "It is allowed at work"),
            ("Det gjelder bare for statsborgere, andre kan diskrimineres fritt", "It applies only to citizens; others may be freely discriminated against"),
            ("Det er påbudt i visse yrker", "It is required in certain jobs"),
        ],
        "exp": (
            "Diskriminering på grunn av for eksempel kjønn, etnisitet, religion eller funksjonsevne er forbudt.",
            "Discrimination on grounds such as gender, ethnicity, religion or disability is illegal.",
        ),
        "stems": [
            ("Hva er sant om diskriminering i Norge?", "What is true about discrimination in Norway?"),
            ("Hvilken påstand om diskrimineringsforbudet er riktig?", "Which statement about the ban on discrimination is correct?"),
            ("En arbeidsgiver avviser søkere bare på grunn av hudfarge. Hva er dette?", "An employer rejects applicants only because of skin colour. What is this?"),
            ("Hvorfor er det ulovlig å forskjellsbehandle uten saklig grunn på forbudte grunnlag?", "Why is it illegal to treat people differently without a lawful ground on prohibited grounds?"),
        ],
    },
    {
        "correct": ("For å finansiere fellesgoder som helse og skole", "To fund shared goods like health and school"),
        "wrongs": [
            ("For å betale kongen personlig som lønn alene", "To pay the king personally as salary alone"),
            ("Fordi skatt er en frivillig gave uten formål", "Because tax is a voluntary gift with no purpose"),
            ("Bare for å finansiere idrettslag i utlandet", "Only to fund sports clubs abroad"),
        ],
        "exp": (
            "Skatt og avgifter finansierer felles tjenester som helsevesen, skole og infrastruktur.",
            "Taxes and duties fund shared services such as healthcare, school and infrastructure.",
        ),
        "stems": [
            ("Hvorfor betaler mange skatt i Norge?", "Why do many people pay tax in Norway?"),
            ("Hvilken påstand om skatteformål er riktig?", "Which statement about the purpose of tax is correct?"),
            ("Du ser trekk på lønnsslippen. Hva er et hovedformål med skatten?", "You see a deduction on the payslip. What is a main purpose of the tax?"),
            ("Hvordan henger skatt sammen med offentlige fellesgoder?", "How does tax connect to public shared goods?"),
        ],
    },
    {
        "correct": ("Makten er delt mellom Storting, regjering og domstoler", "Power is divided between the Storting, the government and the courts"),
        "wrongs": [
            ("All makt samles hos politiet alene", "All power is gathered in the police alone"),
            ("Kongen eier alle tre statsmakter personlig uten Grunnlov", "The king owns all three branches personally without a Constitution"),
            ("Kommunen er den eneste statsmakten", "The municipality is the only branch of government"),
        ],
        "exp": (
            "Maktfordeling skal hindre at én instans både lager lover, styrer og dømmer uten kontroll.",
            "Separation of powers should prevent one body from making laws, governing and judging without checks.",
        ),
        "stems": [
            ("Hva betyr maktfordeling i Norge?", "What does separation of powers mean in Norway?"),
            ("Hvilken påstand om de tre statsmaktene er riktig?", "Which statement about the three branches of government is correct?"),
            ("Hvem lager lover, hvem styrer, og hvem dømmer – i grove trekk?", "Who makes laws, who governs, and who judges — in outline?"),
            ("Hvorfor skal ikke samme organ både vedta og dømme uten skiller?", "Why should the same body not both decide and judge without distinctions?"),
        ],
    },
    {
        "correct": ("Regjeringen er den utøvende makten", "The government is the executive power"),
        "wrongs": [
            ("Regjeringen er Høyesterett", "The government is the Supreme Court"),
            ("Regjeringen vedtar Grunnloven alene hvert år", "The government adopts the Constitution alone every year"),
            ("Regjeringen erstatter alle valg", "The government replaces all elections"),
        ],
        "exp": (
            "Regjeringen iverksetter politikk og lover, og leder den sentrale forvaltningen.",
            "The government implements policy and laws, and leads central administration.",
        ),
        "stems": [
            ("Hvilken makt er regjeringen?", "Which branch is the government?"),
            ("Hvilken påstand om den utøvende makten er riktig?", "Which statement about the executive is correct?"),
            ("Hvem har ansvaret for å iverksette det Stortinget har vedtatt, nasjonalt?", "Who is responsible for implementing what the Storting has passed, nationally?"),
            ("Hvorfor kalles regjeringen utøvende og ikke lovgivende?", "Why is the government called executive and not legislative?"),
        ],
    },
    {
        "correct": ("Domstolene skal dømme uavhengig etter loven", "The courts shall judge independently according to the law"),
        "wrongs": [
            ("Dommere skal ringe statsministeren før hver dom", "Judges must call the prime minister before every judgment"),
            ("Stortinget dømmer i alle straffesaker", "The Storting judges all criminal cases"),
            ("Politiet kan oppheve Høyesterett", "The police can abolish the Supreme Court"),
        ],
        "exp": (
            "Uavhengige domstoler er en del av rettsstaten. Politikere skal ikke styre utfallet i enkeltsaker.",
            "Independent courts are part of the rule of law. Politicians should not steer the outcome in individual cases.",
        ),
        "stems": [
            ("Hva er sant om domstolenes uavhengighet?", "What is true about the independence of the courts?"),
            ("Hvilken påstand om å dømme etter loven er riktig?", "Which statement about judging according to the law is correct?"),
            ("En minister liker ikke en rettsavgjørelse. Kan hen bare omgjøre den?", "A minister dislikes a court decision. Can they simply overturn it?"),
            ("Hvorfor skal retten ikke være et politisk verktøy i enkeltsaker?", "Why should the court not be a political tool in individual cases?"),
        ],
    },
    {
        "correct": ("Grunnloven er Norges fremste lov", "The Constitution is Norway's highest law"),
        "wrongs": [
            ("Grunnloven er bare en turistbrosjyre", "The Constitution is only a tourist brochure"),
            ("Kommunale forskrifter går alltid foran Grunnloven", "Municipal regulations always rank above the Constitution"),
            ("Norge har ingen grunnlov", "Norway has no constitution"),
        ],
        "exp": (
            "Andre lover og vedtak skal holde seg innenfor Grunnloven. Den setter rammene for statsmaktene og mange rettigheter.",
            "Other laws and decisions must stay within the Constitution. It sets the framework for the branches of government and many rights.",
        ),
        "stems": [
            ("Hvilken stilling har Grunnloven i rettssystemet?", "What standing does the Constitution have in the legal system?"),
            ("Hvilken påstand om Grunnloven er riktig?", "Which statement about the Constitution is correct?"),
            ("Hva skjer i prinsippet hvis en vanlig lov strider mot Grunnloven?", "What happens in principle if an ordinary law conflicts with the Constitution?"),
            ("Hvorfor kalles Grunnloven den fremste loven?", "Why is the Constitution called the highest law?"),
        ],
    },
    {
        "correct": ("Du har ytringsfrihet, med de grensene loven setter", "You have freedom of expression, within the limits the law sets"),
        "wrongs": [
            ("Det er forbudt å kritisere myndighetene", "It is forbidden to criticise the authorities"),
            ("Bare staten kan ytre seg offentlig", "Only the state may express itself in public"),
            ("Ytringsfrihet betyr at trusler og hatefulle ytringer alltid er straffrie", "Freedom of expression means that threats and hate speech are always unpunished"),
        ],
        "exp": (
            "Ytringsfrihet er grunnleggende i demokratiet. Loven setter likevel grenser, for eksempel mot trusler.",
            "Freedom of expression is fundamental in a democracy. The law still sets limits, for example against threats.",
        ),
        "stems": [
            ("Hvilke grenser har ytringsfriheten i norsk rett?", "What limits does freedom of expression have in Norwegian law?"),
            ("Hvilken påstand om å si sin mening er riktig?", "Which statement about speaking your mind is correct?"),
            ("Du vil kritisere en politiker i avisen. Hva har du i utgangspunktet rett til?", "You want to criticise a politician in the newspaper. What right do you have in principle?"),
            ("Hvorfor er ytringsfrihet viktig for demokratiet?", "Why is freedom of expression important for democracy?"),
        ],
    },
    {
        "correct": ("Du har tros- og livssynsfrihet", "You have freedom of religion and belief"),
        "wrongs": [
            ("Staten tildeler religion til hver innbygger", "The state assigns a religion to each resident"),
            ("Bare én kirke er tillatt, alle andre er ulovlige", "Only one church is allowed; all others are illegal"),
            ("Livssynsfrihet gjelder bare i utlandet", "Freedom of belief applies only abroad"),
        ],
        "exp": (
            "Du kan tro, ikke tro, eller skifte livssyn, så lenge du følger loven og ikke krenker andres rettigheter med tvang.",
            "You may believe, not believe, or change belief, as long as you follow the law and do not violate others' rights with coercion.",
        ),
        "stems": [
            ("Hva gjelder for religion og livssyn?", "What applies to religion and belief?"),
            ("Hvilken påstand om trosfrihet er riktig?", "Which statement about freedom of religion is correct?"),
            ("En voksen vil skifte trossamfunn. Hva har personen rett til?", "An adult wants to change faith community. What right does the person have?"),
            ("Hvorfor er trosfrihet en menneskerett også i Norge?", "Why is freedom of religion a human right also in Norway?"),
        ],
    },
    {
        "correct": ("Rettigheter og plikter hører sammen", "Rights and duties belong together"),
        "wrongs": [
            ("Du har bare rettigheter, aldri plikter", "You have only rights, never duties"),
            ("Du har bare plikter, aldri rettigheter", "You have only duties, never rights"),
            ("Plikter gjelder bare barn, rettigheter bare staten", "Duties apply only to children, rights only to the state"),
        ],
        "exp": (
            "Demokratiet gir rettigheter, men innbyggere har også plikter, som å følge loven og bidra etter evne.",
            "Democracy gives rights, but residents also have duties, such as following the law and contributing according to ability.",
        ),
        "stems": [
            ("Hvordan henger rettigheter og plikter sammen?", "How do rights and duties belong together?"),
            ("Hvilken påstand om rett og plikt er riktig?", "Which statement about right and duty is correct?"),
            ("Kan du kreve alle rettigheter og samtidig ignorere loven?", "Can you demand all rights and at the same time ignore the law?"),
            ("Hvorfor nevnes plikter sammen med menneskerettigheter i samfunnskunnskap?", "Why are duties mentioned together with human rights in civic education?"),
        ],
    },
    {
        "correct": ("Kommunestyre- og fylkestingsvalg har egne regler; noen uten norske statsborgerskap kan stemme lokalt", "Municipal and county elections have their own rules; some people without Norwegian citizenship can vote locally"),
        "wrongs": [
            ("Utenlandske statsborgere kan alltid stemme til Stortinget", "Foreign citizens can always vote for the Storting"),
            ("Lokalvalg har nøyaktig samme stemmeregler som stortingsvalg for alle", "Local elections have exactly the same voting rules as parliamentary elections for everyone"),
            ("Ingen uten norsk pass kan noen gang stemme i noen valg", "No one without a Norwegian passport can ever vote in any election"),
        ],
        "exp": (
            "Stortingsvalg krever norsk statsborgerskap. Ved lokale valg kan visse bosatte uten norsk statsborgerskap ha stemmerett etter egne regler. Sjekk valgloven for detaljer.",
            "Parliamentary elections require Norwegian citizenship. In local elections certain residents without Norwegian citizenship may have the vote under separate rules. Check the Election Act for details.",
        ),
        "stems": [
            ("Hva er sant om stemmerett ved lokale valg sammenlignet med stortingsvalg?", "What is true about voting rights in local elections compared with parliamentary elections?"),
            ("Hvilken påstand om kommune- og fylkestingsvalg er riktig?", "Which statement about municipal and county elections is correct?"),
            ("En person bor i Norge, men er ikke norsk statsborger. Hva kan gjelde ved lokalvalg?", "A person lives in Norway but is not a Norwegian citizen. What may apply in local elections?"),
            ("Hvorfor skal man ikke blande stortingsvalg og lokalvalg når det gjelder hvem som kan stemme?", "Why should you not mix up parliamentary and local elections when it comes to who can vote?"),
        ],
    },
    {
        "correct": ("Norge er en rettsstat: makten er bundet av loven", "Norway is a state under the rule of law: power is bound by the law"),
        "wrongs": [
            ("Myndighetene kan straffe uten hjemmel i lov når de ønsker", "The authorities can punish without a legal basis whenever they wish"),
            ("Rettsstat betyr at politiet står over loven", "Rule of law means that the police rank above the law"),
            ("Loven gjelder bare for innvandrere, ikke for staten", "The law applies only to immigrants, not to the state"),
        ],
        "exp": (
            "I en rettsstat skal inngrep ha grunnlag i lov, og alle – også myndighetene – er underlagt loven.",
            "In a state under the rule of law, interventions must have a basis in law, and everyone — including the authorities — is subject to the law.",
        ),
        "stems": [
            ("Hva betyr det at Norge er en rettsstat?", "What does it mean that Norway is a state under the rule of law?"),
            ("Hvilken påstand om rettsstaten er riktig?", "Which statement about the rule of law is correct?"),
            ("Kan politiet gjøre hva som helst uten lovhjemmel?", "Can the police do anything at all without a legal basis?"),
            ("Hvorfor skal også staten følge loven?", "Why should the state also follow the law?"),
        ],
    },
    {
        "correct": ("Mennesker er likeverdige", "People are equal in worth"),
        "wrongs": [
            ("Loven rangerer mennesker etter etnisitet", "The law ranks people by ethnicity"),
            ("Menn har alltid flere grunnrettigheter enn kvinner", "Men always have more basic rights than women"),
            ("Likeverd gjelder bare for de med høy inntekt", "Equal worth applies only to those with high income"),
        ],
        "exp": (
            "Likeverd og likhet for loven er grunnverdier. Diskriminering er forbudt.",
            "Equal worth and equality before the law are basic values. Discrimination is forbidden.",
        ),
        "stems": [
            ("Hva er sant om likeverd i Norge?", "What is true about equal worth in Norway?"),
            ("Hvilken påstand om likestilling og likeverd er riktig?", "Which statement about equality and equal worth is correct?"),
            ("Hvorfor skal ikke kjønn eller bakgrunn avgjøre grunnleggende rettigheter?", "Why should gender or background not decide basic rights?"),
            ("Hva betyr det at alle har like menneskeverd?", "What does it mean that everyone has equal human worth?"),
        ],
    },
    {
        "correct": ("Alle er like for loven", "Everyone is equal before the law"),
        "wrongs": [
            ("Rike personer er unntatt straffeloven", "Wealthy people are exempt from the Penal Code"),
            ("Politikere kan aldri stilles til ansvar", "Politicians can never be held to account"),
            ("Loven gjelder bare i Oslo", "The law applies only in Oslo"),
        ],
        "exp": (
            "Ingen står over loven. Saksbehandling og straff skal følge regler, ikke vilkårlighet.",
            "No one is above the law. Case handling and punishment should follow rules, not arbitrariness.",
        ),
        "stems": [
            ("Hva betyr likhet for loven?", "What does equality before the law mean?"),
            ("Hvilken påstand om å være like for loven er riktig?", "Which statement about being equal before the law is correct?"),
            ("En kjent person bryter loven. Gjelder straffebestemmelsene likevel?", "A well-known person breaks the law. Do the penal provisions still apply?"),
            ("Hvorfor er vilkårlig forskjellsbehandling i strid med rettsstaten?", "Why is arbitrary unequal treatment contrary to the rule of law?"),
        ],
    },
    {
        "correct": ("Valg skal være frie og hemmelige", "Elections shall be free and secret"),
        "wrongs": [
            ("Arbeidsgiveren skal se hva du stemmer", "The employer shall see how you vote"),
            ("Familien kan tvinge deg til å vise stemmeseddelen", "The family can force you to show the ballot paper"),
            ("Det er forbudt å stemme uten å si valget høyt", "It is forbidden to vote without saying the choice out loud"),
        ],
        "exp": (
            "Hemmelig valg beskytter deg mot press. Ingen har rett til å tvinge deg til å røpe stemmen.",
            "A secret ballot protects you against pressure. No one has the right to force you to reveal your vote.",
        ),
        "stems": [
            ("Hvordan skal valg gjennomføres med hensyn til hemmelighold?", "How should elections be conducted with regard to secrecy?"),
            ("Hvilken påstand om hemmelig valg er riktig?", "Which statement about a secret ballot is correct?"),
            ("Noen krever å se stemmeseddelen din. Hva har du rett til?", "Someone demands to see your ballot paper. What right do you have?"),
            ("Hvorfor er hemmelig stemmegivning viktig mot press?", "Why is secret voting important against pressure?"),
        ],
    },
    {
        "correct": ("Du kan kritisere myndighetene uten å miste grunnleggende rettigheter av den grunn", "You can criticise the authorities without losing basic rights for that reason"),
        "wrongs": [
            ("Kritikk av regjeringen er alltid landsforræderi", "Criticism of the government is always treason"),
            ("Bare medlemmer av ett parti kan ytre politikk", "Only members of one party may express politics"),
            ("Aviser må ha tillatelse fra politiet for hver lederartikkel", "Newspapers must have police permission for every editorial"),
        ],
        "exp": (
            "Demokratiet tåler og trenger åpen debatt, også om makthavere. Straffeloven gjelder fortsatt mot trusler og visse andre ytringer.",
            "Democracy tolerates and needs open debate, including about those in power. The Penal Code still applies to threats and certain other expressions.",
        ),
        "stems": [
            ("Hva er sant om å kritisere makten?", "What is true about criticising those in power?"),
            ("Hvilken påstand om politisk ytring er riktig?", "Which statement about political expression is correct?"),
            ("Du er uenig i en lov. Kan du si det offentlig?", "You disagree with a law. Can you say so in public?"),
            ("Hvorfor er kritikk av myndighetene en del av demokratiet?", "Why is criticism of the authorities part of democracy?"),
        ],
    },
    {
        "correct": ("Du har krav på en rettferdig rettergang", "You are entitled to a fair trial"),
        "wrongs": [
            ("Dommeren kan dømme uten at du får vite saken", "The judge can convict without you knowing the case"),
            ("Forsvarer er forbudt i alle saker", "A defence lawyer is forbidden in all cases"),
            ("Skyld avgjøres av naboavstemning uten lov", "Guilt is decided by a neighbourhood vote without law"),
        ],
        "exp": (
            "Rettsstaten krever at saker behandles etter regler, med mulighet til å forsvare seg.",
            "The rule of law requires that cases are handled according to rules, with a chance to defend yourself.",
        ),
        "stems": [
            ("Hva har du krav på hvis du blir siktet i en straffesak?", "What are you entitled to if you are charged in a criminal case?"),
            ("Hvilken påstand om rettferdig rettergang er riktig?", "Which statement about a fair trial is correct?"),
            ("Kan staten straffe deg uten prosess og forsvar?", "Can the state punish you without process and defence?"),
            ("Hvorfor er rettferdig saksgang en menneskerett?", "Why is fair procedure a human right?"),
        ],
    },
    {
        "correct": ("Det er forsamlings- og foreningsfrihet", "There is freedom of assembly and association"),
        "wrongs": [
            ("Alle organisasjoner utenom staten er forbudt", "All organisations besides the state are forbidden"),
            ("Fredelige demonstrasjoner er alltid ulovlige", "Peaceful demonstrations are always illegal"),
            ("Bare ett parti kan holde møter", "Only one party may hold meetings"),
        ],
        "exp": (
            "Du kan som hovedregel danne foreninger og delta i fredelige ytringer og møter, innenfor loven.",
            "As a main rule you may form associations and take part in peaceful expression and meetings, within the law.",
        ),
        "stems": [
            ("Hva gjelder for å danne foreninger og samles fredelig?", "What applies to forming associations and gathering peacefully?"),
            ("Hvilken påstand om forsamlingsfrihet er riktig?", "Which statement about freedom of assembly is correct?"),
            ("En gruppe vil holde et lovlig, fredelig møte. Hva har de i utgangspunktet rett til?", "A group wants to hold a lawful, peaceful meeting. What right do they have in principle?"),
            ("Hvorfor er organisasjonsfrihet viktig i et demokrati?", "Why is freedom of association important in a democracy?"),
        ],
    },
    {
        "correct": ("Politiet skal følge loven når de bruker makt", "The police must follow the law when they use force"),
        "wrongs": [
            ("Politiet står helt fritt uten regler", "The police are completely free without rules"),
            ("Politiet kan aldri hjelpe innbyggere", "The police can never help residents"),
            ("Bare privatpersoner kan pågripe, ikke politiet", "Only private individuals may arrest, not the police"),
        ],
        "exp": (
            "Politiet har maktmidler, men de er bundet av lov og kontroll. Vilkårlig maktbruk er ulovlig.",
            "The police have powers, but they are bound by law and oversight. Arbitrary use of force is illegal.",
        ),
        "stems": [
            ("Hva gjelder for politiets bruk av makt?", "What applies to the police's use of force?"),
            ("Hvilken påstand om politi og lov er riktig?", "Which statement about the police and the law is correct?"),
            ("Kan politiet ignorere loven fordi de har uniform?", "Can the police ignore the law because they have a uniform?"),
            ("Hvorfor er kontroll med politiet en del av rettsstaten?", "Why is oversight of the police part of the rule of law?"),
        ],
    },
    {
        "correct": ("Regjeringen er avhengig av Stortingets tillit i det parlamentariske systemet", "The government depends on the Storting's confidence in the parliamentary system"),
        "wrongs": [
            ("Stortinget kan aldri stille spørsmål til regjeringen", "The Storting can never put questions to the government"),
            ("Regjeringen eier Stortinget som privat eiendom", "The government owns the Storting as private property"),
            ("Parlamentarisme betyr at domstolene velger statsminister uten valg", "Parliamentarism means that the courts elect the prime minister without elections"),
        ],
        "exp": (
            "I parlamentarismen må regjeringen ha tilstrekkelig støtte i nasjonalforsamlingen for å styre.",
            "In parliamentarism the government must have sufficient support in the national assembly in order to govern.",
        ),
        "stems": [
            ("Hva betyr parlamentarisme på et overordnet nivå?", "What does parliamentarism mean at a high level?"),
            ("Hvilken påstand om forholdet mellom regjering og Storting er riktig?", "Which statement about the relationship between government and Storting is correct?"),
            ("Hvem må regjeringen i hovedsak stå til ansvar overfor?", "To whom must the government mainly be accountable?"),
            ("Hvorfor kan ikke regjeringen ignorere Stortinget over tid?", "Why can the government not ignore the Storting over time?"),
        ],
    },
    {
        "correct": ("Menneskerettigheter beskytter alle som oppholder seg i landet, ikke bare statsborgere", "Human rights protect everyone staying in the country, not only citizens"),
        "wrongs": [
            ("Bare statsborgere har menneskeverd", "Only citizens have human worth"),
            ("Turister står utenfor all rettsbeskyttelse", "Tourists stand outside all legal protection"),
            ("Menneskerettigheter gjelder bare i utlandet", "Human rights apply only abroad"),
        ],
        "exp": (
            "Grunnleggende rettigheter som liv, forbud mot tortur og rettferdig rettergang gjelder mennesker, ikke bare innehavere av norsk pass.",
            "Basic rights such as life, the ban on torture and a fair trial apply to people, not only holders of a Norwegian passport.",
        ),
        "stems": [
            ("Hvem omfatter menneskerettighetene i Norge?", "Whom do human rights in Norway cover?"),
            ("Hvilken påstand om vern av mennesker er riktig?", "Which statement about the protection of people is correct?"),
            ("En person uten norsk statsborgerskap utsettes for vold. Har hen krav på rettsvern?", "A person without Norwegian citizenship is exposed to violence. Are they entitled to legal protection?"),
            ("Hvorfor er menneskerettigheter mer enn statsborgerrettigheter?", "Why are human rights more than citizenship rights?"),
        ],
    },
    {
        "correct": ("Kvinner og menn skal ha like rettigheter", "Women and men shall have equal rights"),
        "wrongs": [
            ("Grunnloven gir menn enerett til alle verv", "The Constitution gives men a monopoly on all offices"),
            ("Kvinner kan ikke stemme ved stortingsvalg", "Women cannot vote in parliamentary elections"),
            ("Likestilling er forbudt i arbeidslivet", "Gender equality is forbidden in working life"),
        ],
        "exp": (
            "Kjønnslikestilling er et offisielt prinsipp. Diskriminering på grunn av kjønn er forbudt.",
            "Gender equality is an official principle. Discrimination on grounds of gender is forbidden.",
        ),
        "stems": [
            ("Hva gjelder for kvinners og menns rettigheter i demokratiet?", "What applies to women's and men's rights in democracy?"),
            ("Hvilken påstand om kjønnslikestilling er riktig?", "Which statement about gender equality is correct?"),
            ("Kan loven gi menn enerett til politiske verv fordi de er menn?", "Can the law give men a monopoly on political offices because they are men?"),
            ("Hvorfor er likestilling en del av menneskerettighetene?", "Why is equality part of human rights?"),
        ],
    },
    {
        "correct": ("Du har plikt til å følge loven", "You have a duty to follow the law"),
        "wrongs": [
            ("Loven er frivillig for alle voksne", "The law is optional for all adults"),
            ("Bare turister må følge norsk lov", "Only tourists must follow Norwegian law"),
            ("Plikten til å følge loven gjelder bare om du stemte på valgvinneren", "The duty to follow the law applies only if you voted for the election winner"),
        ],
        "exp": (
            "Rettigheter i demokratiet forutsetter at innbyggere respekterer felles regler. Uenighet fremmes gjennom lovlige kanaler.",
            "Rights in a democracy presuppose that residents respect shared rules. Disagreement is advanced through lawful channels.",
        ),
        "stems": [
            ("Hvilken plikt har innbyggere overfor loven?", "What duty do residents have towards the law?"),
            ("Hvilken påstand om lovlydighet er riktig?", "Which statement about obeying the law is correct?"),
            ("Du er uenig i en regel. Kan du bare ignorere den?", "You disagree with a rule. Can you simply ignore it?"),
            ("Hvorfor er lovlydighet en del av samfunnskontrakten?", "Why is obeying the law part of the social contract?"),
        ],
    },
    {
        "correct": ("Du kan ikke straffes uten hjemmel i lov", "You cannot be punished without a basis in law"),
        "wrongs": [
            ("Myndighetene kan finne på straff etter innfall", "The authorities can invent punishment on a whim"),
            ("Naboene vedtar fengsel uten domstol", "The neighbours impose prison without a court"),
            ("Straff krever aldri lov, bare rykter", "Punishment never requires law, only rumours"),
        ],
        "exp": (
            "Legalitetsprinsippet betyr at inngrep som straff må ha grunnlag i gjeldende lov.",
            "The principle of legality means that interventions such as punishment must have a basis in current law.",
        ),
        "stems": [
            ("Hva kreves for at staten skal kunne straffe noen?", "What is required for the state to be able to punish someone?"),
            ("Hvilken påstand om legalitetsprinsippet er riktig?", "Which statement about the principle of legality is correct?"),
            ("Kan du fengsles for noe som ikke er straffbart i loven?", "Can you be imprisoned for something that is not a criminal offence in the law?"),
            ("Hvorfor må straff ha lovhjemmel?", "Why must punishment have a legal basis?"),
        ],
    },
]
