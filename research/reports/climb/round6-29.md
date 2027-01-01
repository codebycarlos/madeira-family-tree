# Round 6, share 29 (31 December 2026)

Every 32nd person with an unknown parent, from index 28, sorted by id (339 such pages, ten people).

**Result: no new parent links.** No scans were read.

## Searches

- `research/records.db`, title searches for Vieira da Costa, João Vieira, Pimenta, Gonçalves Teixeira, Jardim with Teixeira, Pascoal Vaz, Maria Correia, Isabel Gomes, Maria André and Antónia Francisca.
- Archive API, `/api/descriptions/search`, `filter.*.ContainsAllWords`, one request every 2.6 s. Baptisms and entries from 1760 on were left out of the listing. For most queries only the lines carrying the target surnames were looked at.

| Words | Hits | Seen |
|---|---|---|
| Francisco Pimenta Ferreira | 24 | No entry seen for Manuel Francisco Pimenta. Not all descriptions read |
| Manuel Francisco Maria Ferreira Martinho | 86 | Nothing with "Pimenta" |
| Vieira Costa Canhas | 70 | Nothing seen on João Vieira da Costa's parents |
| Teixeira Jardim Canhas | 6 | Nothing seen |
| Domingos Gonçalves Teixeira | 137 | Marriages of later namesakes with other wives ([98945](https://arquivo-abm.madeira.gov.pt/descriptions/98945) 1693, [169653](https://arquivo-abm.madeira.gov.pt/descriptions/169653) 1704, [169734](https://arquivo-abm.madeira.gov.pt/descriptions/169734) 1713) |
| Pascoal Vaz Correia | 1 | Nothing new |
| Pedro Martins Patinha | 2 | The known chapel [2762035](https://arquivo-abm.madeira.gov.pt/descriptions/2762035) |
| Baltasar Fernandes Maria André | 0 | |
| Azeredo Afonso Beatriz | 1 | Nothing new |
| António Francisco Antónia Francisca Calheta | 426 (first 200) | Nothing seen |

A first run used `/api/descriptions` without `/search`. It ignores the filter and returns ten unrelated entries, so do not use it.

Web search for Afonso de Azeredo with Beatriz de Azeredo: nothing seen in the summary that ties to them. The linked pages were not opened.

## João Vieira da Costa: the chain as it stands (not new)

Kept at Possible, as in `ruled-out/not-established.md`. The chain is 1687 [170436](https://arquivo-abm.madeira.gov.pt/descriptions/170436) (son of Baltasar Vieira and Inês Rodrigues, marries Maria da Silva), then 1696 [169552](https://arquivo-abm.madeira.gov.pt/descriptions/169552) (widower of Maria da Silva, marries Isabel Rodrigues), then 1713 (widower of Isabel Rodrigues). The 1696 scan was already read and names no parents for him.

Untried: the burial of Isabel Rodrigues between 1696 and 1713, and of Maria da Silva between 1687 and 1696. These could test the chain but would not name his parents.

## Where each person stands

| Person | Note |
|---|---|
| antonia-francisca-parent-m1647 | No source found |
| beatriz-de-azeredo-parent-m1604 (mother) | Unknown. Father stays Possible |
| domingos-goncalves-teixeira-parent-m1642 | No marriage found |
| gomes-parent-m1614 | No parents. Dead by 1600 |
| isabel-gomes-parent-m1620 | No marriage found |
| joao-vieira-da-costa-m1713 | Possible chain above |
| manuel-francisco-pimenta-parent-m1703 | No marriage found. The São Martinho registers have not been paged |
| maria-andre-parent-m1612 | No source found |
| maria-goncalves-parent-m1642 | No new angle |
| pascoal-vaz-parent-m1609 | No parents |
