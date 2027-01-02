# Cousin marriage and a judge: claim-by-claim check (angle 10)

Checked 2 January 2027. Scans 169413, 170421, 170432 and 168592 were opened from local copies. The 1044025 catalogue description was fetched once from the ABM API.

## Verdict

No claim in the story is wrong. The identity of the judge is argued too thinly, and some detail on the page is missing.

## Claim by claim

| Story claim | Check | Grade |
|---|---|---|
| 6th great-grandparents of Sergio, on his mother's side through Júlio | `tree/people/` gives Manuel, Maria (m. 1784), António (m. 1820), António (m. 1861), Antónia (b. 1866), Antónia (b. 1903), Júlio, Marlene, Sergio. Eight steps, so 6th is right. Links below Marlene are "Confirmed" in the tree | Tree links Proven or Confirmed, not all reread |
| Same for Carlos and Claudia | Not checked: the walk did not reach them without the excluded file | Unchecked |
| Married in 1749 | 17 August 1749, Canhas, [169413](https://arquivo-abm.madeira.gov.pt/descriptions/169413) | Proven |
| "His relative", dispensed by the Pope | The entry gives 4th with 3rd degree, and separately 3rd degree of blood, dispensed by His Holiness | Proven |
| An alferes of that name was the local judge at Canhas in 1771 | [1044025](https://arquivo-abm.madeira.gov.pt/descriptions/1044025): "o juiz ordinário, alferes Manuel da Silva Pita", witnesses heard 22 February 1771, f. 25-29 | Archive record |
| The case was about a farm also disputed by freed people | The case itself was Father João Leandro Afonso's objection to the crown court (JRC) seizing the farm. The dispute between sargento-mor Aires Teles de Menezes and the people freed by, or from slavery to, Francisca da Silva da Madalena is background to it | Archive record |
| The judge is our Manuel: Probable | Agreed | Probable |

## Weak steps

- **The story gives no reason for the identification.** The best one is that the 1784 marriage of the couple's daughter calls her father "Alferes Manoel da Silva Pitta" ([169084](https://arquivo-abm.madeira.gov.pt/descriptions/169084), as read in `research/reports/audit/part-15.md`, not reopened). The 1749 entry does not call him alferes.
- A title search of `research/records.db` found no second Manuel da Silva Pita marrying at Canhas in the 18th century (the other hit is 1841). The index is not a full list of people, so this does not rule out a namesake.
- "Questioned witnesses": the order of 15 February 1771 was in the priest's favour, so these were witnesses in his inquiry. The catalogue gives no names or answers.

## Errors found elsewhere

1. **The 1749 kinship diagram names the wrong common ancestor, or the tree is wrong.** It reads "Tronco João da Silva" (cropped and reread), with sons João da Silva and Salvador da Silva. The 1685 and 1687 marriages, both read here, name the father of João Rodrigues da Silva ([170421](https://arquivo-abm.madeira.gov.pt/descriptions/170421)) and of Salvador ([170432](https://arquivo-abm.madeira.gov.pt/descriptions/170432)) as **Manuel** da Silva, with wife Francisca Rodrigues. Two entries naming parents outweigh the diagram, so a slip by the 1749 writer is **Probable**. Do not print "João" as the ancestor.
2. **Angle 3 misreads 168592.** The names at the foot ("Felippe da Sylva", "Salvador da Sylva", "Mª Roza Pitta") are not signatures. They are a second kinship diagram, headed by Pedro Fernandes "Português", running through Francisca Rodrigues, Salvador, Filipe and Maria Rosa. **Proven** as what is on the page.
3. **The tree grades Francisco da Silva's parents Probable** (`francisco-da-silva-m1717.md`), although 169413 names João Rodrigues da Silva and Isabel Rodrigues as Manuel's paternal grandparents. By the proof rule that link is Proven. The same file says `weakest_link: Proven`, which contradicts its own grades.

## Safe to add to the story

- "They were second cousins through their Silva grandfathers, and related a second way too." **Proven** from the entry's degrees and diagram (the 3rd degree is second cousins).
- "Their daughter's marriage in 1784 calls him Alferes, the same rank as the judge."
- "In 1774 the court rejected the priest's objections and kept the farm seized." **Archive record**.

## Not checked

- Folios 25-29 of 1044025 (no files published). A signature there could be compared with one by our Manuel, if one exists.
- The 169084 scan.
