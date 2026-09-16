"""25 exam-stable facts × 4 stems = 100 questions for history."""

FACTS = [
    {
        "correct": ("1814", "1814"),
        "wrongs": [
            ("1905", "1905"),
            ("1945", "1945"),
            ("1537", "1537"),
        ],
        "exp": (
            "Norge fikk sin egen grunnlov i 1814. Den er fortsatt grunnlaget for styresettet, med senere endringer.",
            "Norway got its own constitution in 1814. It is still the foundation of the system of government, with later amendments.",
        ),
        "stems": [
            ("Når fikk Norge sin egen grunnlov?", "When did Norway get its own constitution?"),
            ("I hvilket år ble den norske Grunnloven vedtatt?", "In which year was the Norwegian Constitution adopted?"),
            ("Du leser at Grunnloven er over to hundre år gammel. Fra hvilket år stammer den?", "You read that the Constitution is more than two hundred years old. From which year does it date?"),
            ("Hvilket årstall hører til Norges egen grunnlov?", "Which year belongs to Norway's own constitution?"),
        ],
    },
    {
        "correct": ("Norge ble okkupert av Nazi-Tyskland", "Norway was occupied by Nazi Germany"),
        "wrongs": [
            ("Norge ble aldri trukket inn i krigen", "Norway was never drawn into the war"),
            ("Norge okkuperte Tyskland gjennom hele krigen", "Norway occupied Germany throughout the war"),
            ("Norge ble en britisk koloni", "Norway became a British colony"),
        ],
        "exp": (
            "Under andre verdenskrig ble Norge okkupert av Nazi-Tyskland. Demokratiske institusjoner ble satt til side.",
            "During the Second World War Norway was occupied by Nazi Germany. Democratic institutions were set aside.",
        ),
        "stems": [
            ("Hva skjedde i Norge under andre verdenskrig?", "What happened in Norway during World War II?"),
            ("Hvilken påstand om Norge i andre verdenskrig er riktig?", "Which statement about Norway in the Second World War is correct?"),
            ("Hvem okkuperte Norge i 1940–1945?", "Who occupied Norway in 1940–1945?"),
            ("Hvorfor sies det at Norge mistet sin frihet under krigen?", "Why is it said that Norway lost its freedom during the war?"),
        ],
    },
    {
        "correct": ("Grunnloven ble utarbeidet på Eidsvoll", "The Constitution was drafted at Eidsvoll"),
        "wrongs": [
            ("Grunnloven ble skrevet i Brussel", "The Constitution was written in Brussels"),
            ("Grunnloven ble vedtatt på Utøya i 2011", "The Constitution was adopted at Utøya in 2011"),
            ("Grunnloven ble laget av NATO i 1949", "The Constitution was made by NATO in 1949"),
        ],
        "exp": (
            "I 1814 samlet en riksforsamling seg på Eidsvoll og vedtok Grunnloven.",
            "In 1814 a national assembly met at Eidsvoll and adopted the Constitution.",
        ),
        "stems": [
            ("Hvor ble Grunnloven av 1814 utarbeidet?", "Where was the Constitution of 1814 drafted?"),
            ("Hvilken påstand om Eidsvoll er riktig?", "Which statement about Eidsvoll is correct?"),
            ("Hvilket sted knyttes til riksforsamlingen i 1814?", "Which place is linked to the national assembly in 1814?"),
            ("Hvorfor nevnes Eidsvoll i norsk historie?", "Why is Eidsvoll mentioned in Norwegian history?"),
        ],
    },
    {
        "correct": ("17. mai feires som grunnlovsdag", "17 May is celebrated as Constitution Day"),
        "wrongs": [
            ("17. mai markerer slutten på unionen med Sverige i 1945", "17 May marks the end of the union with Sweden in 1945"),
            ("17. mai er dagen Norge ble medlem av FN", "17 May is the day Norway joined the UN"),
            ("17. mai feires fordi okkupasjonen startet da", "17 May is celebrated because the occupation started then"),
        ],
        "exp": (
            "Nasjonaldagen 17. mai knyttes til Grunnloven av 1814, ikke til 1905 eller krigens slutt.",
            "The national day 17 May is linked to the Constitution of 1814, not to 1905 or the end of the war.",
        ),
        "stems": [
            ("Hva markerer 17. mai i historien?", "What does 17 May mark in history?"),
            ("Hvilken påstand om 17. mai og 1814 er riktig?", "Which statement about 17 May and 1814 is correct?"),
            ("Hvorfor er 17. mai mer enn en fest uten historisk innhold?", "Why is 17 May more than a party without historical content?"),
            ("Hvilken hendelse i 1814 feires på nasjonaldagen?", "Which event in 1814 is celebrated on the national day?"),
        ],
    },
    {
        "correct": ("Unionen med Sverige ble oppløst i 1905", "The union with Sweden was dissolved in 1905"),
        "wrongs": [
            ("Unionen med Sverige ble oppløst i 1814 uten ettertid", "The union with Sweden was dissolved in 1814 with no aftermath"),
            ("Unionen med Sverige startet i 1945", "The union with Sweden started in 1945"),
            ("Norge og Sverige er fortsatt i politisk union", "Norway and Sweden are still in a political union"),
        ],
        "exp": (
            "I 1905 ble unionen med Sverige avviklet. Norge fortsatte som selvstendig kongerike.",
            "In 1905 the union with Sweden was ended. Norway continued as an independent kingdom.",
        ),
        "stems": [
            ("Når ble unionen med Sverige oppløst?", "When was the union with Sweden dissolved?"),
            ("Hvilken påstand om 1905 er riktig?", "Which statement about 1905 is correct?"),
            ("Hvilket år ble Norge et selvstendig kongerike uten union med Sverige?", "In which year did Norway become an independent kingdom without union with Sweden?"),
            ("Hva skjedde i forholdet mellom Norge og Sverige i 1905?", "What happened in the relationship between Norway and Sweden in 1905?"),
        ],
    },
    {
        "correct": ("Okkupasjonen varte fra 1940 til 1945", "The occupation lasted from 1940 to 1945"),
        "wrongs": [
            ("Okkupasjonen varte fra 1814 til 1905", "The occupation lasted from 1814 to 1905"),
            ("Okkupasjonen varte bare noen uker i 1913", "The occupation lasted only a few weeks in 1913"),
            ("Okkupasjonen startet i 2001", "The occupation started in 2001"),
        ],
        "exp": (
            "Tyske styrker angrep i 1940. Okkupasjonen varte til 1945.",
            "German forces attacked in 1940. The occupation lasted until 1945.",
        ),
        "stems": [
            ("Når varte den tyske okkupasjonen av Norge?", "When did the German occupation of Norway last?"),
            ("Hvilken påstand om årene 1940–1945 er riktig?", "Which statement about the years 1940–1945 is correct?"),
            ("Hvilke år er okkupasjonstiden i Norge under andre verdenskrig?", "Which years are the occupation period in Norway during the Second World War?"),
            ("Hvorfor huskes 1940 og 1945 i norsk historie?", "Why are 1940 and 1945 remembered in Norwegian history?"),
        ],
    },
    {
        "correct": ("Kvinner fikk stemmerett ved stortingsvalg i 1913", "Women gained the vote in parliamentary elections in 1913"),
        "wrongs": [
            ("Kvinner fikk stemmerett først i 2011", "Women first gained the vote in 2011"),
            ("Kvinner har aldri hatt stemmerett i Norge", "Women have never had the vote in Norway"),
            ("Bare kvinner stemte før 1814, ikke menn", "Only women voted before 1814, not men"),
        ],
        "exp": (
            "I 1913 ble allmenn stemmerett for kvinner innført ved stortingsvalg. Det var et steg mot politisk likestilling.",
            "In 1913 universal suffrage for women in parliamentary elections was introduced. It was a step towards political equality.",
        ),
        "stems": [
            ("Når fikk kvinner stemmerett ved stortingsvalg?", "When did women get the vote in parliamentary elections?"),
            ("Hvilken påstand om stemmerett i 1913 er riktig?", "Which statement about voting rights in 1913 is correct?"),
            ("Hvilket år er knyttet til kvinners nasjonale stemmerett?", "Which year is linked to women's national suffrage?"),
            ("Hvorfor er 1913 viktig i demokratiets historie?", "Why is 1913 important in the history of democracy?"),
        ],
    },
    {
        "correct": ("22. juli 2011 ble Norge rammet av terrorangrep", "On 22 July 2011 Norway was hit by terrorist attacks"),
        "wrongs": [
            ("22. juli 2011 var dagen Grunnloven ble skrevet", "22 July 2011 was the day the Constitution was written"),
            ("22. juli 2011 markerte unionen med Sverige", "22 July 2011 marked the union with Sweden"),
            ("22. juli 2011 var starten på okkupasjonen", "22 July 2011 was the start of the occupation"),
        ],
        "exp": (
            "Terroren 22. juli 2011 rammet regjeringskvartalet og en politisk ungdomsleir. Samfunnet svarte med rettsstat, ikke med å avskaffe demokratiet.",
            "The terror of 22 July 2011 hit the government quarter and a political youth camp. Society responded with the rule of law, not by abolishing democracy.",
        ),
        "stems": [
            ("Hva skjedde 22. juli 2011?", "What happened on 22 July 2011?"),
            ("Hvilken påstand om 22. juli er riktig?", "Which statement about 22 July is correct?"),
            ("Hvilken dato huskes for terror mot demokratiske mål i nyere tid?", "Which date is remembered for terror against democratic targets in recent times?"),
            ("Hvorfor er 22. juli 2011 en del av samfunnskunnskapen?", "Why is 22 July 2011 part of civic knowledge?"),
        ],
    },
    {
        "correct": ("Velferdsstaten ble i stor grad bygd ut etter andre verdenskrig", "The welfare state was largely built out after the Second World War"),
        "wrongs": [
            ("All velferd ble avviklet i 1945", "All welfare was abolished in 1945"),
            ("Velferdsstaten kom først i 1537", "The welfare state first came in 1537"),
            ("Etter krigen ble offentlige skoler og helse forbudt", "After the war public schools and health were forbidden"),
        ],
        "exp": (
            "Etter 1945 ble landet gjenoppbygd, og offentlige velferdsordninger ble utvidet over tid.",
            "After 1945 the country was rebuilt, and public welfare arrangements were expanded over time.",
        ),
        "stems": [
            ("Når ble den moderne velferdsstaten i stor grad bygd ut?", "When was the modern welfare state largely built out?"),
            ("Hvilken påstand om etterkrigstiden er riktig?", "Which statement about the postwar period is correct?"),
            ("Hva kjennetegner samfunnsutviklingen etter 1945 på et overordnet nivå?", "What characterises social development after 1945 at a high level?"),
            ("Hvorfor knyttes velferd til tiden etter okkupasjonen?", "Why is welfare linked to the time after the occupation?"),
        ],
    },
    {
        "correct": ("Norge er med i NATO, et forsvarssamarbeid", "Norway is in NATO, a defence cooperation"),
        "wrongs": [
            ("Norge har aldri hatt internasjonalt forsvarssamarbeid", "Norway has never had international defence cooperation"),
            ("NATO er Norges kommunestyre", "NATO is Norway's municipal council"),
            ("NATO erstattet Grunnloven i 1814", "NATO replaced the Constitution in 1814"),
        ],
        "exp": (
            "Etter andre verdenskrig gikk Norge inn i vestlig forsvarssamarbeid gjennom NATO.",
            "After the Second World War Norway joined Western defence cooperation through NATO.",
        ),
        "stems": [
            ("Hvilket forsvarssamarbeid er Norge med i?", "Which defence cooperation is Norway part of?"),
            ("Hvilken påstand om NATO og Norge er riktig?", "Which statement about NATO and Norway is correct?"),
            ("Hvorfor er NATO relevant i norsk etterkrigshistorie?", "Why is NATO relevant in Norwegian postwar history?"),
            ("Hva er NATO for Norge på et overordnet nivå?", "What is NATO for Norway at a high level?"),
        ],
    },
    {
        "correct": ("Norge deltar i FN-samarbeid om fred og internasjonale spørsmål", "Norway takes part in UN cooperation on peace and international issues"),
        "wrongs": [
            ("Norge er utestengt fra all internasjonalt samarbeid", "Norway is barred from all international cooperation"),
            ("FN er et annet navn på Stortinget", "The UN is another name for the Storting"),
            ("FN ble grunnlagt for å styre norske kommuner", "The UN was founded to run Norwegian municipalities"),
        ],
        "exp": (
            "Norge har vært med i FN-samarbeidet og bruker det som arena for internasjonalt arbeid.",
            "Norway has taken part in UN cooperation and uses it as an arena for international work.",
        ),
        "stems": [
            ("Hvilken internasjonal organisasjon for fred er Norge med i?", "Which international organisation for peace is Norway part of?"),
            ("Hvilken påstand om Norge og FN er riktig?", "Which statement about Norway and the UN is correct?"),
            ("Hvorfor nevnes FN i norsk utenrikshistorie etter 1945?", "Why is the UN mentioned in Norwegian foreign-policy history after 1945?"),
            ("Hva er FN for Norge på et overordnet nivå?", "What is the UN for Norway at a high level?"),
        ],
    },
    {
        "correct": ("Historiske hendelser hjelper oss å forstå dagens institusjoner", "Historical events help us understand today's institutions"),
        "wrongs": [
            ("Historie er irrelevant for Grunnloven og valgordningen", "History is irrelevant to the Constitution and the electoral system"),
            ("Stortinget oppsto uten noen historisk bakgrunn", "The Storting arose with no historical background"),
            ("1814 og 1905 har ingen betydning for styresettet", "1814 and 1905 have no significance for the system of government"),
        ],
        "exp": (
            "Grunnlov, selvstendighet, okkupasjon og etterkrigstid forklarer hvorfor Norge har de institusjonene det har.",
            "Constitution, independence, occupation and the postwar period explain why Norway has the institutions it has.",
        ),
        "stems": [
            ("Hvorfor er norsk historie en del av samfunnskunnskap?", "Why is Norwegian history part of civic knowledge?"),
            ("Hvilken påstand om historie og institusjoner er riktig?", "Which statement about history and institutions is correct?"),
            ("Hvordan henger 1814 sammen med dagens demokrati?", "How does 1814 connect to today's democracy?"),
            ("Hva kan historien forklare om Storting, rettsstat og velferd?", "What can history explain about the Storting, the rule of law and welfare?"),
        ],
    },
    {
        "correct": ("I 1814 fikk Norge grunnlov og gikk inn i union med Sverige", "In 1814 Norway got a constitution and entered a union with Sweden"),
        "wrongs": [
            ("I 1814 ble Norge en del av Sovjetunionen", "In 1814 Norway became part of the Soviet Union"),
            ("I 1814 ble unionen med Sverige oppløst for godt", "In 1814 the union with Sweden was dissolved for good"),
            ("I 1814 startet den tyske okkupasjonen", "In 1814 the German occupation started"),
        ],
        "exp": (
            "1814 betydde egen grunnlov, men også union med Sverige fram til 1905.",
            "1814 meant Norway's own constitution, but also union with Sweden until 1905.",
        ),
        "stems": [
            ("Hva skjedde med Norge i 1814 utover selve Grunnloven?", "What happened to Norway in 1814 beyond the Constitution itself?"),
            ("Hvilken påstand om 1814 og Sverige er riktig?", "Which statement about 1814 and Sweden is correct?"),
            ("Hvorfor var ikke 1814 det samme som full løsrivelse i 1905?", "Why was 1814 not the same as full separation in 1905?"),
            ("Hvordan ble forholdet til Sverige etter 1814?", "How did the relationship with Sweden become after 1814?"),
        ],
    },
    {
        "correct": ("Oppløsningen i 1905 skjedde uten krig mellom Norge og Sverige", "The dissolution in 1905 happened without war between Norway and Sweden"),
        "wrongs": [
            ("1905 endte med at Sverige okkuperte Norge i femti år", "1905 ended with Sweden occupying Norway for fifty years"),
            ("1905 var en del av andre verdenskrig", "1905 was part of the Second World War"),
            ("1905 avskaffet Grunnloven", "1905 abolished the Constitution"),
        ],
        "exp": (
            "Unionsoppløsningen i 1905 ble løst politisk, uten krig mellom de to landene.",
            "The dissolution of the union in 1905 was resolved politically, without war between the two countries.",
        ),
        "stems": [
            ("Hvordan ble unionen med Sverige avsluttet i 1905?", "How was the union with Sweden ended in 1905?"),
            ("Hvilken påstand om den fredelige unionsoppløsningen er riktig?", "Which statement about the peaceful dissolution of the union is correct?"),
            ("Ble 1905 en krig mot Sverige?", "Was 1905 a war against Sweden?"),
            ("Hvorfor huskes 1905 som en politisk, ikke militær, løsning mellom naboene?", "Why is 1905 remembered as a political, not military, solution between the neighbours?"),
        ],
    },
    {
        "correct": ("Okkupasjonen tok slutt i 1945", "The occupation ended in 1945"),
        "wrongs": [
            ("Okkupasjonen tok slutt i 1814", "The occupation ended in 1814"),
            ("Okkupasjonen tar fortsatt ikke slutt", "The occupation still has not ended"),
            ("Okkupasjonen tok slutt i 1913", "The occupation ended in 1913"),
        ],
        "exp": (
            "I 1945 var krigen over i Norge, og landet kunne gjenreise demokratiet.",
            "In 1945 the war was over in Norway, and the country could restore democracy.",
        ),
        "stems": [
            ("Når tok den tyske okkupasjonen slutt?", "When did the German occupation end?"),
            ("Hvilken påstand om 1945 er riktig?", "Which statement about 1945 is correct?"),
            ("Hvilket år er frigjøringsåret etter andre verdenskrig i Norge?", "Which year is the liberation year after the Second World War in Norway?"),
            ("Hvorfor er 1945 et vendepunkt etter okkupasjonen?", "Why is 1945 a turning point after the occupation?"),
        ],
    },
    {
        "correct": ("Unionen med Danmark tok slutt i 1814", "The union with Denmark ended in 1814"),
        "wrongs": [
            ("Unionen med Danmark tok slutt i 2011", "The union with Denmark ended in 2011"),
            ("Norge er fortsatt i union med Danmark", "Norway is still in union with Denmark"),
            ("Danmark ble en del av Norge i 1940", "Denmark became part of Norway in 1940"),
        ],
        "exp": (
            "Før 1814 hadde Norge vært i union med Danmark. 1814 markerte et brudd og en ny statlig start.",
            "Before 1814 Norway had been in union with Denmark. 1814 marked a break and a new start as a state.",
        ),
        "stems": [
            ("Når tok unionen med Danmark slutt?", "When did the union with Denmark end?"),
            ("Hvilken påstand om Danmark og 1814 er riktig?", "Which statement about Denmark and 1814 is correct?"),
            ("Hvilket nordisk unionsforhold endte i 1814?", "Which Nordic union relationship ended in 1814?"),
            ("Hvorfor er 1814 knyttet både til Danmark og til egen grunnlov?", "Why is 1814 linked both to Denmark and to Norway's own constitution?"),
        ],
    },
    {
        "correct": ("Storting og Grunnlov har røtter i 1814", "The Storting and the Constitution have roots in 1814"),
        "wrongs": [
            ("Stortinget ble opprettet først i 2011", "The Storting was first established in 2011"),
            ("Grunnloven erstattet Stortinget i 1940", "The Constitution replaced the Storting in 1940"),
            ("1814 avskaffet all nasjonalforsamling", "1814 abolished all national assemblies"),
        ],
        "exp": (
            "Det moderne norske demokratiet bygger på grunnlovstradisjonen fra 1814, selv om institusjonene har utviklet seg.",
            "Modern Norwegian democracy builds on the constitutional tradition from 1814, even though the institutions have developed.",
        ),
        "stems": [
            ("Hvor har Storting og Grunnlov historiske røtter?", "Where do the Storting and the Constitution have historical roots?"),
            ("Hvilken påstand om institusjonenes opphav er riktig?", "Which statement about the origin of the institutions is correct?"),
            ("Hvorfor pekes det på 1814 når dagens styresett forklares?", "Why is 1814 pointed to when today's system of government is explained?"),
            ("Hva bandt nasjonalforsamling og grunnlov sammen tidlig på 1800-tallet?", "What bound the national assembly and the constitution together in the early 19th century?"),
        ],
    },
    {
        "correct": ("Etter 1945 ble landet gjenoppbygd og offentlige ordninger utvidet", "After 1945 the country was rebuilt and public schemes expanded"),
        "wrongs": [
            ("Etter 1945 ble alle skoler stengt for godt", "After 1945 all schools were closed for good"),
            ("Etter 1945 ble Norge en del av Nazi-Tyskland", "After 1945 Norway became part of Nazi Germany"),
            ("Etter 1945 forsvant all internasjonalt samarbeid", "After 1945 all international cooperation disappeared"),
        ],
        "exp": (
            "Freden i 1945 åpnet for gjenreising, økonomisk vekst over tid og utbygging av velferd.",
            "Peace in 1945 opened for reconstruction, economic growth over time and the building of welfare.",
        ),
        "stems": [
            ("Hva skjedde i Norge etter 1945 på samfunnsnivå?", "What happened in Norway after 1945 at society level?"),
            ("Hvilken påstand om gjenreisingen er riktig?", "Which statement about reconstruction is correct?"),
            ("Hvorfor kalles tiden etter krigen en gjenreisingsperiode?", "Why is the time after the war called a reconstruction period?"),
            ("Hvordan hang fred i 1945 sammen med senere velferd?", "How did peace in 1945 connect to later welfare?"),
        ],
    },
    {
        "correct": ("Terroren 22. juli var et angrep på demokratiske mål, og saken ble behandlet i rettsvesenet", "The 22 July terror was an attack on democratic targets, and the case was handled in the courts"),
        "wrongs": [
            ("Etter 22. juli ble alle valg avlyst for alltid", "After 22 July all elections were cancelled forever"),
            ("22. juli førte til at Grunnloven ble strøket", "22 July led to the Constitution being deleted"),
            ("Terroren ble aldri etterforsket", "The terror was never investigated"),
        ],
        "exp": (
            "Angrepet rammet regjeringskvartalet og AUF-leiren på Utøya. Myndighetene svarte med politi, etterforskning og rettssak.",
            "The attack hit the government quarter and the AUF camp on Utøya. The authorities responded with police, investigation and a trial.",
        ),
        "stems": [
            ("Hvordan møtte samfunnet terroren 22. juli?", "How did society meet the 22 July terror?"),
            ("Hvilken påstand om rettsstaten etter 22. juli er riktig?", "Which statement about the rule of law after 22 July is correct?"),
            ("Hva ble rammet 22. juli 2011, og hvordan ble saken fulgt opp?", "What was hit on 22 July 2011, and how was the case followed up?"),
            ("Hvorfor er 22. juli også en fortelling om demokratiets svar på vold?", "Why is 22 July also a story about democracy's response to violence?"),
        ],
    },
    {
        "correct": ("I 1905 fortsatte Norge som selvstendig kongerike", "In 1905 Norway continued as an independent kingdom"),
        "wrongs": [
            ("I 1905 ble Norge en amerikansk delstat", "In 1905 Norway became a US state"),
            ("I 1905 avskaffet Norge all statsoverhode-rolle", "In 1905 Norway abolished all head-of-state role"),
            ("I 1905 ble Norge okkupert av Danmark på nytt", "In 1905 Norway was occupied by Denmark again"),
        ],
        "exp": (
            "Etter unionsoppløsningen valgte Norge å være et selvstendig monarki med egen konge.",
            "After the dissolution of the union Norway chose to be an independent monarchy with its own king.",
        ),
        "stems": [
            ("Hvilken statsform fortsatte Norge med etter 1905?", "Which form of state did Norway continue with after 1905?"),
            ("Hvilken påstand om selvstendigheten i 1905 er riktig?", "Which statement about independence in 1905 is correct?"),
            ("Ble Norge republikk i 1905?", "Did Norway become a republic in 1905?"),
            ("Hvorfor sies det at 1905 ga Norge full selvstendighet som kongerike?", "Why is it said that 1905 gave Norway full independence as a kingdom?"),
        ],
    },
    {
        "correct": ("Under okkupasjonen ble det demokratiske styret satt til side", "During the occupation democratic government was set aside"),
        "wrongs": [
            ("Okkupasjonen styrket Stortingets daglige makt", "The occupation strengthened the Storting's day-to-day power"),
            ("Nazi-styret var det samme som vanlig parlamentarisme", "Nazi rule was the same as ordinary parliamentarism"),
            ("Valg og ytringsfrihet økte under okkupasjonen", "Elections and freedom of expression increased during the occupation"),
        ],
        "exp": (
            "Okkupasjonen betydde at norske demokratiske organer ikke kunne styre fritt. Det forklarer verdien av dagens rettsstat.",
            "Occupation meant that Norwegian democratic bodies could not govern freely. That explains the value of today's rule of law.",
        ),
        "stems": [
            ("Hva skjedde med demokratiet under okkupasjonen?", "What happened to democracy during the occupation?"),
            ("Hvilken påstand om styret 1940–1945 er riktig?", "Which statement about government in 1940–1945 is correct?"),
            ("Hvorfor kunne ikke Stortinget styre som normalt under krigen?", "Why could the Storting not govern as normal during the war?"),
            ("Hva viser okkupasjonen om hvor sårbare frie institusjoner kan være?", "What does the occupation show about how vulnerable free institutions can be?"),
        ],
    },
    {
        "correct": ("Kvinners stemmerett i 1913 var et steg mot like politiske rettigheter", "Women's suffrage in 1913 was a step towards equal political rights"),
        "wrongs": [
            ("1913 tok stemmeretten fra alle kvinner", "1913 took the vote away from all women"),
            ("1913 gjaldt bare stemmerett for barn under 12 år", "1913 applied only to voting rights for children under 12"),
            ("1913 innførte okkupasjon", "1913 introduced occupation"),
        ],
        "exp": (
            "Politisk likestilling kom trinnvis. 1913 er et hovedår for kvinners nasjonale stemmerett.",
            "Political equality came in stages. 1913 is a key year for women's national suffrage.",
        ),
        "stems": [
            ("Hva betydde 1913 for politisk likestilling?", "What did 1913 mean for political equality?"),
            ("Hvilken påstand om kvinners politiske rettigheter er riktig?", "Which statement about women's political rights is correct?"),
            ("Hvorfor er stemmerett for kvinner en del av demokratiets historie?", "Why is women's suffrage part of the history of democracy?"),
            ("Hvordan endret 1913 hvem som kunne velge Stortinget?", "How did 1913 change who could elect the Storting?"),
        ],
    },
    {
        "correct": ("NATO er et forsvarsforbund Norge sluttet seg til etter krigen", "NATO is a defence alliance Norway joined after the war"),
        "wrongs": [
            ("NATO er en skatteetat i kommunene", "NATO is a tax office in the municipalities"),
            ("NATO ble grunnlagt i 1814 på Eidsvoll", "NATO was founded in 1814 at Eidsvoll"),
            ("Norge forlot all alliansepolitikk i 1905 og har aldri samarbeidet siden", "Norway left all alliance policy in 1905 and has never cooperated since"),
        ],
        "exp": (
            "Etter krigen valgte Norge samarbeid med allierte i NATO for sikkerhet.",
            "After the war Norway chose cooperation with allies in NATO for security.",
        ),
        "stems": [
            ("Når, på et overordnet nivå, knyttet Norge seg til NATO?", "When, at a high level, did Norway attach itself to NATO?"),
            ("Hvilken påstand om etterkrigstidens forsvarssamarbeid er riktig?", "Which statement about postwar defence cooperation is correct?"),
            ("Hvorfor er NATO et etterkrigsvalg, ikke et 1814-vedtak?", "Why is NATO a postwar choice, not an 1814 decision?"),
            ("Hva slags samarbeid er NATO i norsk historie?", "What kind of cooperation is NATO in Norwegian history?"),
        ],
    },
    {
        "correct": ("FN er en internasjonal organisasjon for fred og samarbeid mellom stater", "The UN is an international organisation for peace and cooperation between states"),
        "wrongs": [
            ("FN er Norges høyesterett", "The UN is Norway's Supreme Court"),
            ("FN erstattet kommunene i 1905", "The UN replaced the municipalities in 1905"),
            ("FN ble opprettet for å skrive Norges grunnlov i 1814", "The UN was created to write Norway's constitution in 1814"),
        ],
        "exp": (
            "Etter 1945 ble FN en hovedarena for internasjonalt samarbeid. Norge har vært en aktiv deltaker.",
            "After 1945 the UN became a main arena for international cooperation. Norway has been an active participant.",
        ),
        "stems": [
            ("Hva er FN i etterkrigshistorien?", "What is the UN in postwar history?"),
            ("Hvilken påstand om FN som organisasjon er riktig?", "Which statement about the UN as an organisation is correct?"),
            ("Hvorfor arbeider Norge gjennom FN i tillegg til nasjonal politikk?", "Why does Norway work through the UN in addition to national politics?"),
            ("Hvilken rolle har FN for fred mellom stater?", "What role does the UN have for peace between states?"),
        ],
    },
    {
        "correct": ("17. mai knyttes til Grunnloven, ikke til unionsoppløsningen i 1905", "17 May is linked to the Constitution, not to the dissolution of the union in 1905"),
        "wrongs": [
            ("17. mai feires fordi 1905 skjedde 17. mai", "17 May is celebrated because 1905 happened on 17 May"),
            ("17. mai er okkupasjonens startdato", "17 May is the occupation's start date"),
            ("17. mai innførte kvinners stemmerett i 1913", "17 May introduced women's suffrage in 1913"),
        ],
        "exp": (
            "Nasjonaldagen er grunnlovsdagen. Selvstendigheten i 1905 er en annen merkedag i historien.",
            "The national day is Constitution Day. Independence in 1905 is a different landmark in history.",
        ),
        "stems": [
            ("Hva knyttes 17. mai til, 1814 eller 1905?", "What is 17 May linked to, 1814 or 1905?"),
            ("Hvilken påstand om nasjonaldagen og historiske merkedager er riktig?", "Which statement about the national day and historical landmarks is correct?"),
            ("En person blander 17. mai med 1905. Hva er mest presist?", "A person mixes up 17 May with 1905. What is most precise?"),
            ("Hvorfor er ikke 17. mai unionsoppløsningens dag?", "Why is 17 May not the day of the dissolution of the union?"),
        ],
    },
]
