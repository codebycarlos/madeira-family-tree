# Round 5, share 5

Run on 31 December 2026. Share: every 32nd person with an unknown parent, starting at index 4, sorted by id (334 people, 11 picked).

**Result: no new parent link.**

Record links are https://arquivo-abm.madeira.gov.pt/descriptions/ID.

## People

| Person | Tried this round | Outcome |
|---|---|---|
| agueda-fernandes-parent-m1614 | Catalogue text search "Águeda Fernandes" (39 hits, only pre-1700 non-marriage entries reviewed); checked earlier Gomes Jardim notes | No parents |
| antonio-goncalves-parent-m1619 | Catalogue text search "António Gonçalves Helena Gomes" (8 hits, all reviewed) | All 20th century. Nothing |
| helena-gomes-parent-m1619 | Same search | Nothing |
| catarina-da-conceicao-m1657 | Read earlier reports | 148899 is burnt through. Not searched again |
| francisca-rodrigues-parent-m1598 | Web search; catalogue text "Tinoco Francisca" (0 hits) | Nothing. The father of Tomé in [602930](https://arquivo-abm.madeira.gov.pt/descriptions/602930) stays under the blot |
| jacome-rodrigues-parent-m1599 | Catalogue text "Jácome Rodrigues" (2 hits) | [558865](https://arquivo-abm.madeira.gov.pt/descriptions/558865) (1552) and [559178](https://arquivo-abm.madeira.gov.pt/descriptions/559178) (1558) only match the two words separately. Nothing |
| manuel-da-costa-parent-m1631 | Catalogue text with Isabel Rodrigues (76 hits, only pre-1700 non-marriage entries reviewed) | Nothing |
| manuel-rodrigues-parent-m1633 | Catalogue text with Isabel Lopes (20 hits, same limit) | Nothing |
| maria-fernandes-parent-m1602 | Catalogue text "Trancoada" (0 hits) | Nothing. Earlier rounds saw the word in two chapel scope notes, so this search does not cover every field or level |
| maria-pires-parent-m1612 | Catalogue text with Álvaro Martins (1 hit) | [2906106](https://arquivo-abm.madeira.gov.pt/descriptions/2906106), a Caniço will copy (1546, copied 1732), matches separate words. No link |
| sebastiao-fernandes-m1599 | Web search, VINCULUM database, catalogue text "Sebastião Fernandes Sardinha" (6 hits) | No parents. See below |

## Seen, not a link

- [278086](https://arquivo-abm.madeira.gov.pt/descriptions/278086) (1585): Vicente Sardinha, son of Sebastião Sardinha and Isabel Antunes of Ponta do Pargo, marries Ana Fernandes, daughter of Sebastião Fernandes and Madalena Jorge. Nothing ties either Sebastião to the man who married Bárbara Vieira in 1599.
- [VINCULUM, Sebastião Sardinha](https://www.vinculum-database.fcsh.unl.pt/index.php/sebastiao-sardinha): a Calheta entail founded before 1675. Too late, and it names no parents.

## API notes

- `filter.ScopeContent.ContainsAllWords` with `filter.DescriptionLevel.In=D,F,SC` returns hits.
- `filter.ScopeContent.Like` returned 0 for every pattern, including names known to be present.- A plain `UnitTitle=` parameter is ignored (921112 results).
- `filter.ALL.ContainsAllWords` gave HTTP 500. I waited 60 seconds and switched field.

## Not tried

- Torre do Tombo and inquisition records.
- Page-by-page reading of any parish book.
