"""25 exam-stable facts × 4 stems = 100 questions for personal-finances."""

FACTS = [
    {
        "correct": ("Et budsjett sammenligner inntekter og utgifter", "A budget compares income and expenses"),
        "wrongs": [
            ("Et budsjett er bare skattetrykket", "A budget is only the tax burden"),
            ("Et budsjett er bare bankens hemmelige kode", "A budget is only the bank's secret code"),
            ("Et budsjett er en avtale om å aldri spare", "A budget is an agreement never to save"),
        ],
        "exp": (
            "Et personlig budsjett er en oversikt som viser om inntektene dekker utgiftene.",
            "A personal budget is an overview that shows whether income covers expenses.",
        ),
        "stems": [
            ("Hva gjør et personlig budsjett?", "What does a personal budget do?"),
            ("Hvilken påstand om budsjett er riktig?", "Which statement about a budget is correct?"),
            ("Du vil unngå at pengene tar slutt midt i måneden. Hva hjelper mest?", "You want to avoid running out of money mid-month. What helps most?"),
            ("Hvorfor lage en oversikt over inntekter og utgifter?", "Why make an overview of income and expenses?"),
        ],
    },
    {
        "correct": ("Du skal kunne betale tilbake lånet", "You must be able to repay the loan"),
        "wrongs": [
            ("Lån trenger aldri å betales tilbake", "Loans never need to be repaid"),
            ("Banken betaler alltid lånet for deg", "The bank always pays the loan for you"),
            ("Bare renter betales, aldri selve lånet", "Only interest is paid, never the loan itself"),
        ],
        "exp": (
            "Et lån er penger du skylder. Du må kunne betale tilbake både avdrag og renter.",
            "A loan is money you owe. You must be able to repay both instalments and interest.",
        ),
        "stems": [
            ("Hva er et grunnleggende krav når du tar opp lån?", "What is a basic requirement when you take out a loan?"),
            ("Hvilken påstand om lån er riktig?", "Which statement about loans is correct?"),
            ("En butikk tilbyr deg å kjøpe på avbetaling. Hva må du vurdere først?", "A shop offers you to buy on instalments. What must you consider first?"),
            ("Hvorfor skal man ikke ta opp mer lån enn økonomien tåler?", "Why should you not borrow more than your finances can handle?"),
        ],
    },
    {
        "correct": ("Renter og avdrag koster penger i tillegg til beløpet du lånte", "Interest and instalments cost money in addition to the amount you borrowed"),
        "wrongs": [
            ("Lån er alltid gratis gaver", "Loans are always free gifts"),
            ("Bare avdrag koster, renter er alltid null", "Only instalments cost; interest is always zero"),
            ("Renter betales av NAV automatisk for alle", "Interest is paid automatically by NAV for everyone"),
        ],
        "exp": (
            "Når du låner, betaler du vanligvis renter, og du betaler inn lånet med avdrag. Begge deler koster.",
            "When you borrow, you usually pay interest, and you repay the loan with instalments. Both cost money.",
        ),
        "stems": [
            ("Hva koster et vanlig lån utover selve lånebeløpet?", "What does a typical loan cost beyond the loan amount itself?"),
            ("Hvilken påstand om renter og avdrag er riktig?", "Which statement about interest and instalments is correct?"),
            ("Du har lånt penger i banken. Hva må du vanligvis betale hver måned?", "You have borrowed money from the bank. What must you usually pay each month?"),
            ("Hvorfor er et lån dyrere enn beløpet du får utbetalt?", "Why is a loan more expensive than the amount you receive?"),
        ],
    },
    {
        "correct": ("Skatt finansierer fellesgoder som helse, skole og veier", "Tax funds public goods such as health, school and roads"),
        "wrongs": [
            ("Skatt går bare til private feriereiser for politikere", "Tax only goes to private holiday trips for politicians"),
            ("Skatt er en bot for å ha bankkonto", "Tax is a fine for having a bank account"),
            ("Skatt brukes bare til å kjøpe aksjer til hver innbygger", "Tax is used only to buy shares for each resident"),
        ],
        "exp": (
            "Skatt og avgifter er en viktig inntekt for det offentlige og finansierer felles tjenester.",
            "Taxes and duties are an important public income and fund shared services.",
        ),
        "stems": [
            ("Hva brukes skatt blant annet til i Norge?", "What is tax used for in Norway, among other things?"),
            ("Hvilken påstand om skatt og fellesgoder er riktig?", "Which statement about tax and public goods is correct?"),
            ("Du får lønn og trekkes skatt. Hva er et hovedformål med dette?", "You receive wages and tax is deducted. What is a main purpose of this?"),
            ("Hvorfor er skatt viktig for velferdstjenester?", "Why is tax important for welfare services?"),
        ],
    },
    {
        "correct": ("Ytelser som barnetrygd har vilkår; sjekk gjeldende regler hos NAV", "Benefits such as child benefit have conditions; check current rules at NAV"),
        "wrongs": [
            ("Alle ytelser utbetales uten søknad og uten vilkår", "All benefits are paid without application and without conditions"),
            ("NAV har aldri informasjon om stønader", "NAV never has information about benefits"),
            ("Barnetrygd er bare for de som eier bolig", "Child benefit is only for those who own a home"),
        ],
        "exp": (
            "Offentlige stønader har regler og vilkår som kan endres. NAV gir informasjon om hva som gjelder for deg.",
            "Public benefits have rules and conditions that can change. NAV provides information about what applies to you.",
        ),
        "stems": [
            ("Hva er viktig å vite om barnetrygd og andre stønader?", "What is important to know about child benefit and other benefits?"),
            ("Hvilken påstand om offentlige ytelser er riktig?", "Which statement about public benefits is correct?"),
            ("Du er usikker på om familien har rett til en stønad. Hva bør du gjøre?", "You are unsure whether the family is entitled to a benefit. What should you do?"),
            ("Hvorfor skal man ikke stole blindt på gamle beløp man husker om stønader?", "Why should you not blindly trust old amounts you remember about benefits?"),
        ],
    },
    {
        "correct": ("Husk prinsipper om økonomi, ikke utdaterte kronebeløp fra eksamen", "Remember principles about personal finance, not outdated krone amounts from the exam"),
        "wrongs": [
            ("Eksamen krever at du memorerer dagens gjennomsnittlige boliglån", "The exam requires you to memorise today's average mortgage"),
            ("Du må kunne alle historiske skattesatser utenat", "You must know all historical tax rates by heart"),
            ("Bare eksakte rentesatser fra i fjor er pensum", "Only exact interest rates from last year are on the syllabus"),
        ],
        "exp": (
            "Satser og beløp endres. På samfunnskunnskapsprøven er det prinsippene som teller, ikke midlertidige kroner.",
            "Rates and amounts change. On the civic exam, the principles matter, not temporary krone figures.",
        ),
        "stems": [
            ("Hva bør du huske om beløp og satser til samfunnskunnskapsprøven?", "What should you remember about amounts and rates for the civic exam?"),
            ("Hvilken påstand om kronebeløp på eksamen er riktig?", "Which statement about krone amounts on the exam is correct?"),
            ("En venn pugger fjorårets barnetrygdsats. Hva er et bedre råd?", "A friend is memorising last year's child-benefit rate. What is better advice?"),
            ("Hvorfor er prinsipper om lån og budsjett mer stabile enn enkeltbeløp?", "Why are principles about loans and budgets more stable than single amounts?"),
        ],
    },
    {
        "correct": ("Forbrukertilsynet fører tilsyn med forbrukerrettigheter i markedet", "The Consumer Authority supervises consumer rights in the market"),
        "wrongs": [
            ("Forbrukertilsynet godkjenner alle ekteskap", "The Consumer Authority approves all marriages"),
            ("Forbrukertilsynet erstatter politiet i straffesaker", "The Consumer Authority replaces the police in criminal cases"),
            ("Forbrukertilsynet fastsetter skatt for kommuner", "The Consumer Authority sets tax for municipalities"),
        ],
        "exp": (
            "Forbrukertilsynet arbeider for at næringsdrivende følger regler som skal beskytte forbrukere.",
            "The Consumer Authority works to ensure that businesses follow rules that protect consumers.",
        ),
        "stems": [
            ("Hva gjør Forbrukertilsynet?", "What does the Consumer Authority (Forbrukertilsynet) do?"),
            ("Hvilken påstand om Forbrukertilsynet er riktig?", "Which statement about the Consumer Authority is correct?"),
            ("Du opplever villedende reklame fra en nettbutikk. Hvilken etat er særlig relevant?", "You experience misleading advertising from an online shop. Which agency is especially relevant?"),
            ("Hvorfor finnes et tilsyn for forbrukerrettigheter?", "Why does a supervisor for consumer rights exist?"),
        ],
    },
    {
        "correct": ("En bankkonto brukes til å motta lønn og betale regninger", "A bank account is used to receive wages and pay bills"),
        "wrongs": [
            ("Bankkonto er bare tillatt for statsansatte", "A bank account is only allowed for state employees"),
            ("Bankkonto erstatter folkeregisteret", "A bank account replaces the population register"),
            ("Uten bankkonto kan du ikke ha rettigheter som menneske", "Without a bank account you cannot have rights as a human being"),
        ],
        "exp": (
            "I Norge går lønn, stønader og de fleste regninger via bankkonto.",
            "In Norway, wages, benefits and most bills go through a bank account.",
        ),
        "stems": [
            ("Hva brukes en vanlig bankkonto til?", "What is an ordinary bank account used for?"),
            ("Hvilken påstand om bankkonto er riktig?", "Which statement about a bank account is correct?"),
            ("Du får ny jobb. Hvor blir lønnen vanligvis satt inn?", "You get a new job. Where is the salary usually paid?"),
            ("Hvorfor er det praktisk å ha bankkonto i Norge?", "Why is it practical to have a bank account in Norway?"),
        ],
    },
    {
        "correct": ("Forsikring kan begrense det du taper ved skade, tyveri eller sykdom", "Insurance can limit what you lose in case of damage, theft or illness"),
        "wrongs": [
            ("Forsikring fjerner all risiko for always å måtte betale regninger", "Insurance removes all risk of ever having to pay bills"),
            ("Forsikring er forbudt for privatpersoner", "Insurance is forbidden for private individuals"),
            ("Forsikring erstatter alltid hele inntekten automatisk uten avtale", "Insurance always replaces all income automatically without a contract"),
        ],
        "exp": (
            "Forsikring er en avtale der du betaler en premie for å få hjelp hvis en avtalt hendelse inntreffer.",
            "Insurance is a contract where you pay a premium to get help if an agreed event occurs.",
        ),
        "stems": [
            ("Hva er poenget med forsikring på et overordnet nivå?", "What is the point of insurance at a high level?"),
            ("Hvilken påstand om forsikring er riktig?", "Which statement about insurance is correct?"),
            ("Boligen din kan bli skadet. Hva kan redusere det økonomiske tapet?", "Your home may be damaged. What can reduce the financial loss?"),
            ("Hvorfor tegner mange forsikring selv om de håper å slippe å bruke den?", "Why do many people take out insurance even if they hope never to use it?"),
        ],
    },
    {
        "correct": ("Ubetalte krav kan gå til inkasso og bli dyrere", "Unpaid claims can go to debt collection and become more expensive"),
        "wrongs": [
            ("Ubetalte regninger slettes alltid etter én uke", "Unpaid bills are always deleted after one week"),
            ("Inkasso er bare for statlige skattesaker", "Debt collection is only for state tax cases"),
            ("Du kan ignorere krav hvis du bytter adresse", "You can ignore claims if you change address"),
        ],
        "exp": (
            "Hvis du ikke betaler det du skylder, kan kravet sendes til inkasso. Da kan det komme gebyrer og renter i tillegg.",
            "If you do not pay what you owe, the claim can be sent to collection. Fees and interest may then be added.",
        ),
        "stems": [
            ("Hva kan skje hvis du ikke betaler en regning?", "What can happen if you do not pay a bill?"),
            ("Hvilken påstand om inkasso er riktig?", "Which statement about debt collection is correct?"),
            ("Du har glemt en mobilregning i flere måneder. Hva er en vanlig følge?", "You have forgotten a mobile bill for several months. What is a common consequence?"),
            ("Hvorfor bør krav betales eller avtales før de går til innkreving?", "Why should claims be paid or agreed before they go to collection?"),
        ],
    },
    {
        "correct": ("Sparing gir en buffer til uforutsette utgifter", "Saving provides a buffer for unexpected expenses"),
        "wrongs": [
            ("Sparing er forbudt hvis du har barn", "Saving is forbidden if you have children"),
            ("Bare banker har lov til å spare", "Only banks are allowed to save"),
            ("Sparing gjør at renter på lån forsvinner automatisk", "Saving makes loan interest disappear automatically"),
        ],
        "exp": (
            "Å legge til side noe når du kan, gjør det lettere å tåle uventede utgifter uten nye lån.",
            "Setting something aside when you can makes it easier to handle unexpected expenses without new loans.",
        ),
        "stems": [
            ("Hva er et viktig formål med sparing?", "What is an important purpose of saving?"),
            ("Hvilken påstand om sparing er riktig?", "Which statement about saving is correct?"),
            ("Vaskemaskinen ryker. Hva gjør det lettere å takle utgiften?", "The washing machine breaks. What makes the expense easier to handle?"),
            ("Hvorfor anbefales det å ha en økonomisk buffer?", "Why is a financial buffer recommended?"),
        ],
    },
    {
        "correct": ("Sammenlign pris og vilkår før du kjøper", "Compare price and terms before you buy"),
        "wrongs": [
            ("Første tilbud er alltid lovpålagt å være billigst", "The first offer is always legally required to be the cheapest"),
            ("Vilkår trenger du aldri å lese", "You never need to read the terms"),
            ("Det er forbudt å sammenligne butikker", "It is forbidden to compare shops"),
        ],
        "exp": (
            "Som forbruker kan du spare penger og unngå dårlige avtaler ved å sammenligne tilbud.",
            "As a consumer you can save money and avoid poor contracts by comparing offers.",
        ),
        "stems": [
            ("Hva bør du gjøre før du inngår et større kjøp?", "What should you do before making a larger purchase?"),
            ("Hvilken påstand om å sammenligne tilbud er riktig?", "Which statement about comparing offers is correct?"),
            ("To strømavtaler ser like ut. Hva er lurt?", "Two electricity contracts look similar. What is wise?"),
            ("Hvorfor sjekke vilkår, ikke bare prisen i reklamen?", "Why check the terms, not only the price in the advert?"),
        ],
    },
    {
        "correct": ("Les og forstå avtalen før du signerer", "Read and understand the contract before you sign"),
        "wrongs": [
            ("Signatur har ingen betydning i Norge", "A signature has no meaning in Norway"),
            ("Du må signere alt en selger legger frem, med en gang", "You must sign everything a seller presents, immediately"),
            ("Bare muntlige løfter gjelder, aldri skrift", "Only oral promises apply, never writing"),
        ],
        "exp": (
            "En underskrift eller digital signering kan binde deg. Du bør forstå hva du sier ja til.",
            "A signature or digital signing can bind you. You should understand what you are agreeing to.",
        ),
        "stems": [
            ("Hva bør du gjøre før du signerer en avtale?", "What should you do before signing a contract?"),
            ("Hvilken påstand om kontrakter er riktig?", "Which statement about contracts is correct?"),
            ("En selger presser deg til å skrive under samme kveld. Hva er fornuftig?", "A seller pressures you to sign the same evening. What is sensible?"),
            ("Hvorfor er det risikabelt å signere noe du ikke forstår?", "Why is it risky to sign something you do not understand?"),
        ],
    },
    {
        "correct": ("Kredittkort betyr at du låner penger som skal betales tilbake", "A credit card means you borrow money that must be repaid"),
        "wrongs": [
            ("Kredittkort er gratis penger fra staten", "A credit card is free money from the state"),
            ("Kredittkort kan aldri gi renter", "A credit card can never incur interest"),
            ("Kredittkort erstatter skattemeldingen", "A credit card replaces the tax return"),
        ],
        "exp": (
            "Når du betaler med kreditt, skylder du beløpet. Betaler du ikke i tide, kan det bli renter og gebyrer.",
            "When you pay with credit, you owe the amount. If you do not pay on time, interest and fees may apply.",
        ),
        "stems": [
            ("Hva innebærer det å bruke kredittkort?", "What does it mean to use a credit card?"),
            ("Hvilken påstand om kreditt er riktig?", "Which statement about credit is correct?"),
            ("Du handler med kredittkort og utsetter betalingen. Hva skylder du da?", "You shop with a credit card and postpone payment. What do you then owe?"),
            ("Hvorfor er kreditt ikke det samme som egne oppsparte penger?", "Why is credit not the same as your own saved money?"),
        ],
    },
    {
        "correct": ("Regninger bør betales i tide for å unngå gebyrer og inkasso", "Bills should be paid on time to avoid fees and collection"),
        "wrongs": [
            ("Det er lurt å vente til kravet er tre år gammelt", "It is wise to wait until the claim is three years old"),
            ("Forfalt gjeld gir alltid premie fra banken", "Overdue debt always gives a bonus from the bank"),
            ("Bare husleie må betales, andre regninger er frivillige", "Only rent must be paid; other bills are optional"),
        ],
        "exp": (
            "Forfalte krav kan gi purregebyr, renter og i verste fall inkasso.",
            "Overdue claims can lead to reminder fees, interest and, in the worst case, collection.",
        ),
        "stems": [
            ("Hvorfor bør regninger betales innen fristen?", "Why should bills be paid by the due date?"),
            ("Hvilken påstand om å betale i tide er riktig?", "Which statement about paying on time is correct?"),
            ("Du har flere forfall samme uke. Hva er et godt prinsipp?", "You have several due dates the same week. What is a good principle?"),
            ("Hva kan du unngå ved å betale husleie og strøm i tide?", "What can you avoid by paying rent and electricity on time?"),
        ],
    },
    {
        "correct": ("PIN-kode og BankID skal holdes hemmelige", "PIN codes and BankID must be kept secret"),
        "wrongs": [
            ("Du bør dele BankID med naboen for sikkerhets skyld", "You should share BankID with the neighbour for safety"),
            ("Banken ber deg alltid oppgi PIN på e-post", "The bank always asks you to send your PIN by e-mail"),
            ("PIN kan trygt skrives på kortet", "The PIN can safely be written on the card"),
        ],
        "exp": (
            "Den som har BankID eller PIN, kan misbruke kontoen din. Del dem ikke, og la deg ikke lure av svindel.",
            "Anyone who has your BankID or PIN can misuse your account. Do not share them, and do not be fooled by scams.",
        ),
        "stems": [
            ("Hvordan skal du behandle PIN og BankID?", "How should you handle PIN codes and BankID?"),
            ("Hvilken påstand om BankID-sikkerhet er riktig?", "Which statement about BankID security is correct?"),
            ("Noen ringer og sier de er banken og trenger koden din. Hva gjør du?", "Someone calls, claims to be the bank and needs your code. What do you do?"),
            ("Hvorfor skal du ikke gi bort innloggingskoder?", "Why should you not give away login codes?"),
        ],
    },
    {
        "correct": ("Typiske faste utgifter kan være husleie, mat og strøm", "Typical regular expenses can be rent, food and electricity"),
        "wrongs": [
            ("Privatpersoner har aldri faste utgifter", "Private individuals never have regular expenses"),
            ("Bare feriereiser teller som utgift i et budsjett", "Only holiday trips count as an expense in a budget"),
            ("Mat er alltid gratis fra kommunen", "Food is always free from the municipality"),
        ],
        "exp": (
            "Et budsjett må ta med løpende utgifter som bolig, mat og energi, ikke bare uvanlige kjøp.",
            "A budget must include ongoing costs such as housing, food and energy, not only unusual purchases.",
        ),
        "stems": [
            ("Hva er eksempler på vanlige faste utgifter?", "What are examples of common regular expenses?"),
            ("Hvilken påstand om husholdningsutgifter er riktig?", "Which statement about household expenses is correct?"),
            ("Du lager budsjett for første gang. Hva bør du huske å ta med?", "You make a budget for the first time. What should you remember to include?"),
            ("Hvorfor kan strøm og husleie velte et budsjett hvis de glemmes?", "Why can electricity and rent wreck a budget if they are forgotten?"),
        ],
    },
    {
        "correct": ("Reklame viser ikke alltid hele sannheten om pris og vilkår", "Advertising does not always show the whole truth about price and terms"),
        "wrongs": [
            ("All reklame er lovpålagt å være en juridisk kontrakt", "All advertising is legally required to be a legal contract"),
            ("Det er forbudt å tvile på reklame", "It is forbidden to doubt advertising"),
            ("Tilbud i reklame kan aldri ha skjulte tillegg", "Offers in advertising can never have hidden extras"),
        ],
        "exp": (
            "Markedsføring kan fremheve det positive. Sjekk totalpris, bindingstid og vilkår før du kjøper.",
            "Marketing can highlight the positives. Check the total price, commitment period and terms before you buy.",
        ),
        "stems": [
            ("Hva bør du huske om reklame og tilbud?", "What should you remember about advertising and offers?"),
            ("Hvilken påstand om markedsføring er riktig?", "Which statement about marketing is correct?"),
            ("En annonse sier «gratis mobil». Hva bør du sjekke?", "An advert says “free mobile phone”. What should you check?"),
            ("Hvorfor kan et «billig» tilbud bli dyrt?", "Why can a “cheap” offer become expensive?"),
        ],
    },
    {
        "correct": ("Du kan klage hvis en vare eller tjeneste er i strid med forbrukerreglene", "You can complain if a good or service breaches consumer rules"),
        "wrongs": [
            ("Klage er forbudt etter kjøp i Norge", "Complaints are forbidden after a purchase in Norway"),
            ("Bare bedriften kan klage på kunden, aldri omvendt", "Only the business can complain about the customer, never the other way around"),
            ("Forbrukervern gjelder bare biler over en visst alder", "Consumer protection applies only to cars over a certain age"),
        ],
        "exp": (
            "Forbrukere har rettigheter ved feil, forsinkelse og urimelige avtaler. Du kan klage til selgeren og søke veiledning.",
            "Consumers have rights in case of defects, delay and unfair contracts. You can complain to the seller and seek guidance.",
        ),
        "stems": [
            ("Hva kan du gjøre hvis en vare er mangelfull?", "What can you do if a product is defective?"),
            ("Hvilken påstand om forbrukerklage er riktig?", "Which statement about consumer complaints is correct?"),
            ("Nettbutikken leverer noe helt annet enn avtalt. Hva er et riktig prinsipp?", "The online shop delivers something completely different from what was agreed. What is a correct principle?"),
            ("Hvorfor finnes forbrukerrettigheter ved kjøp?", "Why do consumer rights exist for purchases?"),
        ],
    },
    {
        "correct": ("Ta ikke opp lån du ikke forstår vilkårene for", "Do not take out a loan whose terms you do not understand"),
        "wrongs": [
            ("Uforståelige lån er de tryggeste", "Incomprehensible loans are the safest"),
            ("Banken har plikt til å skjule vilkårene", "The bank has a duty to hide the terms"),
            ("Jo mindre du forstår, jo mer bør du låne", "The less you understand, the more you should borrow"),
        ],
        "exp": (
            "Du skal kjenne kostnad, binding og hva som skjer hvis du ikke kan betale, før du sier ja til lån.",
            "You should know the cost, commitment and what happens if you cannot pay, before you agree to a loan.",
        ),
        "stems": [
            ("Hva bør du unngå når vilkårene for et lån er uklare?", "What should you avoid when the terms of a loan are unclear?"),
            ("Hvilken påstand om å forstå lån er riktig?", "Which statement about understanding loans is correct?"),
            ("Et sms-lån har vilkår du ikke skjønner. Hva bør du gjøre?", "An SMS loan has terms you do not understand. What should you do?"),
            ("Hvorfor spørre banken om total kostnad før du signerer?", "Why ask the bank about the total cost before you sign?"),
        ],
    },
    {
        "correct": ("Inntekter kan være lønn, noen stønader og annen lovlig inntjening", "Income can be wages, some benefits and other lawful earnings"),
        "wrongs": [
            ("Inntekter er bare arv fra utlandet", "Income is only inheritance from abroad"),
            ("Lønn teller aldri som inntekt i et budsjett", "Wages never count as income in a budget"),
            ("Bare kontanter under madrassen er inntekt", "Only cash under the mattress is income"),
        ],
        "exp": (
            "I et budsjett tar du med det du faktisk får inn, for eksempel lønn og ytelser du har rett til.",
            "In a budget you include what you actually receive, for example wages and benefits you are entitled to.",
        ),
        "stems": [
            ("Hva kan inngå som inntekt i et personlig budsjett?", "What can count as income in a personal budget?"),
            ("Hvilken påstand om inntekt er riktig?", "Which statement about income is correct?"),
            ("Du har både deltidsjobb og en stønad. Hvordan behandles dette i budsjettet?", "You have both a part-time job and a benefit. How is this treated in the budget?"),
            ("Hvorfor må inntektssiden være realistisk?", "Why must the income side be realistic?"),
        ],
    },
    {
        "correct": ("I en husstand bør dere snakke sammen om felles utgifter", "In a household you should talk together about shared expenses"),
        "wrongs": [
            ("Bare én voksen får lov til å vite om økonomien", "Only one adult is allowed to know about the finances"),
            ("Det er ulovlig å diskutere husleie med samboeren", "It is illegal to discuss rent with your partner"),
            ("Barn skal alltid signere alle lån i husstanden", "Children must always sign all loans in the household"),
        ],
        "exp": (
            "Felles økonomi fungerer bedre når voksne er enige om hvem som betaler hva, uten hemmelighold som skaper gjeld.",
            "Shared finances work better when adults agree on who pays what, without secrecy that creates debt.",
        ),
        "stems": [
            ("Hva er lurt i en husstand med felles utgifter?", "What is wise in a household with shared expenses?"),
            ("Hvilken påstand om felles økonomi er riktig?", "Which statement about shared finances is correct?"),
            ("To voksne bor sammen og betaler husleie. Hva bør de gjøre?", "Two adults live together and pay rent. What should they do?"),
            ("Hvorfor kan hemmelighold om gjeld ramme hele familien?", "Why can secrecy about debt affect the whole family?"),
        ],
    },
    {
        "correct": ("Forbrukerrådet gir veiledning til forbrukere", "The Consumer Council provides guidance to consumers"),
        "wrongs": [
            ("Forbrukerrådet idømmer fengselsstraff", "The Consumer Council imposes prison sentences"),
            ("Forbrukerrådet skriver grunnloven", "The Consumer Council writes the Constitution"),
            ("Forbrukerrådet godkjenner alle ekteskap", "The Consumer Council approves all marriages"),
        ],
        "exp": (
            "Forbrukerrådet er en interesseorganisasjon som veileder forbrukere og arbeider for deres rettigheter.",
            "The Consumer Council is an interest organisation that guides consumers and works for their rights.",
        ),
        "stems": [
            ("Hva gjør Forbrukerrådet?", "What does the Consumer Council (Forbrukerrådet) do?"),
            ("Hvilken påstand om Forbrukerrådet er riktig?", "Which statement about the Consumer Council is correct?"),
            ("Du trenger nøytral råd om et mobilabonnement. Hvem kan veilede forbrukere?", "You need neutral advice about a mobile subscription. Who can guide consumers?"),
            ("Hvorfor er Forbrukerrådet relevant når du er usikker på et kjøp?", "Why is the Consumer Council relevant when you are unsure about a purchase?"),
        ],
    },
    {
        "correct": ("Jo lenger du utsetter betaling av gjeld, desto mer kan renter og gebyrer vokse", "The longer you postpone paying debt, the more interest and fees can grow"),
        "wrongs": [
            ("Gjeld blir alltid billigere jo lenger du venter", "Debt always becomes cheaper the longer you wait"),
            ("Renter stopper når du flytter til en annen kommune", "Interest stops when you move to another municipality"),
            ("Gebyrer kan bare kreves av utenlandske selskaper", "Fees can only be charged by foreign companies"),
        ],
        "exp": (
            "Renter og gebyrer kan øke det du skylder over tid. Derfor lønner det seg å ta tak i gjelden tidlig.",
            "Interest and fees can increase what you owe over time. That is why it pays to deal with debt early.",
        ),
        "stems": [
            ("Hva kan skje hvis du utsetter å betale gjeld?", "What can happen if you postpone paying debt?"),
            ("Hvilken påstand om renter over tid er riktig?", "Which statement about interest over time is correct?"),
            ("Du har kredittkortgjeld du bare betaler minimum på. Hva er risikoen?", "You have credit-card debt and only pay the minimum. What is the risk?"),
            ("Hvorfor kan «å vente og se» gjøre et lån dyrere?", "Why can “wait and see” make a loan more expensive?"),
        ],
    },
    {
        "correct": ("Ved økonomiske problemer kan du søke råd hos NAV, kommunen eller gjeldsrådgiver", "If you have money problems you can seek advice from NAV, the municipality or a debt counsellor"),
        "wrongs": [
            ("Det er forbudt å be om hjelp med gjeld", "It is forbidden to ask for help with debt"),
            ("Bare de uten barn kan få økonomisk rådgivning", "Only those without children can get financial advice"),
            ("Politiet er eneste instans som lager budsjett for deg", "The police are the only body that makes a budget for you"),
        ],
        "exp": (
            "Du er ikke alene med betalingsproblemer. NAV og kommunen kan veilede, og det finnes gjeldsrådgivning.",
            "You are not alone with payment problems. NAV and the municipality can guide you, and debt counselling exists.",
        ),
        "stems": [
            ("Hvor kan du søke hjelp ved alvorlige betalingsproblemer?", "Where can you seek help with serious payment problems?"),
            ("Hvilken påstand om økonomisk rådgivning er riktig?", "Which statement about financial advice is correct?"),
            ("Inkassokravene hoper seg opp. Hva er et fornuftig steg?", "Collection claims are piling up. What is a sensible step?"),
            ("Hvorfor kontakte hjelpeinstanser tidlig når gjelden vokser?", "Why contact support services early when debt is growing?"),
        ],
    },
]
