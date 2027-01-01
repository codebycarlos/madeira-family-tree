# Climb round 2, share 6

Share: the people in `people/*.md` with an unknown father or mother, sorted by id (311), every 32nd from index 5. That gives ten people. Date: 31 December 2026.

Method: `scripts/q.py`, `records.db`, `material/ps.db`, the saved scans, about 25 archive API requests through `scripts/fetch.py` (no more than one every 2 seconds, no errors), and 3 scan downloads. Earlier reports read first: climb/6, 7, 9, 10, 21, 24, 25, r2-braz, r2-gouveia, r2-will-amil, r2-leads1600, r2-folios, r2-notarial, result2-pita.

## Result: one new Probable link

### Maria da Silva (wife of Manuel Rodrigues do Poizo): parents Domingos Lopes and Maria Rodrigues

- Marriage: 23 January 1706, Canhas, [169672](https://arquivo-abm.madeira.gov.pt/descriptions/169672) (Liv. 495 f. 31).
- The catalogue scan for 169672 shows the wrong page (f. 36 of book 41777 era, Sept to Oct 1705 entries). The right page is `research/scans/41777/0064.jpg` (folio 31, front, file 2N+2 = 64).
- My reading of the entry: Manuel Roiz Gontardo, son of Manuel Roiz Gontardo and Ma [illegible], marries Maria da Silva, "filha de D.os Lopez e de Maria Roiz" (Domingos Lopes and Maria Rodrigues). Witnesses include João Barreto Damil and Francisco Vieira da Luz. Priest's signature Manuel Gomes Jardim.
- Why this is the right couple, and why only Probable:
  - Francisca da Silva's 1730 marriage ([169945](https://arquivo-abm.madeira.gov.pt/descriptions/169945)) names her parents Manuel Rodrigues do Poizo and Maria da Silva. "Gontardo" and the Poiso are the same family: a 1865 Canhas baptism ([159746](https://arquivo-abm.madeira.gov.pt/descriptions/159746)) gives father "Manuel Rodrigues Gontardo" and a later death "no sítio da Achada e Levada do Poiso, Canhas".
  - 1706 fits the daughter's birth before 1730.
  - Rival couples remain: 169504 (1692), 169654 (1704), 169785 (1718, "Baeta"), 169833 (1722). climb/10 read only 169504 and 169654, with no "Poiso" in either. I did not find their correct scan pages (f. 1 and f. 28v are not among the saved files).
  - 169904 (1727, [scan 41777/0170.jpg](../../scans/41777/0170.jpg), f. 84) is another Manuel Roiz Gontardo marrying a different Maria da Silva (daughter of "[...] da Silva"). That is probably the 1706 couple's son. If it is the same man marrying again, Francisca's mother could be either Maria da Silva.
- Proposed new links:
  - `maria-da-silva-parent-m1730` father: Domingos Lopes (new person), mother: Maria Rodrigues (new person), grade Probable, record 169672.
  - Also adds a Gontardo parent couple for Manuel Rodrigues do Poizo: Manuel Rodrigues Gontardo and Maria [illegible]. Mother's surname is not readable, so do not add a person for her without a better scan.
- Not a proof: needs the baptism of Francisca da Silva (before 1730, Canhas books not indexed before 1810) or the 1692, 1704, 1722 entries read on their true pages.

## Per person: what was tried

| Person | Result | Tried and failed |
|---|---|---|
| alvaro-afonso-parent-m1601 | No parents | No marriage with Inês Rodrigues in Canhas, `ps.db`, or API title search for "Álvaro Afonso" before 1610. Chapel 2762025 (Ana Gonçalves, daughter of Álvaro Afonso, 1637) is a common-name match, so not used. |
| antonio-lopes-parent-m1646 | No parents | No António Lopes x Maria Afonso marriage in Canhas (only 170614, 1634, Luzia Martins) or in `ps.db` before 1600. Sardinha is still only a lead: the Sardinha marriages in the index (170486 Gregório 1602, 602919 Gregório 1597, 603000 Manuel 1609) name no António Lopes. Madalena do Mar 278211 (1681) names an "António Sardinha" of Estreito da Calheta, too late and a different wife. |
| cecilia-fernandes-parent-m1596 | No parents | No "Frutuoso" marriage in Canhas, Ponta do Sol, Funchal Sé (PFUN10 to 1599) or Madalena. Full-text API searches for Frutuoso Anes, Frutuoso Enes, Cecília Fernandes with Canhas return nothing relevant. The only lead is her will (Canhas book 42120, f. 54, 1597). |
| garcia-parent-m1616 | No parents | Only marriages of Garcia in range: 602999 (Leonor Garcia, 1609), 230092 (João Garcês x Maria Vieira, Madalena 1593, different husband). No Maria Vieira marriage to a Garcia. |
| isabel-lopes-parent-m1633 | No parents | No Manuel Rodrigues x Isabel Lopes marriage in any indexed Canhas or Ponta do Sol series. Only Isabel Lopes marriages before 1640: 603178 (1638, Sebastião Gomes) and 170276 (1663). Neither fits. |
| lianor-fernandes-parent-m1662 | No parents | No António x Lianor Fernandes marriage in any index before 1665. 170268 (1662) names her only as mother of the bride. |
| manuel-goncalves-parent-m1647 | No parents | No Manuel Gonçalves x Maria Fernandes marriage before 1665 in the indexes. Calheta 99054 (1640) is too late (climb/7). |
| maria-jorge-de-canha-grandparent-m1751 and the spouse's parents | No parents | Francisco Gonçalves marriages before 1735 in Canhas: 170462 (1690, Maria Gonçalves), 169533 (1695, Maria Páscoa), 169596 (1701, Maria de Gouveia), 169737 (1713, Maria de Ponte), 169942 (1729, Maria Gonçalves). None names a "de Canha" bride. 169730 (1712) and 169888 (1725) are Francisco Gonçalves **de Canha**, so they are about his byname, not hers. |
| pedro-fernandes-parent-m1642 | Stays Possible | 603170 (1637) is excluded: a bride married in 1642 cannot be a daughter of a 1637 marriage. 170491 (1604) remains the only fit. I read the saved scan `research/scans/170491/001.jpg`: it shows the 22 May and June 1604 entries (f. 12), not the 19 July one, so the saved file does not settle the groom's father. Needs the next page. |

## Sources tried that earlier reports had not

- API full-text (`filter.*.ContainsAllWords`) for each name with Canhas, Poiso, Sardinha, Frutuoso: all empty or unrelated (Funchal, Calheta, Torre do Tombo records of other families).
- Madalena do Mar marriages (PPMZ02, PPTS02), Calheta (PCLT03/04) and Funchal Sé (PFUN10 to 1599) by title for the same names: no match for any of the ten couples.
- Chapel records (JRC): only 2762025 (above) and unrelated chapels.
- Not tried (no index, needs paging by hand): Ponta do Sol baptism books 23990 and 44085, Canhas burials book 2195 (1592-1639), the 1597 will of Cecília Fernandes.

## Suggested next steps

1. Read the true pages of 169504 (1692, f. 1), 169654 (1704, f. 28v), 169833 (1722, f. 67v) in book 41777 (files 0004, 0059, 0136), to remove the rival couples for Maria da Silva.
2. Read the page after `170491/001.jpg` for the 19 July 1604 entry.
3. Page through Canhas book 2195 (burials) for António Lopes (dead by 1633) and Frutuoso Anes.
