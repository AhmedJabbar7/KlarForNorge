"""25 exam-stable facts × 4 stems = 100 questions for families."""

FACTS = [
    {
        "correct": ("Likestilling mellom kvinner og menn", "Equality between women and men"),
        "wrongs": [
            ("At menn alltid bestemmer i familien", "That men always decide in the family"),
            ("At kvinner ikke skal lønnsarbeide", "That women should not do paid work"),
            ("At bare ett kjønn har politiske rettigheter", "That only one gender has political rights"),
        ],
        "exp": (
            "Likestilling mellom kvinner og menn er en sentral verdi i norsk samfunnsliv, både i arbeid og familie.",
            "Equality between women and men is a central value in Norwegian society, at work and in the family.",
        ),
        "stems": [
            ("Hva er en sentral verdi i norsk samfunnsliv?", "What is a central value in Norwegian society?"),
            ("Hvilken påstand om verdier i Norge er riktig?", "Which statement about values in Norway is correct?"),
            ("En nyinnflyttet familie spør hva som er viktig i norsk kulturliv hjemme og på jobb. Hva er et godt svar?", "A newly arrived family asks what matters in Norwegian culture at home and at work. What is a good answer?"),
            ("Hvorfor snakker man ofte om like rettigheter for kvinner og menn i Norge?", "Why do people often talk about equal rights for women and men in Norway?"),
        ],
    },
    {
        "correct": ("Det er en rettslig avtale med rettigheter og plikter", "It is a legal agreement with rights and duties"),
        "wrongs": [
            ("Det er bare en religiøs seremoni uten rettsvirkning", "It is only a religious ceremony with no legal effect"),
            ("Bare kirken kan inngå gyldig ekteskap", "Only the church can enter into a valid marriage"),
            ("Ekteskap gjelder bare hvis man har barn", "Marriage applies only if the couple has children"),
        ],
        "exp": (
            "Ekteskap er en rettslig avtale. Det gir ektefellene rettigheter og plikter etter norsk lov.",
            "Marriage is a legal agreement. It gives spouses rights and duties under Norwegian law.",
        ),
        "stems": [
            ("Hva er ekteskap etter norsk lov?", "What is marriage under Norwegian law?"),
            ("Hvilken påstand om ekteskap i Norge er riktig?", "Which statement about marriage in Norway is correct?"),
            ("To personer vil gifte seg. Hva beskriver ekteskapet best?", "Two people want to marry. What best describes marriage?"),
            ("Hvorfor er ekteskap mer enn en fest?", "Why is marriage more than a celebration?"),
        ],
    },
    {
        "correct": ("Samboerskap er vanlig", "Cohabitation is common"),
        "wrongs": [
            ("Det er forbudt å bo sammen uten ekteskap", "It is forbidden to live together without marriage"),
            ("Bare eldre par kan være samboere", "Only older couples may cohabit"),
            ("Samboere må alltid være registrert i kirken", "Cohabitants must always be registered in the church"),
        ],
        "exp": (
            "Mange par i Norge lever sammen uten å være gift. Samboerskap er vanlig.",
            "Many couples in Norway live together without being married. Cohabitation is common.",
        ),
        "stems": [
            ("Hva er sant om samboerskap i Norge?", "What is true about cohabitation in Norway?"),
            ("Hvilken påstand om par som bor sammen uten ekteskap er riktig?", "Which statement about couples living together without marriage is correct?"),
            ("Et par bor sammen og har felles økonomi, men er ikke gift. Er dette uvanlig i Norge?", "A couple lives together and shares finances, but is not married. Is this unusual in Norway?"),
            ("Hvorfor møter man ofte samboere i norsk hverdag?", "Why does one often meet cohabiting couples in everyday Norway?"),
        ],
    },
    {
        "correct": ("Barn kan ha samme rettigheter selv om foreldrene ikke er gift", "Children can have the same rights even if the parents are not married"),
        "wrongs": [
            ("Barn uten gifte foreldre har ingen rettigheter", "Children of unmarried parents have no rights"),
            ("Foreldre må gifte seg før barnet kan få personnummer", "Parents must marry before the child can get a national ID number"),
            ("Ugifte foreldre mister automatisk foreldreansvar", "Unmarried parents automatically lose parental responsibility"),
        ],
        "exp": (
            "Det er vanlig og lovlig å ha barn uten å være gift. Barnas rettigheter avhenger ikke av at foreldrene er gift.",
            "It is common and legal to have children without being married. Children's rights do not depend on the parents being married.",
        ),
        "stems": [
            ("Hva gjelder for barn når foreldrene ikke er gift?", "What applies to children when the parents are not married?"),
            ("Hvilken påstand om barn utenfor ekteskap er riktig?", "Which statement about children born outside marriage is correct?"),
            ("Et par får barn uten å gifte seg. Hva er sant om barnet?", "A couple has a child without marrying. What is true about the child?"),
            ("Hvorfor er ekteskap ikke et krav for barns rettigheter?", "Why is marriage not a requirement for children's rights?"),
        ],
    },
    {
        "correct": ("To personer av samme kjønn kan gifte seg", "Two people of the same sex can marry"),
        "wrongs": [
            ("Bare heterofile par kan inngå ekteskap", "Only heterosexual couples can marry"),
            ("Likekjønnet ekteskap er forbudt", "Same-sex marriage is forbidden"),
            ("Samme kjønn kan bare inngå partnerskap i utlandet", "Same-sex couples can only enter a partnership abroad"),
        ],
        "exp": (
            "I Norge kan to kvinner eller to menn inngå ekteskap på lik linje med andre par.",
            "In Norway two women or two men can marry on the same basis as other couples.",
        ),
        "stems": [
            ("Hva er sant om likekjønnet ekteskap i Norge?", "What is true about same-sex marriage in Norway?"),
            ("Hvilken påstand om hvem som kan gifte seg er riktig?", "Which statement about who can marry is correct?"),
            ("To kvinner vil gifte seg i Norge. Hva gjelder?", "Two women want to marry in Norway. What applies?"),
            ("Hvorfor kan to menn inngå ekteskap her?", "Why can two men enter into marriage here?"),
        ],
    },
    {
        "correct": ("18 år", "18 years"),
        "wrongs": [
            ("16 år", "16 years"),
            ("21 år", "21 years"),
            ("Når man gifter seg, uansett alder", "When one marries, regardless of age"),
        ],
        "exp": (
            "Myndighetsalderen i Norge er 18 år. Da er man som hovedregel myndig.",
            "The age of majority in Norway is 18. That is when a person is generally legally adult.",
        ),
        "stems": [
            ("Når blir man myndig i Norge?", "When does a person reach the age of majority in Norway?"),
            ("Hvilken påstand om myndighetsalder er riktig?", "Which statement about the age of majority is correct?"),
            ("En ungdom fyller 18 år. Hva skjer som hovedregel med den juridiske statusen?", "A young person turns 18. What generally happens to their legal status?"),
            ("Hvorfor er 18 år en viktig alder i familieretten?", "Why is 18 an important age in family law?"),
        ],
    },
    {
        "correct": ("Mange familier deler både lønnsarbeid og omsorg for barn", "Many families share both paid work and childcare"),
        "wrongs": [
            ("Bare far skal arbeide utenfor hjemmet", "Only the father should work outside the home"),
            ("Bare mor har ansvar for barn", "Only the mother is responsible for children"),
            ("Loven forbyr at begge foreldre jobber", "The law forbids both parents from working"),
        ],
        "exp": (
            "Det er vanlig at både kvinner og menn er i arbeid og deltar i omsorgen for barn.",
            "It is common that both women and men are in paid work and take part in caring for children.",
        ),
        "stems": [
            ("Hvordan kombinerer mange norske familier arbeid og barn?", "How do many Norwegian families combine work and children?"),
            ("Hvilken påstand om arbeid og barneomsorg er riktig?", "Which statement about work and childcare is correct?"),
            ("Både mor og far har jobb. Er det uvanlig at begge også tar del i omsorgen?", "Both mother and father have jobs. Is it unusual that both also take part in care?"),
            ("Hvem forventes ofte å bidra både økonomisk og i omsorgen?", "Who is often expected to contribute both economically and in care?"),
        ],
    },
    {
        "correct": ("Foreldrepermisjon finnes; regler og satser får du hos NAV", "Parental leave exists; rules and rates are available from NAV"),
        "wrongs": [
            ("Det finnes ingen permisjon når man får barn", "There is no leave when one has a child"),
            ("Bare mødre kan noen gang være hjemme med barn", "Only mothers can ever stay home with children"),
            ("Permisjon fastsettes bare av arbeidsgiver uten offentlig ramme", "Leave is set only by the employer with no public framework"),
        ],
        "exp": (
            "Norge har foreldrepermisjon. Nøyaktige regler, lengde og beløp må sjekkes hos NAV, fordi de kan endres.",
            "Norway has parental leave. Exact rules, length and amounts must be checked with NAV, because they can change.",
        ),
        "stems": [
            ("Hva er sant om foreldrepermisjon i Norge?", "What is true about parental leave in Norway?"),
            ("Hvilken påstand om permisjon ved fødsel er riktig?", "Which statement about leave at childbirth is correct?"),
            ("Et par venter barn og lurer på permisjon. Hva bør de vite først?", "A couple is expecting a child and wonders about leave. What should they know first?"),
            ("Hvor finner man oppdaterte detaljer om foreldrepermisjon?", "Where does one find up-to-date details about parental leave?"),
        ],
    },
    {
        "correct": ("Barn har rett til omsorg, utdanning og beskyttelse", "Children have a right to care, education and protection"),
        "wrongs": [
            ("Barn har ingen egne rettigheter før de er 18", "Children have no rights of their own before they are 18"),
            ("Bare skoleplikt teller, ikke omsorg", "Only the duty to attend school counts, not care"),
            ("Beskyttelse gjelder bare for norske statsborgere", "Protection applies only to Norwegian citizens"),
        ],
        "exp": (
            "Barn har rett til omsorg, utdanning og beskyttelse. Foreldre og samfunnet har et ansvar.",
            "Children have a right to care, education and protection. Parents and society have a responsibility.",
        ),
        "stems": [
            ("Hvilke grunnleggende rettigheter har barn?", "What basic rights do children have?"),
            ("Hvilken påstand om barns rettigheter er riktig?", "Which statement about children's rights is correct?"),
            ("Et barn bor i Norge. Hva har barnet blant annet krav på?", "A child lives in Norway. What is the child among other things entitled to?"),
            ("Hvorfor kan ikke foreldre fritt nekte barn utdanning og omsorg?", "Why may parents not freely deny children education and care?"),
        ],
    },
    {
        "correct": ("Barneloven setter rammer for foreldreansvar og barnets beste", "The Children Act sets frames for parental responsibility and the child's best interests"),
        "wrongs": [
            ("Det finnes ingen lov om barn og foreldre", "There is no law on children and parents"),
            ("Bare religionen regulerer barns rettigheter", "Only religion regulates children's rights"),
            ("Barneloven gjelder kun ved adopsjon", "The Children Act applies only in adoption"),
        ],
        "exp": (
            "Barneloven regulerer blant annet foreldreansvar, samvær og at barnets beste skal veie tungt.",
            "The Children Act regulates among other things parental responsibility, contact, and that the child's best interests shall weigh heavily.",
        ),
        "stems": [
            ("Hva gjør barneloven blant annet?", "What does the Children Act among other things do?"),
            ("Hvilken påstand om barneloven er riktig?", "Which statement about the Children Act is correct?"),
            ("Foreldre er uenige om barnet. Hvilken lov setter sentrale rammer?", "Parents disagree about the child. Which law sets key frames?"),
            ("Hvorfor er barneloven viktig i familiesaker?", "Why is the Children Act important in family cases?"),
        ],
    },
    {
        "correct": ("Vold i nære relasjoner er forbudt", "Domestic violence is forbidden"),
        "wrongs": [
            ("Vold i hjemmet er en privatsak utenfor loven", "Violence at home is a private matter outside the law"),
            ("Bare fysisk vold mot fremmede er forbudt", "Only physical violence against strangers is forbidden"),
            ("Ektefellen kan straffe den andre fritt", "A spouse may freely punish the other"),
        ],
        "exp": (
            "Vold i nære relasjoner er forbudt. Ingen har rett til å true eller slå partner eller barn.",
            "Domestic violence is forbidden. No one has the right to threaten or hit a partner or child.",
        ),
        "stems": [
            ("Hva gjelder for vold i familien?", "What applies to violence in the family?"),
            ("Hvilken påstand om vold i nære relasjoner er riktig?", "Which statement about domestic violence is correct?"),
            ("En person blir slått av partneren hjemme. Hva sier loven?", "A person is hit by their partner at home. What does the law say?"),
            ("Hvorfor kan ikke «det er en familiesak» unnskylde vold?", "Why can “it is a family matter” not excuse violence?"),
        ],
    },
    {
        "correct": ("Barnevernet kan gripe inn for å beskytte barn", "The Child Welfare Service can intervene to protect children"),
        "wrongs": [
            ("Barnevernet kan aldri gjøre noe uten foreldrenes samtykke", "The Child Welfare Service can never act without the parents' consent"),
            ("Barnevernet jobber bare med skoler, ikke familier", "The Child Welfare Service works only with schools, not families"),
            ("Barnevernet kan bare hjelpe voksne økonomisk", "The Child Welfare Service can only help adults financially"),
        ],
        "exp": (
            "Barnevernet skal sikre at barn får nødvendig hjelp og kan gripe inn når barn ikke er trygge.",
            "The Child Welfare Service shall ensure that children get necessary help and can intervene when children are not safe.",
        ),
        "stems": [
            ("Hva kan barnevernet gjøre når barn er i fare?", "What can the Child Welfare Service do when children are in danger?"),
            ("Hvilken påstand om barnevernet er riktig?", "Which statement about the Child Welfare Service is correct?"),
            ("Et barn utsettes for alvorlig omsorgssvikt. Hvem kan gripe inn?", "A child suffers serious neglect. Who can intervene?"),
            ("Hvorfor finnes barnevernet?", "Why does the Child Welfare Service exist?"),
        ],
    },
    {
        "correct": ("Husarbeid er i praksis ofte fortsatt skjevt fordelt", "Housework is in practice often still unevenly shared"),
        "wrongs": [
            ("Loven krever at bare kvinner gjør husarbeid", "The law requires that only women do housework"),
            ("Menn har forbud mot å gjøre husarbeid", "Men are forbidden from doing housework"),
            ("All husarbeid er avskaffet i Norge", "All housework has been abolished in Norway"),
        ],
        "exp": (
            "Likestilling er et mål, men undersøkelser viser at husarbeid i praksis ofte fortsatt er skjevt fordelt.",
            "Equality is a goal, but surveys show that housework in practice is often still unevenly shared.",
        ),
        "stems": [
            ("Hva er sant om husarbeid i mange norske hjem?", "What is true about housework in many Norwegian homes?"),
            ("Hvilken påstand om fordeling av husarbeid er riktig?", "Which statement about the sharing of housework is correct?"),
            ("Likestilling er et ideal. Hva viser praksis ofte om husarbeid?", "Equality is an ideal. What does practice often show about housework?"),
            ("Hvorfor sier man at likestilling i hjemmet ikke alltid er fullført?", "Why do people say that equality in the home is not always complete?"),
        ],
    },
    {
        "correct": ("Familien er privat, men loven setter rammer", "The family is private, but the law sets frames"),
        "wrongs": [
            ("Staten styrer alle detaljer i hvert hjem", "The state controls every detail in every home"),
            ("Loven gjelder aldri inne i familien", "The law never applies inside the family"),
            ("Bare religionen kan sette grenser for familien", "Only religion may set limits for the family"),
        ],
        "exp": (
            "Hvordan familien lever er i stor grad privat, men lover om blant annet vold, barn og ekteskap setter rammer.",
            "How the family lives is largely private, but laws on among other things violence, children and marriage set frames.",
        ),
        "stems": [
            ("Hvordan forholder loven seg til familielivet?", "How does the law relate to family life?"),
            ("Hvilken påstand om privatliv og familierett er riktig?", "Which statement about privacy and family law is correct?"),
            ("En familie vil styre sitt eget hjem. Hva gjelder likevel?", "A family wants to run its own home. What still applies?"),
            ("Hvorfor kan staten gripe inn i noen familiesaker?", "Why can the state intervene in some family matters?"),
        ],
    },
    {
        "correct": ("Ekteskap kan oppløses ved skilsmisse etter reglene i loven", "Marriage can be dissolved by divorce according to the rules in the law"),
        "wrongs": [
            ("Skilsmisse er forbudt i Norge", "Divorce is forbidden in Norway"),
            ("Bare mannen kan kreve skilsmisse", "Only the husband can demand divorce"),
            ("Skilsmisse er bare mulig hvis man har barn", "Divorce is only possible if one has children"),
        ],
        "exp": (
            "Ektefeller kan skilles etter norsk lov. Begge kan ta initiativ etter gjeldende regler.",
            "Spouses can divorce under Norwegian law. Either can take the initiative according to the applicable rules.",
        ),
        "stems": [
            ("Hva er sant om skilsmisse i Norge?", "What is true about divorce in Norway?"),
            ("Hvilken påstand om å oppløse ekteskap er riktig?", "Which statement about dissolving a marriage is correct?"),
            ("Et ektepar ønsker å gå fra hverandre. Hva er mulig?", "A married couple wants to separate. What is possible?"),
            ("Hvem kan etter loven ta initiativ til skilsmisse?", "Who can under the law take the initiative to divorce?"),
        ],
    },
    {
        "correct": ("Foreldreansvar handler om å ta avgjørelser for barnet", "Parental responsibility is about making decisions for the child"),
        "wrongs": [
            ("Foreldreansvar betyr bare å betale mat", "Parental responsibility means only paying for food"),
            ("Bare besteforeldre har foreldreansvar", "Only grandparents have parental responsibility"),
            ("Foreldreansvar opphører når barnet starter skolen", "Parental responsibility ends when the child starts school"),
        ],
        "exp": (
            "Foreldreansvar er retten og plikten til å ta viktige avgjørelser for barnet, i tråd med barnets beste.",
            "Parental responsibility is the right and duty to make important decisions for the child, in line with the child's best interests.",
        ),
        "stems": [
            ("Hva innebærer foreldreansvar?", "What does parental responsibility involve?"),
            ("Hvilken påstand om foreldreansvar er riktig?", "Which statement about parental responsibility is correct?"),
            ("Hvem tar vanlige store beslutninger om skole og helse for et lite barn?", "Who usually takes major decisions about school and health for a small child?"),
            ("Hvorfor er foreldreansvar mer enn økonomi?", "Why is parental responsibility more than finances?"),
        ],
    },
    {
        "correct": ("Barnets beste skal veie tungt i saker som gjelder barn", "The child's best interests shall weigh heavily in cases concerning children"),
        "wrongs": [
            ("Foreldrenes ære går alltid foran barnet", "The parents' honour always comes before the child"),
            ("Barnet har ingen vekt i loven", "The child has no weight in the law"),
            ("Bare farens syn teller", "Only the father's view counts"),
        ],
        "exp": (
            "I saker om barn skal barnets beste være et grunnleggende hensyn.",
            "In cases about children, the child's best interests shall be a fundamental consideration.",
        ),
        "stems": [
            ("Hva skal veie tungt når myndigheter avgjør barnsaker?", "What shall weigh heavily when authorities decide children's cases?"),
            ("Hvilken påstand om barnets beste er riktig?", "Which statement about the child's best interests is correct?"),
            ("Foreldre krangler om samvær. Hva skal være et grunnleggende hensyn?", "Parents quarrel about contact. What shall be a fundamental consideration?"),
            ("Hvorfor kan ikke voksnes ønsker alene avgjøre alt om barnet?", "Why can adults' wishes alone not decide everything about the child?"),
        ],
    },
    {
        "correct": ("Tvangsekteskap er forbudt", "Forced marriage is forbidden"),
        "wrongs": [
            ("Foreldre kan tvinge voksne barn til ekteskap", "Parents may force adult children into marriage"),
            ("Tvangsekteskap er tillatt av hensyn til slekten", "Forced marriage is allowed for the sake of the family"),
            ("Bare kvinner kan nekte et tvunget ekteskap", "Only women may refuse a forced marriage"),
        ],
        "exp": (
            "Alle har rett til å velge om og hvem de vil gifte seg med. Tvangsekteskap er forbudt.",
            "Everyone has the right to choose whether and whom to marry. Forced marriage is forbidden.",
        ),
        "stems": [
            ("Hva gjelder for tvangsekteskap i Norge?", "What applies to forced marriage in Norway?"),
            ("Hvilken påstand om å tvinge noen til ekteskap er riktig?", "Which statement about forcing someone into marriage is correct?"),
            ("Familien vil tvinge en 20-åring til å gifte seg. Hva sier loven?", "The family wants to force a 20-year-old to marry. What does the law say?"),
            ("Hvorfor kan ikke slekten bestemme ekteskap mot noens vilje?", "Why may relatives not decide a marriage against someone's will?"),
        ],
    },
    {
        "correct": ("Man har rett til å velge partner selv", "One has the right to choose one's own partner"),
        "wrongs": [
            ("Kommunen velger ektefelle", "The municipality chooses the spouse"),
            ("Bare far kan godkjenne partner", "Only the father can approve a partner"),
            ("Kjæreste er forbudt før 25 år", "A boyfriend or girlfriend is forbidden before age 25"),
        ],
        "exp": (
            "Voksne har rett til å velge om de vil ha partner, og hvem det skal være, innenfor loven.",
            "Adults have the right to choose whether to have a partner, and who that is, within the law.",
        ),
        "stems": [
            ("Hva gjelder for valg av kjæreste eller ektefelle?", "What applies to choosing a partner or spouse?"),
            ("Hvilken påstand om partnervalg er riktig?", "Which statement about choosing a partner is correct?"),
            ("En voksen vil gifte seg med noen familien misliker. Hva er utgangspunktet?", "An adult wants to marry someone the family dislikes. What is the starting point?"),
            ("Hvem bestemmer i utgangspunktet om du skal gifte deg?", "Who in principle decides whether you shall marry?"),
        ],
    },
    {
        "correct": ("Kvinner og menn har like rettigheter i ekteskapet", "Women and men have equal rights in marriage"),
        "wrongs": [
            ("Mannen er alltid familiens overhode etter loven", "The husband is always the head of the family by law"),
            ("Konen kan ikke eie eiendom", "The wife cannot own property"),
            ("Bare mannen kan inngå avtaler", "Only the husband can enter into contracts"),
        ],
        "exp": (
            "Ektefeller har like rettigheter. Ingen av dem er juridisk overordnet den andre.",
            "Spouses have equal rights. Neither is legally superior to the other.",
        ),
        "stems": [
            ("Hva gjelder for rettigheter mellom ektefeller?", "What applies to rights between spouses?"),
            ("Hvilken påstand om likestilling i ekteskapet er riktig?", "Which statement about equality in marriage is correct?"),
            ("Et nygift par spør hvem som «bestemmer» etter loven. Hva er svaret?", "A newly married couple asks who “decides” under the law. What is the answer?"),
            ("Hvorfor er ikke mannen automatisk familiens juridiske overhode?", "Why is the husband not automatically the family's legal head?"),
        ],
    },
    {
        "correct": ("Enslige forsørgere er en vanlig familiesituasjon", "Single parents are a common family situation"),
        "wrongs": [
            ("Det er forbudt å oppdra barn alene", "It is forbidden to raise children alone"),
            ("Bare gifte par kan ha foreldreansvar", "Only married couples can have parental responsibility"),
            ("Enslige forsørgere mister stemmerett", "Single parents lose the right to vote"),
        ],
        "exp": (
            "Mange barn bor med én forelder. Enslige forsørgere er en vanlig og lovlig familiesituasjon.",
            "Many children live with one parent. Single parents are a common and legal family situation.",
        ),
        "stems": [
            ("Hva er sant om familier med én forelder?", "What is true about families with one parent?"),
            ("Hvilken påstand om enslige forsørgere er riktig?", "Which statement about single parents is correct?"),
            ("Et barn bor bare med mor. Er dette utenfor norsk familiestruktur?", "A child lives only with the mother. Is this outside Norwegian family structure?"),
            ("Hvorfor er det vanlig å møte barn som bor med én forelder?", "Why is it common to meet children who live with one parent?"),
        ],
    },
    {
        "correct": ("Barnebidrag kan være aktuelt; detaljer får du hos NAV", "Child maintenance may apply; details are available from NAV"),
        "wrongs": [
            ("Den som ikke bor med barnet har aldri økonomiske plikter", "The parent who does not live with the child never has financial duties"),
            ("Barnebidrag fastsettes bare av naboene", "Child maintenance is set only by the neighbours"),
            ("NAV har ingenting med bidrag å gjøre", "NAV has nothing to do with maintenance"),
        ],
        "exp": (
            "Foreldre har et økonomisk ansvar for barn. Om bidrag og satser: se NAV, fordi beløp og regler kan endres.",
            "Parents have a financial responsibility for children. For maintenance and rates: see NAV, because amounts and rules can change.",
        ),
        "stems": [
            ("Hva er sant om økonomisk ansvar for barn etter samlivsbrudd?", "What is true about financial responsibility for children after a break-up?"),
            ("Hvilken påstand om barnebidrag er riktig?", "Which statement about child maintenance is correct?"),
            ("Foreldrene bor fra hverandre. Hvor kan de sjekke regler om bidrag?", "The parents live apart. Where can they check rules on maintenance?"),
            ("Hvem har et økonomisk ansvar for barnet?", "Who has a financial responsibility for the child?"),
        ],
    },
    {
        "correct": ("Vold mot barn er forbudt, også «oppdragelse med slag»", "Violence against children is forbidden, including “upbringing with hitting”"),
        "wrongs": [
            ("Foreldre kan slå barn som del av oppdragelsen", "Parents may hit children as part of upbringing"),
            ("Bare skader som synes er forbudt", "Only injuries that show are forbidden"),
            ("Lærere kan fysisk straffe elever", "Teachers may physically punish pupils"),
        ],
        "exp": (
            "Det er forbudt å bruke vold mot barn, også i oppdragelsen. Barn skal beskyttes.",
            "It is forbidden to use violence against children, including in upbringing. Children shall be protected.",
        ),
        "stems": [
            ("Hva gjelder for fysisk avstraffelse av barn?", "What applies to physical punishment of children?"),
            ("Hvilken påstand om vold mot barn er riktig?", "Which statement about violence against children is correct?"),
            ("En voksen vil «lære barnet» med slag. Hva sier loven?", "An adult wants to “teach the child” by hitting. What does the law say?"),
            ("Hvorfor er det forbudt å slå barn i oppdragelsen?", "Why is it forbidden to hit children in upbringing?"),
        ],
    },
    {
        "correct": ("Både mor og far kan ha rett til permisjon; sjekk NAV", "Both mother and father may have a right to leave; check NAV"),
        "wrongs": [
            ("Bare mødre kan noen gang få permisjon", "Only mothers can ever get leave"),
            ("Fedre har forbud mot å være hjemme med spedbarn", "Fathers are forbidden from staying home with infants"),
            ("Permisjon er bare for statsansatte", "Leave is only for state employees"),
        ],
        "exp": (
            "Foreldrepermisjon er ikke bare for én av foreldrene. Hvordan ukene fordeles, og beløp, må sjekkes hos NAV.",
            "Parental leave is not only for one of the parents. How weeks are shared, and amounts, must be checked with NAV.",
        ),
        "stems": [
            ("Hvem kan i utgangspunktet være aktuelle for foreldrepermisjon?", "Who can in principle be eligible for parental leave?"),
            ("Hvilken påstand om fedre og permisjon er riktig?", "Which statement about fathers and leave is correct?"),
            ("En far vil være hjemme med spedbarnet en periode. Hva er utgangspunktet?", "A father wants to stay home with the infant for a period. What is the starting point?"),
            ("Hvor sjekker man hvordan permisjon kan fordeles mellom foreldre?", "Where does one check how leave can be shared between parents?"),
        ],
    },
    {
        "correct": ("Kjønnslemlestelse og annen alvorlig skade av jenter er forbudt", "Female genital mutilation and other serious harm to girls is forbidden"),
        "wrongs": [
            ("Familien kan selv velge slike inngrep fritt", "The family may freely choose such procedures"),
            ("Det er tillatt hvis det skjer i utlandet", "It is allowed if it happens abroad"),
            ("Bare gutter er beskyttet mot skade", "Only boys are protected against harm"),
        ],
        "exp": (
            "Alvorlige overgrep mot barn, inkludert kjønnslemlestelse av jenter, er forbudt. Barn har rett til beskyttelse.",
            "Serious abuse of children, including female genital mutilation, is forbidden. Children have a right to protection.",
        ),
        "stems": [
            ("Hva gjelder for kjønnslemlestelse av jenter?", "What applies to female genital mutilation of girls?"),
            ("Hvilken påstand om beskyttelse av jenter mot alvorlig skade er riktig?", "Which statement about protecting girls from serious harm is correct?"),
            ("Noen planlegger et skadelig inngrep mot en jente. Hva sier norsk lov?", "Someone plans a harmful procedure against a girl. What does Norwegian law say?"),
            ("Hvorfor kan ikke tradisjon overstyre barns rett til kroppslig integritet?", "Why can tradition not override children's right to bodily integrity?"),
        ],
    },
]
