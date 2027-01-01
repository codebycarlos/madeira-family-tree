# Dispensation tests: can a kinship dispensation choose between Probable links?

Records: `https://arquivo-abm.madeira.gov.pt/descriptions/ID`. Nothing in `people/` was changed. Scans read by me are in my scratchpad, not the repo. `people/carlos-vieira.md` was excluded from every script.

Degrees, as in [r2-dispensas](../../r2-dispensas.md): 3rd = shared great-grandparents, 4th = shared great-great-grandparents. "Steps" below counts generations up from each spouse, so a 3rd degree needs a shared couple 3 steps above each spouse.

## Result

- **None of the four entries names a common couple.** Each gives only the degree and the Provisor. So no dispensation here upgrades a link to Proven; at best it gives a Probable test.
- **Couto, not Coito.** The 1823 scan spells the groom's family "Couto Pitta". Grade: Proven (scan read).
- **600098/169168/169169 are not a choice between two men.** The same António da Silva da Cova is named in 1787 and 1796. Grade: Proven.
- **1832 (167603) fails the test.** The tree shows no shared couple at 4 steps. That points at a wrong link or a missing ancestor. Grade: Probable.
- **No dispensation file is online.** Two title searches returned no hits (as in [s-dispensations-1778-1836](../round2/s-dispensations-1778-1836.md)). Grade: Archive record (absence in the index).

## 1. Francisco de Couto Pita x Ana de Jesus, 29 Nov 1823 (600097, continued on 600098), 3rd degree

Scan read, both images.

- **The top of 600097's image is a different marriage.** It ends a 4th-degree entry for Manuel da Silva (son of Manuel da Silva and Ana Maria) and Antónia de Jesus (daughter of Manuel Gonçalves and Maria de Jesus), both of the Lombada. Do not read that "quarto grão" as ours. Grade: Proven.
- **Our entry** says "excepto o terceiro grão de consanguinidade, em que forão dispensados" by Dom Francisco José Rodrigues de Andrade, bishop. Groom: Francisco de Couto, son of António de Couto Pitta and Maria de Jesus, of Lombo de São João. Bride: Ana de Jesus, daughter of Manuel da Silva da Cova and Maria Gonçalves, of N.S. da Piedade dos Canhas. Witnesses Vigário Manuel Fernandes Pitta and Beneficiado Manuel do Nascimento Pitta. Grade: Proven.
- **No common couple is named.** The dispensation is one clause. Grade: Proven.

**Couto versus Coito.** The scan writes "Couto" twice (Francisco de Couto; António de Couto Pitta). The 1746 and 1784 entries in [climb-coito-pita](../../alfredo/climb-coito-pita.md) give "Fernandes de Couto". "Coito" is a spelling in the tree and the index only. Grade: Proven that the 1823 family writes Couto.

**Which António da Silva (169168/169169).** Both image IDs hold the same entry, the 1787 marriage of Manuel da Silva da Cova and Antónia Vieira. The entry runs from 169168 onto 169169. Its second half names Manuel as "filho legítimo de António da Silva da Cova e de sua mulher Maria Gonçalves", natives and residents of Cova. The bride is the daughter of João Gomes and Francisca Vieira. No dispensation line. The 1796 entry ([168285](https://arquivo-abm.madeira.gov.pt/descriptions/168285)) names the same parents for Manuel (widower) and marries him to Maria Gonçalves, daughter of José Gonçalves das Fontes and Ana Nunes. Grade: Proven for the parents' names in both entries. The entry that begins on 169169's image (Manuel Vieira x Maria Gonçalves, 8 Nov 1787) is a separate couple and has no bearing.

The 1787 marriage only adds that the mother is Maria Gonçalves, and that António da Silva da Cova was alive in 1787 (he is named without "defunto"). Grade: Proven for the entry, Probable for "alive" (an absence of the word).

**Test of the 3rd degree against the tree.** Script over `people/` frontmatter: Francisco has 88 ancestors on file, Ana has 6, and they share none. Ana's great-grandparents (the parents of António da Silva da Cova, of his wife Maria Gonçalves, of José Gonçalves das Fontes and of Ana Nunes) are not on file, so the test cannot run. Grade: none.

**Leads for a later task, not links.**
- The marriage of António da Silva da Cova and Maria Gonçalves would fall about 1750-1766. The index holds no António x Maria Gonçalves in 1740-1768 with a matching groom (only 168696 Ferreira, 168700 Pereira, 169412 Teixeira). The marriage is likely under the plain name "António da Silva" or is in the 1843-1860 gap's sister gap, and was not found. Grade: none.
- José Gonçalves das Fontes shares the byname "das Fontes" with João Gonçalves das Fontes of the 1727 marriage below. Whether they are related is Possible only.

## 2. Manuel Gonçalves x Maria de Ponte, 1727 (169919, on the image of 169923 for the second half), 4th degree

Scan read of 169919 and 169923. In the book, the 1727 entries run 13 Oct onwards. The entry with the dispensation is the first on the 169919 image: "mais que o quarto grau de consanguinidade em que foram dispensados por sua santidade ... por sua sentença ... Dean ... Álvaro Viel". Groom Manuel [Gonçalves], son of João Gonçalves das Fontes and Maria [da Costa]. Bride Maria de Ponte, daughter of Simão da Silva de Ponte and Isabel Vieira Pita, of this parish. Grade: Proven for the entry. The digits of the date were not re-read, and the page carries a second, 3rd-degree dispensation for another couple (a 12 May entry, 169923 image), which must not be mixed in.

**Test against the tree.** Script run on `people/`: Manuel and Maria de Ponte share no ancestor within 8 steps on file. Manuel's line stops at his grandparents' generation: his parents are João Gonçalves das Fontes and Maria da Costa (1683, 170402), then Baltasar Fernandes and Ana Gonçalves, and Álvaro Afonso and Maria da Costa, all Probable with no parents known. Maria's line is known for 46 ancestors. Grade: cannot test.

170402, the 1683 marriage of Manuel's parents, is itself dispensed in the 3rd and 4th degree ([r2-dispensas](../../r2-dispensas.md)). Two cousins marrying in 1683 and their son marrying a cousin in 1727 is a repeated kinship. So the shared couple for 1727 is probably above Baltasar Fernandes or Álvaro Afonso and is also an ancestor of Maria de Ponte. Grade: Probable as inference, no name.

**Effect on the Probable links.** The dispensation fits João Gonçalves das Fontes x Maria da Costa (1683) as Manuel's parents, because only a pair of cousins would repeat the kinship, but Manuel's mother is Maria da Costa in 1727 and Ana da Costa in 1747. "das Fontes" is missing in 1683, so the parents stay Probable.

## 3. Other unexplained dispensations, by script

The list is the "Not explained" rows of [r2-dispensas](../../r2-dispensas.md), because `records.db` notes hold only two kinship notes (166421, 167990; neither is in the direct line). For each I computed shared ancestors in `people/` at each depth, and read the scan where a page existed.

| Marriage | Degree | Scan read | Tree test | Grade |
|---|---|---|---|---|
| 1804, [168457](https://arquivo-abm.madeira.gov.pt/descriptions/168457), Manuel Coelho x Maria Vieira | 3rd and 4th | not re-read | Shared couple at 4 steps from both: **Salvador da Silva x Maria Fernandes** (1687). Nothing at 3 steps. The 3rd degree stays unexplained | Probable for the 4th (already in r2-dispensas) |
| 1832, [167603](https://arquivo-abm.madeira.gov.pt/descriptions/167603), José Coelho x Maria da Silva | 4th | Yes: 25 Mar 1832, "excepto o quarto grau de consanguinidade", dispensed by sentence of the bishop. José, son of Manuel Coelho and Maria Vieira. Maria, daughter of Francisco Vieira and Maria da Silva, of Lombo dos Canhas | **No shared couple at 4 steps.** Nearest: Inácio Gomes Jardim x Ana Ferreira and Manuel Gonçalves Alho x Inês Martins, at 6 steps from José and 5 from Maria. That would be a 6th degree, not a 4th | Entry Proven; the mismatch is Probable |
| 1802, [168412](https://arquivo-abm.madeira.gov.pt/descriptions/168412), Vicente Gonçalves Pita x Francisca da Silva | 4th | Yes: "em quarto grau de consanguinidade", by Provisor Jacinto Manuel Borges de Bitancourt. Vicente, son of José Gonçalves Pita and Anna da Silva. Francisca, daughter of Manuel José Garcês (dead) and Maria da Silva da Conceição. The year line was not re-read | Vicente's side has only 2 ancestors on file, so it cannot run | Entry Proven; test: none |

**What 1832 means for the tree.** The 1832 couple's parents are the 1804 couple (Manuel Coelho x Maria Vieira, both sets of parents Probable) and the 1802 couple (Francisco Vieira x Maria da Silva, 168400, Probable on both sides). The entry says both spouses are named by those parents, so the entry itself is Proven. The kinship it records is not in the tree. Either some step in the 1804 or 1802 lines is wrong by about two generations, or the cousinship runs through an ancestor not yet on file. The weak links to check first are Francisco Vieira's parents (João Filipe Vieira, Probable) and Francisco Nunes's line for Maria da Silva's mother. Grade: Probable that at least one tree link on these lines needs a second look; no link is changed.

## What I did not do

- No request exceeded one per 5 seconds. Nine image fetches and two searches.
- 167421, 76535 and 168275 were left to other tasks.

## Next steps

1. Find the marriage of António da Silva da Cova and Maria Gonçalves (about 1750-1766), or their baptisms, to give Ana de Jesus her great-grandparents and run the 3rd-degree test.
2. Read 168457 at full size for the 3rd-degree wording, then test a 3-step couple with a wider ancestor set.
3. Re-check the links above 167603 (the 1802 Francisco Vieira line first) before anything new is built on them.
4. Send the diocesan request in [dispensa.md](../../1819/dispensa.md) if the family agrees. Only a case file with a drawn tree would name the common couple.

Scripts and images: `/private/tmp/claude-501/s/941281921152/scratchpad/disp/` (`get.py` fetch at 5.5 s gaps, `anc.py` shared-ancestor test).
