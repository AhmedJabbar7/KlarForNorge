# Topic sources and accuracy notes

Original KlarForNorge lessons follow the **public 13-lesson outline** from the 2021 curriculum *Social studies for adult immigrants*. Wording is original. [samfunnskunnskap.no](https://samfunnskunnskap.no/en/) is linked as **further reading only**, not as a source we copy from.

Last content verification date in JSON: **2026-09-06**.

Question bank: **100 items per topic** (1,300 total), compiled from `scripts/question_bank/` with `npm run build:questions`. Items reuse exam-stable facts with four stem variants each. Do not add kroner amounts, tax tables, or other excluded figures.

## Shared allowlist

- Curriculum regulation: https://lovdata.no/dokument/SF/forskrift/2021-06-20-2054
- Official course hub (further reading): https://samfunnskunnskap.no/en/

## Per-topic sources and exclusions

### `school-education`
- Further reading: https://samfunnskunnskap.no/en/school-and-education.html
- Sources: Lovdata curriculum; Opplæringsloven (2023); udir.no; lanekassen.no
- **Excluded:** Exact semester fee amounts; private school share percentages that may change; application deadlines that vary by year.

### `working-life`
- Further reading: https://samfunnskunnskap.no/en/working-life.html
- Sources: Arbeidsmiljøloven; nav.no; skatteetaten.no; curriculum
- **Excluded:** Kroner amounts for sick pay/unemployment; tax percentage tables; current unemployment rate.

### `critical-thinking`
- Further reading: https://samfunnskunnskap.no/en/critical-thinking-and-digital-judgement.html
- Sources: digdir.no; datatilsynet.no; politiet.no; curriculum
- **Excluded:** Product-specific BankID how-tos; named scam campaigns that go stale quickly.

### `new-in-norway`
- Further reading: https://samfunnskunnskap.no/en/new-in-norway.html
- Sources: imdi.no; udi.no; Folkeregisteret (Skatteetaten); curriculum
- **Excluded:** Personal case advice; current introduction programme hour counts; residence-permit fee amounts.

### `families`
- Further reading: https://samfunnskunnskap.no/en/families.html
- Sources: Barneloven; likestillings- og diskrimineringsloven; barneombudet.no; curriculum
- **Excluded:** Parental leave week quotas and kroner rates (change often — point to NAV).

### `leisure`
- Further reading: https://samfunnskunnskap.no/en/leisure-activities.html
- Sources: Miljødirektoratet (allemannsretten); stortinget.no; frivillighetnorge.no; curriculum
- **Excluded:** Local membership fees; detailed camping distance rules beyond the high-level duty of care.

### `health`
- Further reading: https://samfunnskunnskap.no/en/health.html
- Sources: helsenorge.no; helsedirektoratet.no; emergency numbers via politiet.no; curriculum
- **Excluded:** Egenandel kroner amounts and frikort thresholds (tell readers to check helsenorge.no).

### `personal-finances`
- Further reading: https://samfunnskunnskap.no/en/personal-finances.html
- Sources: skatteetaten.no; forbrukertilsynet.no; nav.no; curriculum
- **Excluded:** Child benefit kroner; tax rates; average mortgage sizes; interest rates.

### `free-independent-life`
- Further reading: https://samfunnskunnskap.no/en/the-right-to-a-free-and-independent-life.html
- Sources: Straffeloven; bufdir.no; politiet.no; curriculum
- **Excluded:** Named helpline numbers that may change (direct users to police/crisis services generally); case-specific legal advice.

### `this-is-norway`
- Further reading: https://samfunnskunnskap.no/en/this-is-norway.html
- Sources: ssb.no; norge.no; sprakradet.no; curriculum
- **Excluded:** Exact population totals; current number of municipalities/counties after reforms; sitting prime minister.

### `history`
- Further reading: https://samfunnskunnskap.no/en/history.html
- Sources: stortinget.no; regjeringen.no; defence museums; curriculum
- **Excluded:** Detailed battle narratives; contested historiographical debates beyond exam-stable facts (1814, 1905, 1940–45, 1913 suffrage, 22 July 2011).

### `human-rights-democracy`
- Further reading: https://samfunnskunnskap.no/en/human-rights-and-democracy.html
- Sources: Grunnloven; stortinget.no; valg.no; likestillings- og diskrimineringsloven; curriculum
- **Excluded:** Party politics of the day; exact local voting residency-day rules beyond “separate rules exist.”

### `sustainability`
- Further reading: https://samfunnskunnskap.no/en/sustainability.html
- Sources: miljødirektoratet.no; fn.no bærekraftsmål; regjeringen.no; curriculum
- **Excluded:** Specific national emissions targets with years/percentages that are renegotiated; oil production volume figures.

## Accuracy rules used while writing

1. Prefer stable civic/legal structure over statistics.
2. If a number changes yearly, omit it and point to the official site.
3. Write Norwegian first; English is a translation of the same claims.
4. Do not scrape or paraphrase samfunnskunnskap.no chapter text.
