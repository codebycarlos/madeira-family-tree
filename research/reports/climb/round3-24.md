# Climb, round 3, share 24

Targets: every 32nd person with an unknown parent, from index 23 (10 of 330). **No new parent links.**

## New angle: marriage titles of seven concelhos

I pulled the per-entry marriage titles from the archive API for Calheta (PCLT), Ponta do Sol (PPTS), Ribeira Brava (PRBR), Câmara de Lobos (PCML), São Vicente (PSVC), Porto Moniz (PPMZ) and Funchal (PFUN), and searched those dated before 1760. Query: `/descriptions/search` with `filter.DescriptionLevel.In=D`, `filter.CompleteUnitId.Like=PT/ABM/PCLT*/002/*` (and so on) and `perPage=1000`, which the server accepts. It takes about 120 requests and replaces many single title searches.

Limits: titles only, matched on the couple's names. Undated entries, unindexed marriages, variant spellings and Santa Cruz, Machico, Santana and Porto Santo are not covered.

## Read this pass

[169528](https://arquivo-abm.madeira.gov.pt/descriptions/169528), Canhas, February 1695 (the day looks like 7). Earlier rounds did not find the entry. It is the first entry on **book 41777, file 0015** (f. 6 v.º). The file was opened before and taken to be f. 7.

- Groom: Manuel Rodrigues, son of Francisco Rodrigues "do Poiro" or "do Poizo" (byname reading unsure) and Maria do Espírito Santo, both dead.
- Bride: Luzia Gonçalves, daughter of João Gonçalves (dead) and Isabel Gomes.
- All of Canhas.

**Do not link it** to `manuel-rodrigues-grandparent-m1738` and `luzia-goncalves-grandparent-m1738`. The 1738 entry ([197863](https://arquivo-abm.madeira.gov.pt/descriptions/197863)) puts that couple in Arco da Calheta. A son born after February 1695 would also leave very little time for a grandson to be a widower by 1738. No Manuel Rodrigues and Luzia Gonçalves title appears in Calheta concelho.

## Results by person

| Person | Result | Leads left |
|---|---|---|
| antonia-dias-parent-m1628 | No marriage with António Gonçalves in the seven concelhos | Unindexed Canhas or Madalena pages, about 1590 to 1608 |
| barbara-rodrigues-parent-m1684 | No plain "António Fernandes c.c. Bárbara Rodrigues" title | [137616](https://arquivo-abm.madeira.gov.pt/descriptions/137616), Câmara de Lobos, 1659: António Fernandes de Azeredo and Bárbara Rodrigues Serrão. The date fits, but the bynames and parish do not. No scan is flagged. Possible at most; not proposed |
| domingos-goncalves-parent-m1651 (and Maria Rodrigues) | Many namesake couples, none tied to Madalena do Mar | Funchal [561187](https://arquivo-abm.madeira.gov.pt/descriptions/561187) (1600) and [441758](https://arquivo-abm.madeira.gov.pt/descriptions/441758) (1627), and Ponta do Sol [603257](https://arquivo-abm.madeira.gov.pt/descriptions/603257) (1649, probably too late). None climbed |
| goncalo-afonso-parent-m1602 | Only [602787](https://arquivo-abm.madeira.gov.pt/descriptions/602787) (1574), already Possible | Nothing new |
| isabel-rodrigues-grandparent-m1754-2 (and Amaro Martins) | Only [603254](https://arquivo-abm.madeira.gov.pt/descriptions/603254) (1648), already Possible and too early | The marriage of António Coelho and Isabel da Silva, or an unindexed Ponta do Sol marriage about 1680 to 1710 |
| luzia-goncalves-grandparent-m1738 | 169528 read, see above. No Gaspar Nunes and Maria Rodrigues title either | Arco da Calheta baptisms of a Manuel about 1670 to 1700, and death books |
| manuel-parent-m1642 | Not retried: 170166 has already been read several times | A larger image of 170166 |
| maria-dias-parent-m1630 | No new source. Her daughter's 1630 entry is the only one | Madalena do Mar book 42661 around 1630 to 1647, for the husband's name |
| maria-mother-of-manuel-de-amil | Not searched | Nothing new to try from titles |
| pedro-fernandes-parent-m1642 | Titles give several couples: [170491](https://arquivo-abm.madeira.gov.pt/descriptions/170491) (Canhas, 1604) stays the only local one of suitable date | The 4th-degree dispensation in the daughter's 1642 marriage (170169), if it sets out the family tree as some do. Not reread |
