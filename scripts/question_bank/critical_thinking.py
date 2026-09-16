"""25 exam-stable facts × 4 stems = 100 questions for critical-thinking."""

FACTS = [
    {
        "correct": ("Å stille spørsmål om avsender, hensikt, fakta og kilder", "Asking questions about the sender, purpose, facts, and sources"),
        "wrongs": [
            ("Å tro på alt som står på nettet", "Believing everything that appears online"),
            ("Å dele koder og PIN med fremmede", "Sharing codes and PINs with strangers"),
            ("Å unngå alle offisielle nettsider", "Avoiding all official websites"),
        ],
        "exp": (
            "Kritisk tenkning betyr å stille spørsmål: Hvem sier dette? Hva er hensikten? Er påstanden støttet av fakta? Stemmer det med andre pålitelige kilder?",
            "Critical thinking means asking questions: Who is saying this? What is the purpose? Is the claim backed by facts? Does it match other reliable sources?",
        ),
        "stems": [
            ("Hva innebærer kritisk tenkning?", "What does critical thinking involve?"),
            ("Hvilken påstand om kritisk tenkning er riktig?", "Which statement about critical thinking is correct?"),
            ("Du leser en påstand i en chat. Hva bør du gjøre først?", "You read a claim in a chat. What should you do first?"),
            ("Hvorfor stiller man spørsmål til kilder og hensikt?", "Why does one ask questions about sources and purpose?"),
        ],
    },
    {
        "correct": ("Offisielle nettsider, for eksempel kommune, NAV, Skatteetaten og politiet", "Official websites, for example the municipality, NAV, the Tax Administration, and the police"),
        "wrongs": [
            ("Bare anonyme kommentarer i sosiale medier", "Only anonymous comments on social media"),
            ("Reklame som lover snarveier uten kilder", "Adverts that promise shortcuts with no sources"),
            ("Tilfeldige meldinger fra ukjente avsendere", "Random messages from unknown senders"),
        ],
        "exp": (
            "Offisielle nettsider er vanligvis beste sted for regler som gjelder deg, for eksempel kommune, NAV, Skatteetaten og politiet.",
            "Official websites are usually the best place for rules that apply to you, for example the municipality, NAV, the Tax Administration, and the police.",
        ),
        "stems": [
            ("Hvor bør du vanligvis sjekke regler som gjelder deg?", "Where should you usually check rules that apply to you?"),
            ("Hvilken påstand om offisiell informasjon er riktig?", "Which statement about official information is correct?"),
            ("Du lurer på en offentlig regel. Hvilken kilde er mest pålitelig?", "You wonder about a public rule. Which source is most reliable?"),
            ("Hvem publiserer vanligvis de mest pålitelige reglene for innbyggere?", "Who usually publishes the most reliable rules for residents?"),
        ],
    },
    {
        "correct": ("Beskytt koder og PIN, og del dem aldri", "Protect codes and PINs, and never share them"),
        "wrongs": [
            ("Send BankID-koder til den som ringer og sier de er banken", "Send BankID codes to whoever calls and says they are the bank"),
            ("Skriv PIN på en lapp ved maskinen", "Write the PIN on a note next to the computer"),
            ("Del innlogging med naboen for å hjelpe", "Share your login with a neighbour to help"),
        ],
        "exp": (
            "Elektronisk ID, blant annet BankID, brukes til innlogging. Passord, koder og PIN må beskyttes og skal ikke deles med andre.",
            "Electronic ID, including BankID, is used to log in. Passwords, codes, and PINs must be protected and must not be shared with others.",
        ),
        "stems": [
            ("Hvordan skal du behandle koder og PIN til elektronisk ID?", "How should you treat codes and PINs for electronic ID?"),
            ("Hvilken påstand om BankID og koder er riktig?", "Which statement about BankID and codes is correct?"),
            ("Noen ber om BankID-koden din på telefon. Hva bør du gjøre?", "Someone asks for your BankID code on the phone. What should you do?"),
            ("Hvorfor må elektronisk ID beskyttes?", "Why must electronic ID be protected?"),
        ],
    },
    {
        "correct": ("Personopplysninger skal behandles etter lov", "Personal data must be processed according to law"),
        "wrongs": [
            ("Alle kan fritt selge dine data uten regler", "Anyone may freely sell your data with no rules"),
            ("Offentlige organer har ingen plikter om data", "Public bodies have no duties about data"),
            ("Personvern gjelder bare for bedrifter, ikke mennesker", "Privacy applies only to companies, not people"),
        ],
        "exp": (
            "Personvern er viktig. Personopplysninger skal behandles etter lov. Du har rettigheter knyttet til egne data.",
            "Privacy matters. Personal data must be processed according to law. You have rights over your own data.",
        ),
        "stems": [
            ("Hva gjelder for behandling av personopplysninger?", "What applies to the processing of personal data?"),
            ("Hvilken påstand om personvern er riktig?", "Which statement about privacy is correct?"),
            ("Et organ samler data om deg. Hva er et grunnleggende krav?", "A body collects data about you. What is a basic requirement?"),
            ("Hvorfor har du rettigheter knyttet til egne data?", "Why do you have rights related to your own data?"),
        ],
    },
    {
        "correct": ("Datatilsynet", "The Norwegian Data Protection Authority"),
        "wrongs": [
            ("Bare idrettslag uten tilsynsrolle", "Sports clubs only, with no supervisory role"),
            ("Utenlandske reklamebyråer alene", "Foreign advertising agencies alone"),
            ("Private naboer uten mandat", "Private neighbours with no mandate"),
        ],
        "exp": (
            "Datatilsynet er tilsynsmyndighet for personvern.",
            "The Norwegian Data Protection Authority supervises privacy rules.",
        ),
        "stems": [
            ("Hvem er tilsynsmyndighet for personvern i Norge?", "Who is the supervisory authority for privacy in Norway?"),
            ("Hvilken påstand om Datatilsynet er riktig?", "Which statement about the Data Protection Authority is correct?"),
            ("Du vil vite hvem som fører tilsyn med personvernregler. Hva er svaret?", "You want to know who supervises privacy rules. What is the answer?"),
            ("Hvilken etat er mest relevant ved spørsmål om personvern?", "Which agency is most relevant for privacy questions?"),
        ],
    },
    {
        "correct": ("Vær skeptisk og sjekk avsender før du betaler", "Be sceptical and check the sender before you pay"),
        "wrongs": [
            ("Betal med en gang for å unngå trøbbel", "Pay at once to avoid trouble"),
            ("Send koder hvis meldingen virker travel", "Send codes if the message seems urgent"),
            ("Ignorer banken og politiet ved mistanke", "Ignore the bank and the police if you suspect fraud"),
        ],
        "exp": (
            "Vær ekstra forsiktig med meldinger som ber deg klikke raskt eller betale, og med «venner» som ber om penger på uvanlig måte.",
            "Be especially careful with messages that push you to click or pay quickly, and with “friends” asking for money in unusual ways.",
        ),
        "stems": [
            ("Hva bør du gjøre ved brå pengekrav på nett eller i melding?", "What should you do if you get a sudden money request online or in a message?"),
            ("Hvilken påstand om hastekrav om penger er riktig?", "Which statement about urgent money requests is correct?"),
            ("En ukjent ber deg betale nå ellers «skjer det noe». Hva er klokest?", "A stranger asks you to pay now or “something will happen”. What is wisest?"),
            ("Hvorfor er det lurt å sjekke avsender ved pengekrav?", "Why is it wise to check the sender when money is requested?"),
        ],
    },
    {
        "correct": ("Vær skeptisk til tilbud som høres for gode ut til å være sanne", "Be sceptical of offers that sound too good to be true"),
        "wrongs": [
            ("Godta alle tilbud uten å lese vilkår", "Accept all offers without reading the terms"),
            ("Jo mer utrolig tilbudet er, desto sikrere er det", "The more unbelievable the offer, the safer it is"),
            ("Offisielle etater lover alltid premie mot BankID-kode", "Official agencies always promise a prize in return for a BankID code"),
        ],
        "exp": (
            "Vær ekstra forsiktig med tilbud som høres for gode ut til å være sanne. Sjekk avsender og kontaktinformasjon.",
            "Be especially careful with offers that sound too good to be true. Check the sender and contact details.",
        ),
        "stems": [
            ("Hvordan bør du møte «for gode» tilbud på nett?", "How should you meet “too good” offers online?"),
            ("Hvilken påstand om svært gode tilbud er riktig?", "Which statement about extremely good offers is correct?"),
            ("Du får et tilbud om stor gevinst mot å oppgi koder. Hva bør du tenke?", "You get an offer of a large prize if you give codes. What should you think?"),
            ("Hvorfor kan et tilbud som virker for godt være et varsel?", "Why can an offer that seems too good be a warning?"),
        ],
    },
    {
        "correct": ("Ytringsfrihet er sterk, men ikke uten grenser", "Freedom of expression is strong, but not unlimited"),
        "wrongs": [
            ("Ytringsfrihet tillater alle trusler", "Freedom of expression allows all threats"),
            ("Ingen kan si sin mening i Norge", "No one may express an opinion in Norway"),
            ("Hat mot grupper er alltid tillatt", "Hate against groups is always allowed"),
        ],
        "exp": (
            "Ytringsfrihet er sterk i Norge, men den er ikke uten grenser. For eksempel er trusler og hat ikke tillatt.",
            "Freedom of expression is strong in Norway, but it is not unlimited. For example, threats and hate are not allowed.",
        ),
        "stems": [
            ("Hva gjelder for ytringsfrihet i Norge?", "What applies to freedom of expression in Norway?"),
            ("Hvilken påstand om ytringsfrihet er riktig?", "Which statement about freedom of expression is correct?"),
            ("En debatt blir heftig. Hva er sant om retten til å si sin mening?", "A debate becomes heated. What is true about the right to speak?"),
            ("Hvorfor er ytringsfrihet viktig i et demokrati, uten å være grenseløs?", "Why is freedom of expression important in a democracy, without being limitless?"),
        ],
    },
    {
        "correct": ("Hat og trusler er ikke tillatt", "Hate and threats are not allowed"),
        "wrongs": [
            ("Trusler er en del av vanlig ytringsfrihet", "Threats are part of ordinary free speech"),
            ("Hat mot andre er alltid beskyttet", "Hate against others is always protected"),
            ("Politiet kan aldri gripe inn ved trusler", "The police can never intervene in case of threats"),
        ],
        "exp": (
            "Du skal respektere andres rett til meninger, men hat og ulovlige handlinger som trusler er ikke tillatt.",
            "You should respect others’ right to opinions, but hate and illegal acts such as threats are not allowed.",
        ),
        "stems": [
            ("Hva er ikke tillatt selv om ytringsfriheten er sterk?", "What is not allowed even though freedom of expression is strong?"),
            ("Hvilken påstand om hat og trusler er riktig?", "Which statement about hate and threats is correct?"),
            ("Noen truer en annen person på nett. Hva gjelder?", "Someone threatens another person online. What applies?"),
            ("Hvorfor er ikke all tale lovlig i Norge?", "Why is not all speech legal in Norway?"),
        ],
    },
    {
        "correct": ("Fakta kan sjekkes, meninger er synspunkter", "Facts can be checked, while opinions are viewpoints"),
        "wrongs": [
            ("Meninger og fakta er alltid det samme", "Opinions and facts are always the same"),
            ("En mening trenger aldri kilder, og er derfor alltid sann", "An opinion never needs sources and is therefore always true"),
            ("Fakta er det samme som reklame", "Facts are the same as advertising"),
        ],
        "exp": (
            "På prøvene handler kritisk tenkning blant annet om å skille fakta fra mening og sjekke kilder.",
            "For the exams, critical thinking includes separating facts from opinions and checking sources.",
        ),
        "stems": [
            ("Hva er forskjellen mellom fakta og meninger?", "What is the difference between facts and opinions?"),
            ("Hvilken påstand om fakta og meninger er riktig?", "Which statement about facts and opinions is correct?"),
            ("En artikkel blander nyheter og kommentar. Hva bør du huske?", "An article mixes news and comment. What should you remember?"),
            ("Hvorfor er det viktig å skille fakta fra synspunkter?", "Why is it important to separate facts from viewpoints?"),
        ],
    },
    {
        "correct": ("Vær kritisk og sjekk flere pålitelige kilder", "Be critical and check several reliable sources"),
        "wrongs": [
            ("Spre innholdet videre uten å lese", "Share the content onwards without reading"),
            ("Tro det hvis videoen er populær", "Believe it if the video is popular"),
            ("Unngå offisielle kilder ved tvil", "Avoid official sources when in doubt"),
        ],
        "exp": (
            "Falske nyheter, manipulert innhold og desinformasjon forekommer. Flere uavhengige kilder gir et bedre bilde enn én viral video.",
            "Fake news, manipulated content, and disinformation occur. Several independent sources give a better picture than one viral video.",
        ),
        "stems": [
            ("Hvordan bør du møte mulig desinformasjon?", "How should you meet possible disinformation?"),
            ("Hvilken påstand om desinformasjon er riktig?", "Which statement about disinformation is correct?"),
            ("En viral video påstår noe oppsiktsvekkende. Hva bør du gjøre?", "A viral video claims something sensational. What should you do?"),
            ("Hvorfor er én kilde ofte ikke nok?", "Why is one source often not enough?"),
        ],
    },
    {
        "correct": ("Mange offentlige tjenester er digitale, for eksempel Altinn", "Many public services are digital, for example Altinn"),
        "wrongs": [
            ("Altinn brukes aldri til offentlige oppgaver", "Altinn is never used for public tasks"),
            ("Offentlige tjenester finnes bare på papir", "Public services exist only on paper"),
            ("Altinn er en privat chat uten innlogging", "Altinn is a private chat with no login"),
        ],
        "exp": (
            "Mange offentlige tjenester er digitale, blant annet Altinn, helsenorge.no, NAV og kommunale portaler. Du trenger ofte elektronisk ID.",
            "Many public services are digital, including Altinn, helsenorge.no, NAV, and municipal portals. You often need electronic ID.",
        ),
        "stems": [
            ("Hva kjennetegner mange offentlige tjenester i Norge?", "What characterises many public services in Norway?"),
            ("Hvilken påstand om Altinn er riktig?", "Which statement about Altinn is correct?"),
            ("Du skal levere skattemelding digitalt. Hva er en vanlig inngang?", "You will submit a tax return digitally. What is a common gateway?"),
            ("Hvilken digital inngang brukes ofte til offentlige skjema?", "Which digital gateway is often used for public forms?"),
        ],
    },
    {
        "correct": ("helsenorge.no er en digital inngang til helsetjenester", "helsenorge.no is a digital gateway to health services"),
        "wrongs": [
            ("helsenorge.no er bare en reklameside for mat", "helsenorge.no is only an advertising site for food"),
            ("Helseinformasjon finnes aldri digitalt", "Health information is never available digitally"),
            ("Du må dele BankID-koder med fremmede for å bruke helsenorge", "You must share BankID codes with strangers to use helsenorge"),
        ],
        "exp": (
            "helsenorge.no er en av de digitale offentlige tjenestene mange bruker, ofte med elektronisk ID.",
            "helsenorge.no is one of the digital public services many people use, often with electronic ID.",
        ),
        "stems": [
            ("Hva er helsenorge.no?", "What is helsenorge.no?"),
            ("Hvor bør du vanligvis logge inn for egne helseopplysninger?", "Where should you usually log in for your own health information?"),
            ("Du trenger digital helseinformasjon. Hvilken type side er helsenorge.no?", "You need digital health information. What kind of site is helsenorge.no?"),
            ("Hvor kan du ofte logge inn for helserelaterte tjenester?", "Where can you often log in for health-related services?"),
        ],
    },
    {
        "correct": ("NAV har også digitale tjenester", "NAV also has digital services"),
        "wrongs": [
            ("NAV kan bare kontaktes uten nett, aldri digitalt", "NAV can only be contacted offline, never digitally"),
            ("NAV-nettstedet erstatter politiet i alle saker", "The NAV website replaces the police in all cases"),
            ("Digitale NAV-tjenester krever at du deler PIN med andre", "Digital NAV services require you to share your PIN with others"),
        ],
        "exp": (
            "NAV er blant de digitale offentlige tjenestene. Bruk offisielle sider og beskytt innloggingen.",
            "NAV is among the digital public services. Use official sites and protect your login.",
        ),
        "stems": [
            ("Hvordan kan du ofte kontakte NAV i dag?", "How can you often contact NAV today?"),
            ("Hvilken påstand om NAV og digitale tjenester er riktig?", "Which statement about NAV and digital services is correct?"),
            ("Du skal sende inn opplysninger til NAV. Hva er vanlig?", "You will submit information to NAV. What is common?"),
            ("Kan NAV-tjenester brukes på nett i tillegg til kontor?", "Can NAV services be used online in addition to an office?"),
        ],
    },
    {
        "correct": ("Du skal ikke tro på noe bare fordi det står på nettet", "You should not believe something only because it appears online"),
        "wrongs": [
            ("Alt på nett er automatisk sant", "Everything online is automatically true"),
            ("Reklame er alltid mer pålitelig enn offisielle sider", "Advertising is always more reliable than official sites"),
            ("Kilder trengs aldri hvis teksten er lang", "Sources are never needed if the text is long"),
        ],
        "exp": (
            "Du skal ikke tro på noe bare fordi det står på nettet, i en chat eller i en reklame. Still spørsmål og sjekk kilder.",
            "Do not believe something only because it appears online, in a chat, or in an advert. Ask questions and check sources.",
        ),
        "stems": [
            ("Hva er et grunnprinsipp når du leser innhold på nett?", "What is a basic principle when you read content online?"),
            ("Hvilken påstand om informasjon på nett er riktig?", "Which statement about information online is correct?"),
            ("En ukjent nettside påstår noe om norske regler. Hva bør du huske?", "An unknown website claims something about Norwegian rules. What should you remember?"),
            ("Hvorfor er «det sto på nettet» ikke nok som bevis?", "Why is “it was online” not enough as proof?"),
        ],
    },
    {
        "correct": ("Sjekk avsender, adresse og kontaktinformasjon", "Check the sender, address, and contact details"),
        "wrongs": [
            ("Klikk på alle vedlegg med en gang", "Click all attachments at once"),
            ("Oppgi koder hvis avsenderen virker hyggelig", "Give codes if the sender seems friendly"),
            ("Ignorer stavemåten i offisielle adresser", "Ignore the spelling of official addresses"),
        ],
        "exp": (
            "Sjekk avsender, adresse og kontaktinformasjon. Ved mistanke om svindel kan du kontakte banken og politiet.",
            "Check the sender, address, and contact details. If you suspect fraud, contact your bank and the police.",
        ),
        "stems": [
            ("Hva bør du sjekke i en mistenkelig melding?", "What should you check in a suspicious message?"),
            ("Hvilken påstand om å vurdere avsender er riktig?", "Which statement about assessing the sender is correct?"),
            ("Du får e-post som ser ut som fra en etat. Hva er et lurt steg?", "You get an email that looks like it is from an agency. What is a wise step?"),
            ("Hvorfor kan en feil nettadresse være et varsel?", "Why can a wrong web address be a warning?"),
        ],
    },
    {
        "correct": ("Kontakt banken og politiet", "Contact the bank and the police"),
        "wrongs": [
            ("Send mer penger for å «låse opp» kontoen", "Send more money to “unlock” the account"),
            ("Del PIN med den som ringte", "Share your PIN with whoever called"),
            ("Slett alle bevis uten å si fra", "Delete all evidence without reporting"),
        ],
        "exp": (
            "Ved mistanke om svindel kan du kontakte banken og politiet. Ved akutte nødsituasjoner brukes de vanlige nødnumrene.",
            "If you suspect fraud, contact your bank and the police. In real emergencies use the normal emergency numbers.",
        ),
        "stems": [
            ("Hva kan du gjøre ved mistanke om svindel?", "What can you do if you suspect fraud?"),
            ("Hvilken påstand om svindel mistanke er riktig?", "Which statement about suspected fraud is correct?"),
            ("Noen har lurt til seg kortopplysninger. Hvem bør du kontakte?", "Someone has tricked you out of card details. Whom should you contact?"),
            ("Hvorfor er bank og politi relevante ved nettsvindel?", "Why are the bank and the police relevant in online fraud?"),
        ],
    },
    {
        "correct": ("Norge har en fri presse", "Norway has a free press"),
        "wrongs": [
            ("All journalistikk er forbudt", "All journalism is banned"),
            ("Bare staten kan eie aviser", "Only the state may own newspapers"),
            ("Pressen skal aldri undersøke maktmisbruk", "The press must never investigate abuse of power"),
        ],
        "exp": (
            "Norge har en fri presse. Journalister skal kunne grave i maktmisbruk, men må også følge presseetikk.",
            "Norway has a free press. Journalists should be able to investigate abuse of power, but must also follow press ethics.",
        ),
        "stems": [
            ("Hva kjennetegner pressen i Norge?", "What characterises the press in Norway?"),
            ("Hvilken påstand om mediene er riktig?", "Which statement about the media is correct?"),
            ("Hvorfor kan journalister undersøke myndigheter?", "Why can journalists investigate the authorities?"),
            ("Kan journalister i Norge grave i maktmisbruk?", "Can journalists in Norway investigate abuse of power?"),
        ],
    },
    {
        "correct": ("Skill mellom nyheter, kommentarer og reklame", "Separate news, comment, and advertising"),
        "wrongs": [
            ("Reklame og nyheter er alltid det samme", "Advertising and news are always the same"),
            ("Kommentarer er alltid offisielle vedtak", "Comments are always official decisions"),
            ("Du trenger ikke lese hvem som har skrevet teksten", "You need not read who wrote the text"),
        ],
        "exp": (
            "Som leser bør du skille mellom nyheter, kommentarer og reklame.",
            "As a reader you should separate news, comment, and advertising.",
        ),
        "stems": [
            ("Hva bør du skille mellom når du leser medier?", "What should you distinguish when you read the media?"),
            ("Hvilken påstand om nyheter og reklame er riktig?", "Which statement about news and advertising is correct?"),
            ("En nettside har en stor «artikkel» som selger et produkt. Hva kan det være?", "A website has a large “article” that sells a product. What might that be?"),
            ("Hvorfor er det lurt å se om teksten er betalt innhold?", "Why is it wise to see whether the text is paid content?"),
        ],
    },
    {
        "correct": ("Flere uavhengige kilder gir et bedre bilde", "Several independent sources give a better picture"),
        "wrongs": [
            ("Én viral video er alltid nok", "One viral video is always enough"),
            ("Jo færre kilder, desto sikrere er saken", "The fewer the sources, the safer the story"),
            ("Uavhengige kilder skal unngås", "Independent sources should be avoided"),
        ],
        "exp": (
            "Flere uavhengige kilder gir et bedre bilde enn én viral video.",
            "Several independent sources give a better picture than one viral video.",
        ),
        "stems": [
            ("Hva gir vanligvis et bedre bilde av en sak?", "What usually gives a better picture of a story?"),
            ("Hvilken påstand om kilder er riktig?", "Which statement about sources is correct?"),
            ("To aviser og et offisielt nettsted sier det samme. Hva tyder det på?", "Two newspapers and an official site say the same. What does that suggest?"),
            ("Hvorfor bør du sammenlikne flere kilder?", "Why should you compare several sources?"),
        ],
    },
    {
        "correct": ("Logg ut på delte maskiner", "Log out on shared devices"),
        "wrongs": [
            ("La innloggingen stå åpen på biblioteket", "Leave the login open at the library"),
            ("Skriv passordet på skjermen", "Write the password on the screen"),
            ("Del sesjonen med neste bruker", "Share the session with the next user"),
        ],
        "exp": (
            "Når du bruker offentlige digitale tjenester, logg ut på delte maskiner og vær varsom med vedlegg i e-post.",
            "When using public digital services, log out on shared devices and be careful with email attachments.",
        ),
        "stems": [
            ("Hva bør du gjøre etter innlogging på en delt maskin?", "What should you do after logging in on a shared computer?"),
            ("Hvilken påstand om delte maskiner er riktig?", "Which statement about shared devices is correct?"),
            ("Du bruker en PC på biblioteket til Altinn. Hva er viktig til slutt?", "You use a library PC for Altinn. What is important at the end?"),
            ("Hvorfor er utlogging viktig på felles PC?", "Why is logging out important on a shared PC?"),
        ],
    },
    {
        "correct": ("Vær varsom med vedlegg i e-post", "Be careful with email attachments"),
        "wrongs": [
            ("Åpne alle vedlegg uten å sjekke avsender", "Open all attachments without checking the sender"),
            ("Vedlegg fra ukjente er alltid trygge", "Attachments from strangers are always safe"),
            ("Offisielle etater sender alltid koder som vedlegg du skal videresende", "Official agencies always send codes as attachments you should forward"),
        ],
        "exp": (
            "Vær varsom med vedlegg i e-post. Sjekk avsender før du åpner filer.",
            "Be careful with email attachments. Check the sender before you open files.",
        ),
        "stems": [
            ("Hvordan bør du behandle e-postvedlegg?", "How should you treat email attachments?"),
            ("Hvilken påstand om e-postvedlegg er riktig?", "Which statement about email attachments is correct?"),
            ("Du får et uventet vedlegg fra ukjent avsender. Hva er klokest?", "You get an unexpected attachment from an unknown sender. What is wisest?"),
            ("Hvorfor kan vedlegg være risikable?", "Why can attachments be risky?"),
        ],
    },
    {
        "correct": ("Myndigheter skal gi informasjon, med unntak for taushetsbelagte opplysninger", "Authorities must provide information, with exceptions for confidential data"),
        "wrongs": [
            ("All informasjon hos det offentlige er hemmelig uten unntak", "All public-sector information is secret with no exceptions"),
            ("Innsyn i dokumenter er aldri mulig", "Access to documents is never possible"),
            ("Bare reklamebyråer har innsynsrett", "Only advertising agencies have a right of access"),
        ],
        "exp": (
            "Offentlige myndigheter skal gi informasjon etter offentlighetsloven, med unntak for taushetsbelagte opplysninger. Du kan ofte be om innsyn.",
            "Public authorities must provide information under the Freedom of Information Act, with exceptions for confidential data. You can often request access to documents.",
        ),
        "stems": [
            ("Hva gjelder for innsyn i offentlig informasjon?", "What applies to access to public information?"),
            ("Hvilken påstand om offentlighetsprinsippet er riktig?", "Which statement about the principle of public access is correct?"),
            ("Du vil lese et kommunalt dokument. Hva kan være mulig?", "You want to read a municipal document. What may be possible?"),
            ("Hvorfor er ikke all offentlig informasjon åpen?", "Why is not all public information open?"),
        ],
    },
    {
        "correct": ("Anbefalingssystemer kan forsterke fordommer", "Recommendation systems can reinforce prejudice"),
        "wrongs": [
            ("Algoritmer viser alltid nøytrale fakta uten filter", "Algorithms always show neutral facts with no filter"),
            ("Kunstig intelligens fjerner behovet for kilder", "Artificial intelligence removes the need for sources"),
            ("Det du ser på nett er alltid tilfeldig og uten påvirkning", "What you see online is always random and without influence"),
        ],
        "exp": (
            "Kunstig intelligens og algoritmer påvirker hva du ser på nett. Vær bevisst på at anbefalingssystemer kan forsterke fordommer.",
            "Artificial intelligence and algorithms affect what you see online. Be aware that recommendation systems can reinforce prejudice.",
        ),
        "stems": [
            ("Hva kan algoritmer på nett gjøre med det du ser?", "What can algorithms online do to what you see?"),
            ("Hvilken påstand om anbefalingssystemer er riktig?", "Which statement about recommendation systems is correct?"),
            ("Feeden din viser stadig mer av samme syn. Hva kan det skyldes?", "Your feed shows more and more of the same view. What might that be due to?"),
            ("Hvorfor bør du være bevisst på algoritmer?", "Why should you be aware of algorithms?"),
        ],
    },
    {
        "correct": ("Respekter andres rett til meninger, uten å akseptere hat", "Respect others’ right to opinions, without accepting hate"),
        "wrongs": [
            ("Du må godta trusler som vanlig debatt", "You must accept threats as ordinary debate"),
            ("Bare én mening er tillatt i Norge", "Only one opinion is allowed in Norway"),
            ("Demokrati krever at du aldri lytter til andre", "Democracy requires that you never listen to others"),
        ],
        "exp": (
            "Kritisk tenkning handler også om demokrati: å diskutere, lytte og respektere andres rett til meninger uten å akseptere hat eller ulovlige handlinger.",
            "Critical thinking is also about democracy: discussing, listening, and respecting others’ right to opinions without accepting hate or illegal acts.",
        ),
        "stems": [
            ("Hva forventes i en demokratisk samtale?", "What is expected in a democratic conversation?"),
            ("Hvilken påstand om debatt og respekt er riktig?", "Which statement about debate and respect is correct?"),
            ("Du er uenig med en nabo. Hva er en demokratisk holdning?", "You disagree with a neighbour. What is a democratic attitude?"),
            ("Hvorfor hører lytting med til kritisk tenkning i samfunnet?", "Why does listening belong to critical thinking in society?"),
        ],
    },
]
