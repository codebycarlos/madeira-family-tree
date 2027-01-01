# Trial of four search tools

31 December 2026. Looking for Augusta Vieira Chá-Chá and Alfredo Vieira Alves (married 1966, record [2676207](https://arquivo-abm.madeira.gov.pt/descriptions/2676207)) and their parents. Numbers below are archive record ids: open `https://arquivo-abm.madeira.gov.pt/descriptions/<id>`. Findings come from catalogue entries unless marked "scan read".

## Result

None of the four turned up a new record of Augusta, Alfredo or their parents.

## Madeira passports

The `abm.madeira.gov.pt` search page did not resolve, so the search used the archive's API.

- The passport files stop in August 1904, too early for the grandparents or their parents.
- Only three files in the series go to Venezuela (851246, 788652, 789140), none for this family.
- Files on Alfredo's side that the repo did not cite:

| Id | Year and destination | Person and parents | Relation |
| --- | --- | --- | --- |
| 780705 | 1889, Santos | Agostinho Vieira Alves, born 4 May 1861, son of Agostinho and Teodora da Silva dos Santos | Brother of Manuel on the line (scan read) |
| 788603 | 1897, São Paulo | Agostinho Vieira Alves, born 1861, same parents | Same man, no scan |
| 788605 | 1897, São Paulo | António Vieira Alves Júnior, son of António and Justina de Coito Pita | Not traced |
| 789455 | 1901, Rio de Janeiro | Maria Vieira Alves, daughter of António and Justina Vieira de Abreu | Not traced |
| 832817 | 1885, Hawaii | Manuel Vieira Alves, born 1837, son of José Vieira and Maria do Espírito Santo | Not traced |
| 835580 | 1886, São Paulo | Manuel Vieira Alves, born 1855, son of Joaquim Vieira and Maria dos Santos | Not traced |

The 780705 file copies the baptism: 19 May 1861, Ponta do Sol, book of 1861, folio 47 verso, number 91.

The passport register books are not name-indexed. The 1920 to 1929 book (670121) has photographs but is not online. It is the one to ask the archive about for João Vieira Alves, who died in Santos in 1950. The 1907 to 1908, 1913 to 1917 and 1917 to 1920 books (670115, 670119, 670120) are online.

## Venezuela entries in the civil records

Chá-chá relatives whose margin notes place their lives or deaths in Venezuela. Their link to Augusta is not traced.

- Children of José Vieira Chá-chá and Ana Vieira: Maria (164053, died 1975), José (165187, died 1968, Caracas), Agostinha (2606692, died 1984, Valencia) and Teresa (730624, 2607517, died 1997, Maracay).
- A grandchild of Francisco Vieira Chá Chá and Maria Gonçalves de Ponte: 2605829, died 1981.

## tombo.pt

It lists the parish books and links to the archive's copies.

- Canhas: no baptism book listed from 1837 to 1859, no marriage book from 1844 to 1859, no death book from 1837 to 1859.
- Ponta do Sol marriages 1842 to 1860 (42016) is online. It covers the marriage of António da Silva de Gaspar, about 1843 to 1849, an open lead.
- Ponta do Sol baptisms run from 1836 to 1860 in 1755, 2595 (no scan) and 1730.
- For the couples of 1791 and 1819, the marriage books are 2717 (1791 to 1802) and 35891 (1816 to 1826).

## archeevo-downloader

All the code was read first. It has no runtime dependencies and fetches only from the address it is given.

- It waits for nothing between downloads, so it ran behind a wrapper that spaced requests 4.5 seconds apart.
- It writes files under the names the server sends, without cleaning them.
- It fetched all 9 images of 780705. On 788603, which has no scan, it stopped with an error.

## genealogia-portuguesa

The repo was used as data only. Its useful method ideas:

- Records in one book have ids in entry order, so the neighbours of an indexed entry help to find its page.
- Death entries of people who left wills often name the executors, who are often their children.
- Search both parents' names together to find siblings.
- A passport shows an intention to travel. An arrival list or a record abroad shows the person went.
- Inventories and chapel case files can stand in where parish books are missing.
