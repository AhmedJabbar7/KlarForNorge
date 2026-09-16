"""25 exam-stable facts × 4 stems = 100 questions for leisure."""

FACTS = [
    {
        "correct": ("17. mai", "17 May"),
        "wrongs": [
            ("1. mai", "1 May"),
            ("7. juni", "7 June"),
            ("25. desember", "25 December"),
        ],
        "exp": (
            "Norges nasjonaldag er 17. mai, knyttet til Grunnloven av 1814.",
            "Norway's national day is 17 May, linked to the Constitution of 1814.",
        ),
        "stems": [
            ("Når er Norges nasjonaldag?", "When is Norway's national day?"),
            ("Hvilken dato feires som nasjonaldag i Norge?", "Which date is celebrated as national day in Norway?"),
            ("Barn går i tog med flagg en dag i mai. Hvilken dag er nasjonaldagen?", "Children walk in a parade with flags on a day in May. Which day is the national day?"),
            ("Hvilken påstand om datoen for nasjonaldagen er riktig?", "Which statement about the date of the national day is correct?"),
        ],
    },
    {
        "correct": ("Den markerer Grunnloven av 1814", "It marks the Constitution of 1814"),
        "wrongs": [
            ("Den markerer bare unionsoppløsningen i 1905", "It marks only the dissolution of the union in 1905"),
            ("Den er EUs offisielle festdag", "It is the EU's official feast day"),
            ("Den feirer bare vinter-OL", "It only celebrates the Winter Olympics"),
        ],
        "exp": (
            "17. mai er knyttet til at Norge fikk sin grunnlov i 1814. Dagen feires med tog, flagg og fest.",
            "17 May is linked to Norway getting its constitution in 1814. The day is celebrated with parades, flags and festivities.",
        ),
        "stems": [
            ("Hva er 17. mai knyttet til i norsk historie?", "What is 17 May linked to in Norwegian history?"),
            ("Hvilken påstand om bakgrunnen for nasjonaldagen er riktig?", "Which statement about the background of the national day is correct?"),
            ("Hvorfor feirer mange 17. mai med tog og flagg?", "Why do many people celebrate 17 May with parades and flags?"),
            ("Hvilket historisk dokument er nasjonaldagen særlig knyttet til?", "Which historical document is the national day especially linked to?"),
        ],
    },
    {
        "correct": ("Friluftsliv er en viktig del av kulturen", "Outdoor life is an important part of the culture"),
        "wrongs": [
            ("Friluftsliv er forbudt uten lisens fra staten", "Outdoor life is forbidden without a state licence"),
            ("Naturen er stengt for vanlige folk", "Nature is closed to ordinary people"),
            ("Bare turister kan gå på tur", "Only tourists may go hiking"),
        ],
        "exp": (
            "Friluftsliv – å være ute i naturen – er en viktig del av norsk kultur og fritid.",
            "Friluftsliv – being outdoors in nature – is an important part of Norwegian culture and leisure.",
        ),
        "stems": [
            ("Hva kjennetegner friluftsliv i Norge?", "What characterises outdoor life in Norway?"),
            ("Hvilken påstand om friluftsliv er riktig?", "Which statement about outdoor life is correct?"),
            ("Mange går tur i skog og fjell på fritiden. Hva sier det om kulturen?", "Many people hike in forests and mountains in their free time. What does that say about the culture?"),
            ("Hvorfor er naturen sentral i norsk fritid?", "Why is nature central in Norwegian leisure?"),
        ],
    },
    {
        "correct": ("Allemannsretten gir rett til ferdsel i utmark på visse vilkår", "The right of public access gives a right to travel in uncultivated land on certain conditions"),
        "wrongs": [
            ("Alle kan bygge hus hvor som helst i naturen", "Anyone may build a house anywhere in nature"),
            ("Allemannsretten gjelder bare for norske statsborgere", "The right of public access applies only to Norwegian citizens"),
            ("Det er forbudt å gå i skog uten grunneierens navn", "It is forbidden to walk in forest without the landowner's name"),
        ],
        "exp": (
            "Allemannsretten gir blant annet rett til å ferdes i utmark, med plikter og begrensninger.",
            "The right of public access includes among other things a right to travel in uncultivated land, with duties and limits.",
        ),
        "stems": [
            ("Hva gir allemannsretten blant annet rett til?", "What does the right of public access among other things give a right to?"),
            ("Hvilken påstand om allemannsretten er riktig?", "Which statement about the right of public access is correct?"),
            ("Du vil gå tur i utmark. Hvilken rett kan være aktuell?", "You want to hike in uncultivated land. Which right may apply?"),
            ("Hvorfor kan man ofte ferdes i norsk natur uten å eie bakken?", "Why can one often travel in Norwegian nature without owning the land?"),
        ],
    },
    {
        "correct": ("Allemannsretten innebærer også plikter", "The right of public access also involves duties"),
        "wrongs": [
            ("Retten gjelder uten noen hensyn til andre", "The right applies with no regard for others"),
            ("Man kan gjøre hva man vil mot naturen", "One may do whatever one wants to nature"),
            ("Plikter gjelder bare for utenlandske turister", "Duties apply only to foreign tourists"),
        ],
        "exp": (
            "Allemannsretten er både rettigheter og plikter: ta hensyn til natur, dyr, folk og eiendom.",
            "The right of public access is both rights and duties: show consideration for nature, animals, people and property.",
        ),
        "stems": [
            ("Hva er sant om plikter ved allemannsretten?", "What is true about duties under the right of public access?"),
            ("Hvilken påstand om rett og plikt i naturen er riktig?", "Which statement about right and duty in nature is correct?"),
            ("Du bruker allemannsretten. Må du ta hensyn til andre?", "You use the right of public access. Must you show consideration for others?"),
            ("Hvorfor er allemannsretten mer enn en frihet uten grenser?", "Why is the right of public access more than a freedom without limits?"),
        ],
    },
    {
        "correct": ("Man skal ikke forsøple naturen", "One must not litter in nature"),
        "wrongs": [
            ("Søppel i naturen er tillatt hvis man eier hytte", "Litter in nature is allowed if one owns a cabin"),
            ("Bare kommunene har ansvar for søppel i skogen", "Only municipalities are responsible for litter in the forest"),
            ("Plast kan kastes fritt langs stier", "Plastic may be thrown freely along trails"),
        ],
        "exp": (
            "Den som bruker naturen skal ikke forsøple. Ta med søppel hjem eller bruk søppelkasser.",
            "Anyone who uses nature must not litter. Take rubbish home or use bins.",
        ),
        "stems": [
            ("Hva gjelder for søppel i naturen?", "What applies to litter in nature?"),
            ("Hvilken påstand om forsøpling er riktig?", "Which statement about littering is correct?"),
            ("Etter en tur har du emballasje. Hva bør du gjøre?", "After a hike you have packaging. What should you do?"),
            ("Hvorfor er det feil å legge igjen søppel i skogen?", "Why is it wrong to leave litter in the forest?"),
        ],
    },
    {
        "correct": ("Det er begrensninger nær hus og dyrket mark", "There are limits near houses and cultivated land"),
        "wrongs": [
            ("Man kan telte i hagen til fremmede uten videre", "One may camp in strangers' gardens without further ado"),
            ("Dyrket mark er fritt lekeområde hele året", "Cultivated land is a free play area all year"),
            ("Allemannsretten gjelder inne i folks stuer", "The right of public access applies inside people's living rooms"),
        ],
        "exp": (
            "Allemannsretten gjelder særlig utmark. Nær hus og på dyrket mark er det viktige begrensninger.",
            "The right of public access applies especially to uncultivated land. Near houses and on cultivated land there are important limits.",
        ),
        "stems": [
            ("Hvor gjelder allemannsretten særlig begrenset?", "Where is the right of public access especially limited?"),
            ("Hvilken påstand om hus og dyrket mark er riktig?", "Which statement about houses and cultivated land is correct?"),
            ("Du nærmer deg et bolighus og en åker. Hva bør du huske?", "You approach a house and a field. What should you remember?"),
            ("Hvorfor kan man ikke fritt ferdes over innmark som over utmark?", "Why can one not travel as freely over cultivated land as over uncultivated land?"),
        ],
    },
    {
        "correct": ("Idrettslag er vanlige fritidsarenaer", "Sports clubs are common leisure arenas"),
        "wrongs": [
            ("Idrett er forbeholdt profesjonelle utøvere", "Sport is reserved for professional athletes"),
            ("Det er forbudt å organisere barneidrett", "It is forbidden to organise children's sport"),
            ("Bare skoler kan ha idrett", "Only schools may have sport"),
        ],
        "exp": (
            "Mange deltar i idrettslag. Organisert idrett er en vanlig del av fritiden for barn og voksne.",
            "Many people take part in sports clubs. Organised sport is a common part of leisure for children and adults.",
        ),
        "stems": [
            ("Hva er sant om idrettslag i Norge?", "What is true about sports clubs in Norway?"),
            ("Hvilken påstand om organisert idrett er riktig?", "Which statement about organised sport is correct?"),
            ("Et barn vil spille fotball på fritiden. Hvor er det vanlig å være med?", "A child wants to play football in their free time. Where is it common to take part?"),
            ("Hvorfor er idrettslag viktige i lokalsamfunnet?", "Why are sports clubs important in the local community?"),
        ],
    },
    {
        "correct": ("Kor og sangkor er vanlige kulturaktiviteter", "Choirs are common cultural activities"),
        "wrongs": [
            ("Kor er forbudt uten kirkelig tillatelse", "Choirs are forbidden without church permission"),
            ("Bare profesjonelle sangere kan synge i kor", "Only professional singers may sing in a choir"),
            ("Det finnes ingen frivillige kor i Norge", "There are no voluntary choirs in Norway"),
        ],
        "exp": (
            "Mange deltar i kor og andre kulturgrupper på fritiden.",
            "Many people take part in choirs and other cultural groups in their free time.",
        ),
        "stems": [
            ("Hva er sant om kor som fritidsaktivitet?", "What is true about choirs as a leisure activity?"),
            ("Hvilken påstand om sang og kor er riktig?", "Which statement about singing and choirs is correct?"),
            ("En voksen vil synge sammen med andre. Hva er en vanlig arena?", "An adult wants to sing with others. What is a common arena?"),
            ("Hvorfor er kor en del av norsk organisasjonsliv?", "Why are choirs part of Norwegian organisational life?"),
        ],
    },
    {
        "correct": ("Speider og lignende organisasjoner tilbyr aktiviteter for barn og unge", "Scouts and similar organisations offer activities for children and young people"),
        "wrongs": [
            ("Speiderarbeid er forbudt i Norge", "Scouting is forbidden in Norway"),
            ("Bare militæret kan organisere barn i grupper", "Only the military may organise children in groups"),
            ("Barn kan ikke delta i frivillige foreninger", "Children cannot take part in voluntary associations"),
        ],
        "exp": (
            "Speideren og andre barne- og ungdomsorganisasjoner er vanlige fritidstilbud.",
            "The scouts and other children's and youth organisations are common leisure offers.",
        ),
        "stems": [
            ("Hva er sant om speider og lignende lag?", "What is true about scouts and similar groups?"),
            ("Hvilken påstand om barneorganisasjoner er riktig?", "Which statement about children's organisations is correct?"),
            ("Et barn vil på tur og lære praktiske ferdigheter i en forening. Hva kan være aktuelt?", "A child wants to go on trips and learn practical skills in an association. What may be relevant?"),
            ("Hvem kan organisere fritidsaktiviteter for barn utenom skolen?", "Who can organise leisure activities for children outside school?"),
        ],
    },
    {
        "correct": ("Frivillige er viktige i idrett, kultur og lokalsamfunn", "Volunteers are important in sport, culture and local communities"),
        "wrongs": [
            ("All fritid styres bare av betalte ansatte", "All leisure is run only by paid staff"),
            ("Frivillig innsats er forbudt", "Voluntary effort is forbidden"),
            ("Bare kommunen kan drive lag", "Only the municipality may run clubs"),
        ],
        "exp": (
            "Mye av organisert fritid drives av frivillige: trenere, ledere og styremedlemmer.",
            "Much organised leisure is run by volunteers: coaches, leaders and board members.",
        ),
        "stems": [
            ("Hva er sant om frivillige i norsk fritidsliv?", "What is true about volunteers in Norwegian leisure life?"),
            ("Hvilken påstand om frivillig innsats er riktig?", "Which statement about voluntary effort is correct?"),
            ("Et idrettslag trenger trenere på kveldstid. Hvem gjør ofte jobben?", "A sports club needs coaches in the evening. Who often does the job?"),
            ("Hvorfor fungerer mange lag uten at alle er lønnet?", "Why do many clubs function without everyone being paid?"),
        ],
    },
    {
        "correct": ("Mange lag tar medlemskontingent, uten at beløpet er fast nasjonalt", "Many clubs charge a membership fee, without a nationally fixed amount"),
        "wrongs": [
            ("Alle lag er alltid helt gratis for alle", "All clubs are always completely free for everyone"),
            ("Stortinget fastsetter én nasjonal kontingent for alle lag", "The Storting sets one national fee for all clubs"),
            ("Medlemskap i idrettslag er forbudt å ta betalt for", "It is forbidden to charge for sports club membership"),
        ],
        "exp": (
            "Foreninger kan kreve medlemskontingent. Beløpene varierer og er lokale; de står ikke som faste eksamenssatser.",
            "Associations may charge a membership fee. Amounts vary and are local; they are not fixed exam rates.",
        ),
        "stems": [
            ("Hva er sant om medlemskontingent i lag?", "What is true about membership fees in clubs?"),
            ("Hvilken påstand om betaling til foreninger er riktig?", "Which statement about payment to associations is correct?"),
            ("Et barn skal inn i et idrettslag. Må familien regne med at det kan koste noe?", "A child will join a sports club. Should the family expect that it may cost something?"),
            ("Hvorfor kan man ikke oppgi ett fast beløp for alle lagsavgifter?", "Why can one not give one fixed amount for all club fees?"),
        ],
    },
    {
        "correct": ("Folkebibliotek lar deg vanligvis låne bøker gratis", "Public libraries usually let you borrow books for free"),
        "wrongs": [
            ("Bibliotek krever alltid skolepenger per bok", "Libraries always charge school fees per book"),
            ("Bare universitetsansatte kan låne", "Only university staff may borrow"),
            ("Bibliotek er stengt for barn", "Libraries are closed to children"),
        ],
        "exp": (
            "Folkebibliotekene er et offentlig tilbud. Det er vanligvis gratis å låne bøker og annet materiale.",
            "Public libraries are a public service. It is usually free to borrow books and other material.",
        ),
        "stems": [
            ("Hva er sant om folkebibliotek?", "What is true about public libraries?"),
            ("Hvilken påstand om å låne bøker er riktig?", "Which statement about borrowing books is correct?"),
            ("Du vil lese uten å kjøpe boken. Hvor kan du vanligvis låne gratis?", "You want to read without buying the book. Where can you usually borrow for free?"),
            ("Hvorfor er biblioteket viktig for fritid og læring?", "Why is the library important for leisure and learning?"),
        ],
    },
    {
        "correct": ("Dugnad er frivillig felles innsats for et lag eller nabolag", "Dugnad is voluntary communal work for a club or neighbourhood"),
        "wrongs": [
            ("Dugnad er en skatt man betaler til staten", "Dugnad is a tax one pays to the state"),
            ("Dugnad er tvangsarbeid organisert av politiet", "Dugnad is forced labour organised by the police"),
            ("Dugnad betyr å leie inn et firma", "Dugnad means hiring a company"),
        ],
        "exp": (
            "Dugnad er når medlemmer eller naboer stiller opp og gjør en jobb sammen, vanligvis uten lønn.",
            "Dugnad is when members or neighbours turn up and do a job together, usually unpaid.",
        ),
        "stems": [
            ("Hva betyr dugnad?", "What does dugnad mean?"),
            ("Hvilken påstand om dugnad er riktig?", "Which statement about dugnad is correct?"),
            ("Et idrettslag ber foreldre male klubbhuset en lørdag. Hva kalles slik innsats ofte?", "A sports club asks parents to paint the clubhouse on a Saturday. What is such effort often called?"),
            ("Hvorfor er dugnad vanlig i norske lag?", "Why is dugnad common in Norwegian clubs?"),
        ],
    },
    {
        "correct": ("Det er religionsfrihet", "There is freedom of religion"),
        "wrongs": [
            ("Bare én religion er tillatt", "Only one religion is allowed"),
            ("Religion er forbudt i det offentlige", "Religion is forbidden in public"),
            ("Barn kan ikke ha noen tro", "Children cannot have any faith"),
        ],
        "exp": (
            "I Norge er det religions- og livssynsfrihet. Man kan tro, skifte tro eller ikke tro.",
            "In Norway there is freedom of religion and belief. One may believe, change belief, or not believe.",
        ),
        "stems": [
            ("Må alle i Norge tilhøre samme religion?", "Must everyone in Norway belong to the same religion?"),
            ("Hva innebærer tros- og livssynsfrihet i fritid og foreningsliv?", "What does freedom of belief mean in leisure and organisational life?"),
            ("En familie vil praktisere sin religion i fritiden. Hva er utgangspunktet?", "A family wants to practise its religion in leisure time. What is the starting point?"),
            ("Hvorfor kan ulike trossamfunn være synlige i lokalsamfunnet?", "Why can different faith communities be visible in the local community?"),
        ],
    },
    {
        "correct": ("Mange barn deltar i organiserte fritidsaktiviteter", "Many children take part in organised leisure activities"),
        "wrongs": [
            ("Barn har forbud mot fritidsaktiviteter etter skoletid", "Children are forbidden from leisure activities after school"),
            ("Bare voksne kan være med i lag", "Only adults may join clubs"),
            ("Organiserte aktiviteter finnes bare i Oslo", "Organised activities exist only in Oslo"),
        ],
        "exp": (
            "Idrett, kultur, speider og andre lag er vanlige fritidstilbud for barn.",
            "Sport, culture, scouts and other clubs are common leisure offers for children.",
        ),
        "stems": [
            ("Hva er sant om barns fritid i Norge?", "What is true about children's leisure in Norway?"),
            ("Hvilken påstand om organiserte barneaktiviteter er riktig?", "Which statement about organised children's activities is correct?"),
            ("Et barn er ferdig på skolen og vil på trening eller kor. Er det uvanlig?", "A child has finished school and wants to go to training or choir. Is that unusual?"),
            ("Hvem er ofte målgruppe for idrettslag og korps?", "Who is often the target group for sports clubs and bands?"),
        ],
    },
    {
        "correct": ("Man skal ta hensyn til natur, dyr og andre mennesker", "One shall show consideration for nature, animals and other people"),
        "wrongs": [
            ("Hensyn gjelder bare i nasjonalparker", "Consideration applies only in national parks"),
            ("Dyr i utmark kan forstyrres fritt", "Animals in uncultivated land may be disturbed freely"),
            ("Andre turgåere har ingen rett til ro", "Other hikers have no right to peace"),
        ],
        "exp": (
            "Bruk av naturen skal skje med hensyn: ikke skade, ikke unødig forstyrre, og vis respekt.",
            "Use of nature shall happen with consideration: do not damage, do not disturb unnecessarily, and show respect.",
        ),
        "stems": [
            ("Hva forventes når man er på tur i naturen?", "What is expected when one is out in nature?"),
            ("Hvilken påstand om hensyn i friluftslivet er riktig?", "Which statement about consideration in outdoor life is correct?"),
            ("Du møter beitedyr og andre turgåere. Hva bør du gjøre?", "You meet grazing animals and other hikers. What should you do?"),
            ("Hvorfor er allemannsretten knyttet til respekt?", "Why is the right of public access linked to respect?"),
        ],
    },
    {
        "correct": ("Kulturforeninger og korps er del av organisasjonslivet", "Cultural associations and bands are part of organisational life"),
        "wrongs": [
            ("Bare idrett teller som fritid", "Only sport counts as leisure"),
            ("Musikkforeninger er forbudt utenfor skolen", "Music associations are forbidden outside school"),
            ("Korps kan bare eies av staten", "Bands can only be owned by the state"),
        ],
        "exp": (
            "Fritid omfatter også kultur: korps, teaterlag, dans og andre foreninger.",
            "Leisure also includes culture: bands, theatre groups, dance and other associations.",
        ),
        "stems": [
            ("Hva er sant om kulturforeninger?", "What is true about cultural associations?"),
            ("Hvilken påstand om korps og kultur på fritiden er riktig?", "Which statement about bands and culture in leisure time is correct?"),
            ("Et barn vil spille i skolekorps. Er det en kjent fritidsform?", "A child wants to play in a school band. Is that a known form of leisure?"),
            ("Hvorfor er ikke idrett den eneste organiserte fritiden?", "Why is sport not the only organised leisure?"),
        ],
    },
    {
        "correct": ("Trossamfunn kan også tilby fellesskap og aktiviteter", "Faith communities can also offer community and activities"),
        "wrongs": [
            ("Kirker og moskeer kan aldri ha barneaktiviteter", "Churches and mosques may never have children's activities"),
            ("Bare én type trossamfunn kan møtes", "Only one type of faith community may meet"),
            ("Religiøse møter er forbudt for familier", "Religious meetings are forbidden for families"),
        ],
        "exp": (
            "Religionsfrihet innebærer at trossamfunn kan samles og ofte har aktiviteter for barn og voksne.",
            "Freedom of religion means that faith communities may gather and often have activities for children and adults.",
        ),
        "stems": [
            ("Hva kan trossamfunn tilby utenom gudstjeneste?", "What can faith communities offer besides worship?"),
            ("Hvilken påstand om religiøse fellesskap og fritid er riktig?", "Which statement about religious communities and leisure is correct?"),
            ("En menighet har barnekor. Er det i strid med trosfriheten?", "A congregation has a children's choir. Is that contrary to freedom of belief?"),
            ("Hvem kan organisere fritid knyttet til tro, innenfor loven?", "Who may organise leisure linked to faith, within the law?"),
        ],
    },
    {
        "correct": ("Utmark er det allemannsretten særlig gjelder, ikke privat hage", "Uncultivated land is what the right of public access especially applies to, not a private garden"),
        "wrongs": [
            ("Allemannsretten gjelder likt på dyrket åker hele vekstsesongen", "The right of public access applies equally on cultivated fields all growing season"),
            ("Privat hage er offentlig turområde", "A private garden is a public hiking area"),
            ("Utmark er stengt for ferdsel hele året", "Uncultivated land is closed to travel all year"),
        ],
        "exp": (
            "Allemannsretten er knyttet til utmark. Privat hage og dyrket mark er ikke fritt turområde på samme måte.",
            "The right of public access is linked to uncultivated land. A private garden and cultivated land are not free hiking areas in the same way.",
        ),
        "stems": [
            ("Hvor gjelder allemannsretten særlig?", "Where does the right of public access especially apply?"),
            ("Hvilken påstand om utmark og innmark er riktig?", "Which statement about uncultivated and cultivated land is correct?"),
            ("Du ser en inngjerdet hage og en skogsti. Hvor er ferdsel vanligvis mest åpen?", "You see a fenced garden and a forest path. Where is travel usually most open?"),
            ("Hvorfor er ikke naboens plen et allemannsområde?", "Why is the neighbour's lawn not an area of public access?"),
        ],
    },
    {
        "correct": ("Lokallag bygger ofte på medlemskap", "Local clubs are often based on membership"),
        "wrongs": [
            ("Man kan aldri bli medlem av et lag", "One can never become a member of a club"),
            ("Medlemskap er bare for kommunestyret", "Membership is only for the municipal council"),
            ("Alle innbyggere er automatisk medlemmer av alle lag", "All residents are automatically members of all clubs"),
        ],
        "exp": (
            "Idrettslag, kor og speider bygger ofte på at man melder seg inn som medlem.",
            "Sports clubs, choirs and scouts are often based on signing up as a member.",
        ),
        "stems": [
            ("Hvordan blir man vanligvis med i et idrettslag eller kor?", "How does one usually join a sports club or choir?"),
            ("Hvilken påstand om medlemskap i foreninger er riktig?", "Which statement about membership in associations is correct?"),
            ("En familie vil at barnet skal spille i et lag. Hva er en vanlig vei inn?", "A family wants the child to play in a club. What is a common way in?"),
            ("Hvem bestemmer vanligvis om du er medlem av et lag?", "Who usually decides whether you are a member of a club?"),
        ],
    },
    {
        "correct": ("Friluftsliv kan være både tur alene og tur med andre", "Outdoor life can be both hiking alone and hiking with others"),
        "wrongs": [
            ("Friluftsliv er bare tillatt i organiserte grupper", "Outdoor life is only allowed in organised groups"),
            ("Det er forbudt å gå tur uten guide", "It is forbidden to hike without a guide"),
            ("Barn kan aldri være med på tur", "Children may never come along on a hike"),
        ],
        "exp": (
            "Friluftsliv kan være familieutflukt, lagstur eller en tur på egen hånd, med sunn fornuft og hensyn.",
            "Outdoor life can be a family outing, a club trip or a hike on one's own, with common sense and consideration.",
        ),
        "stems": [
            ("Hvordan kan man drive friluftsliv?", "How can one practise outdoor life?"),
            ("Hvilken påstand om turformer er riktig?", "Which statement about forms of hiking is correct?"),
            ("En familie vil på søndagstur uten å være med i et lag. Er det mulig?", "A family wants a Sunday hike without belonging to a club. Is that possible?"),
            ("Må man alltid ha guide for å gå i norsk natur?", "Must one always have a guide to walk in Norwegian nature?"),
        ],
    },
    {
        "correct": ("Nasjonaldagen feires ofte med barnetog og flagg", "The national day is often celebrated with a children's parade and flags"),
        "wrongs": [
            ("17. mai er en vanlig arbeidsdag uten markering", "17 May is an ordinary working day with no marking"),
            ("Barnetog er forbudt på nasjonaldagen", "Children's parades are forbidden on the national day"),
            ("Flagg er forbudt 17. mai", "Flags are forbidden on 17 May"),
        ],
        "exp": (
            "17. mai preges ofte av barnetog, musikk, flagg og bunad eller finstasen.",
            "17 May is often marked by children's parades, music, flags and bunad or festive clothes.",
        ),
        "stems": [
            ("Hvordan feires 17. mai ofte?", "How is 17 May often celebrated?"),
            ("Hvilken påstand om feiringen av nasjonaldagen er riktig?", "Which statement about celebrating the national day is correct?"),
            ("Skolebarn går i tog med norske flagg. Hvilken dag er det typisk?", "Schoolchildren walk in a parade with Norwegian flags. Which day is that typical of?"),
            ("Hvem er ofte synlige i toget 17. mai?", "Who are often visible in the parade on 17 May?"),
        ],
    },
    {
        "correct": ("Man kan stå utenfor religion, eller skifte livssyn", "One may stand outside religion, or change one's worldview"),
        "wrongs": [
            ("Alle må tilhøre Den norske kirke", "Everyone must belong to the Church of Norway"),
            ("Det er forbudt å skifte religion", "It is forbidden to change religion"),
            ("Ateisme er ulovlig", "Atheism is illegal"),
        ],
        "exp": (
            "Religionsfrihet omfatter også retten til ikke å ha noen religion, og til å skifte syn.",
            "Freedom of religion also includes the right not to have a religion, and to change one's view.",
        ),
        "stems": [
            ("Hva inngår i religionsfriheten?", "What is included in freedom of religion?"),
            ("Hvilken påstand om å stå utenfor trossamfunn er riktig?", "Which statement about standing outside a faith community is correct?"),
            ("En voksen vil melde seg ut av et trossamfunn. Hva er utgangspunktet?", "An adult wants to leave a faith community. What is the starting point?"),
            ("Hvorfor kan man leve uten religiøs tilknytning i Norge?", "Why can one live without a religious affiliation in Norway?"),
        ],
    },
    {
        "correct": ("Lokalsamfunnet har ofte både idrett, kultur og frivillighet", "The local community often has sport, culture and volunteering"),
        "wrongs": [
            ("Fritid organisert i lag finnes bare i storbyer", "Leisure organised in clubs exists only in cities"),
            ("Bygder kan ikke ha idrettslag", "Rural areas cannot have sports clubs"),
            ("Frivillighet er erstattet av politiet", "Volunteering has been replaced by the police"),
        ],
        "exp": (
            "Både by og bygd har ofte idrettslag, kor, speider og dugnad som del av hverdagen.",
            "Both towns and rural areas often have sports clubs, choirs, scouts and dugnad as part of everyday life.",
        ),
        "stems": [
            ("Hva kjennetegner ofte fritidslivet lokalt?", "What often characterises local leisure life?"),
            ("Hvilken påstand om lag i by og bygd er riktig?", "Which statement about clubs in town and countryside is correct?"),
            ("En familie flytter til et lite sted. Kan de likevel møte idrett og dugnad?", "A family moves to a small place. Can they still meet sport and dugnad?"),
            ("Hvorfor er frivillige lag viktige utenfor de største byene også?", "Why are voluntary clubs important outside the largest cities as well?"),
        ],
    },
]
