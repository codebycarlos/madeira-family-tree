# Luisana, search 13: Machico parish books online and how to search them

Searched 1 January 2027 in the Madeira archive (ABM) catalogue. Record pages are at `https://arquivo-abm.madeira.gov.pt/descriptions/ID`. No scans were read.

## Answer

Five parishes in the Machico council have books online, from 1569 at the earliest to 1911. Almost every baptism, marriage and death book has scans, but only some have a name index. Unindexed books have to be read page by page.

| Parish | Fonds | Record | Years |
|---|---|---|---|
| Água de Pena | PMCH01 | [815](https://arquivo-abm.madeira.gov.pt/descriptions/815) | 1569-1911 |
| Caniçal | PMCH02 | [813](https://arquivo-abm.madeira.gov.pt/descriptions/813) | 1590-1911 |
| Machico | PMCH03 | [47509](https://arquivo-abm.madeira.gov.pt/descriptions/47509) | 1622-1911 |
| Porto da Cruz | PMCH04 | [827](https://arquivo-abm.madeira.gov.pt/descriptions/827) | 1577-1911 |
| Santo António da Serra | PMCH05 | [829](https://arquivo-abm.madeira.gov.pt/descriptions/829) | 1813-1911 |

Series `/001` is baptisms, `/002` marriages and `/003` deaths.

## The two parishes that matter for this family

"Indexed" means the catalogue has one entry per person or couple. It comes from the book's flag for having child entries, checked against entry counts for the series.

| Series | Record | Books | Indexed | Read page by page | Gaps |
|---|---|---|---|---|---|
| Santo António da Serra baptisms | [2666](https://arquivo-abm.madeira.gov.pt/descriptions/2666) | 54 | 1860-1911 (3,359 entries, one of them dated before 1860) | books 1-2, 1813-1848 | **1849-1859 has no book** |
| Santo António da Serra marriages | [12762](https://arquivo-abm.madeira.gov.pt/descriptions/12762) | 53 | 1813-1911 (837 entries) | 1866 | none by year |
| Santo António da Serra deaths | [3362](https://arquivo-abm.madeira.gov.pt/descriptions/3362) | 53 | none | all | none by year |
| Machico baptisms | [51146](https://arquivo-abm.madeira.gov.pt/descriptions/51146) | 77 | 1823-1911 (15,819 entries) | books 1-21, 1622-1823 | 1642 |
| Machico marriages | [23968](https://arquivo-abm.madeira.gov.pt/descriptions/23968) | 63 | 1632-1911 (6,696 entries) | none | 1726 |
| Machico deaths | [5171](https://arquivo-abm.madeira.gov.pt/descriptions/5171) | 59 | none | all | 1713-1757 |

- The "Indexed" years say which books have entries. They don't show that every entry in a book was indexed.
- Three Santo António da Serra marriage books (numbers 16, 19 and 36) and one baptism book (number 17) show no scans.
- Machico marriage book 1 ([48432](https://arquivo-abm.madeira.gov.pt/descriptions/48432)) is mixed: it also holds baptisms of 1637-1641 and confirmation lists.

## The other three parishes

| Parish | Baptisms | Marriages | Deaths |
|---|---|---|---|
| Água de Pena | all 55 books indexed (3,524 entries) | all but 1894 and 1911 | no index |
| Caniçal | all 55 books indexed (576 entries) | all but 8 books, some in 1862-1889 | no index |
| Porto da Cruz | indexed except books 1-13 (1577-1828) and 17 (1854-1859); 9,985 entries | all 59 books indexed | no index |

Porto da Cruz also has no baptism book for 1693-1729.

## How to search

1. **Name search (indexed books).** Send a GET request to `https://arquivo-abm.madeira.gov.pt/api/descriptions/search` with:
   - `filter.CompleteUnitId.Like=PT/ABM/PMCH05/002/*` (parish and series; `PT/ABM/PMCH*` for all five)
   - `filter.DescriptionLevel.In=D` (single entries)
   - `filter.*.ContainsAllWords=Manuel Sousa Jardim Justina`
   - `page=1`, `perPage=200`, and optionally `filter.UnitDateInitial.LessThan=1860-01-01`
2. **Spelling.** Accents don't matter: `Spinola` and `Spínola` gave the same 14 marriages. Old spellings do: `Manoel Sousa Jardim Justina` found nothing, `Manuel` found the marriage.
3. **List the books.** Use the same search with `filter.DescriptionLevel.In=DC`. Each book has a date range and notes on misplaced entries.
4. **Read a book.** `/api/descriptions/BOOKID/digitalobjects` lists the page images. Santo António da Serra marriage book 1 ([41631](https://arquivo-abm.madeira.gov.pt/descriptions/41631), 1813-1859) has images numbered to 0269. `scripts/img.py` saves only the first six, so fetch later pages one at a time.
5. **Pace.** `scripts/fetch.py` keeps a shared lock and cache. Wait at least 5 seconds between requests.

## After 1911

These are civil registers, fonds [CRCMCH](https://arquivo-abm.madeira.gov.pt/descriptions/2654426). The catalogue dates births ([656934](https://arquivo-abm.madeira.gov.pt/descriptions/656934)) at 1911-1920 and marriages ([120961](https://arquivo-abm.madeira.gov.pt/descriptions/120961)) at 1911-1962. It also lists two death series with no dates, which were not opened. José Luís's 1957 birth is not online.

## Next leads

The family's Machico people found so far were in Santo António da Serra (searches 1, 2 and 11), so its marriage index is the place to climb.

1. **Francisco de Freitas Spínola Júnior and Guilhermina de Jesus, 1885:** [407997](https://arquivo-abm.madeira.gov.pt/descriptions/407997), `PT/ABM/PMCH05/002/00027/000003`. They are probably the parents of José de Freitas Spínola (born 1896). The scan should name both sets of parents, and "Júnior" suggests his father was also Francisco.
2. **Manuel de Sousa Jardim and Justina de Jesus, 1890:** [408070](https://arquivo-abm.madeira.gov.pt/descriptions/408070), `PT/ABM/PMCH05/002/00032/000011`. They are probably the parents of Maria de Sousa Jardim (born 1896).
3. **Joaquim de Melim and Carolina de Jesus:** `Joaquim Melim Carolina` found no marriage in the Santo António da Serra index. Try `Melim` alone, the Machico marriages and the unindexed 1866 book.
