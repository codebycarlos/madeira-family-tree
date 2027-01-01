# What has been searched

Check this page before starting a search. The full detail is in [reports/](reports/).

## Indexes held in this repository

`records.db` holds 16,489 catalogue entries from the Madeira archive.

| Source | Entries | First | Last |
|---|---|---|---|
| Canhas baptisms | 10,626 | 1810 | 1911 |
| Canhas marriages | 4,886 | 1592 | 1911 |
| Passports that mention Canhas | 602 | 1872 | 1904 |
| Civil records for four family surnames | 375 | 1911 | 1939 |

- **Gaps:** The indexed Canhas baptisms stop in 1836 and the marriages in 1843. Both start again in 1860.
- **Not included:** Canhas deaths are not in the database. The reports also used an index of Ponta do Sol marriages before 1845, which they call `ps.db`. It is in [material/](material/).

## Reports

| Report | Covers | Result |
|---|---|---|
| [result-pita](reports/result-pita.md), [result2-pita](reports/result2-pita.md) | Pita line | Back to Ponta do Sol, 1616 and probably 1571 |
| [r2-pita-goncalo](reports/r2-pita-goncalo.md) | António Pita's parents | Rejected: added to the entry later |
| [r2-augusta-parents](reports/r2-augusta-parents.md) | Augusta's own parents | Named in the 1966 catalogue entry |
| [r2-will-amil](reports/r2-will-amil.md) | Amil and Barreto wills, Felícia dos Santos | Felícia's line Proven to 1596 |
| [r2-silvacoelho](reports/r2-silvacoelho.md), [r2-folios](reports/r2-folios.md) | 1754 and 1734 couples, misplaced scans | Both extended to about 1600 |
| [r2-alho](reports/r2-alho.md) | Gonçalves Alho | Extended to the 1560s, mostly Probable |
| [r2-dispensas](reports/r2-dispensas.md) | Kinship noted in marriage entries | Raised several matches to Probable |
| [r2-gaspar-gen2](reports/r2-gaspar-gen2.md) | 1820 marriage | Raised to Proven |
| [r2-sardinha](reports/r2-sardinha.md), [r2-florenca](reports/r2-florenca.md) | Oldest couples on the Gaspar and Luz side | Marriages found for 1592, 1602 and 1604 |
| [r2-gouveia](reports/r2-gouveia.md) | Gouveia and Abreu couples | Three marriages found outside Canhas |
| [r2-castanho](reports/r2-castanho.md) | Castanho line | 1734 Proven, Delgado family added |
| [r2-pds-bapt](reports/r2-pds-bapt.md) | Ponta do Sol baptisms, 1641-1695 | Manuel Fernandes Braz's baptism found, one line Probable to 1574 |
| [r2-madalena](reports/r2-madalena.md) | Madalena, Arco and Estreito da Calheta | Confirms the Abreu and Delgado marriages |
| [r2-funchal](reports/r2-funchal.md) | Funchal marriages before 1650 | No new ancestor |
| [r2-noronha-pita](reports/r2-noronha-pita.md), [r2-clode](reports/r2-clode.md) | Printed genealogies | One Possible name, Afonso de Azeredo |
| [r2-theses](reports/r2-theses.md) | Theses and articles | No new ancestor, few texts readable |
| [r2-pita-bapt2](reports/r2-pita-bapt2.md) | Ponta do Sol baptisms, ff. 17-28v | Proved both 1616 marriages |
| [r2-audit-maria](reports/r2-audit-maria.md) | Augusta to Maria | Every step Proven except Augusta's own |
| [result-coelho](reports/result-coelho.md), [result2-coelho](reports/result2-coelho.md) | Coelho line | Proven steps above a Probable 1819 marriage |
| [r2-braz](reports/r2-braz.md) | Brás Fernandes | Found the 1646 marriage |
| [result-luz](reports/result-luz.md), [result2-luz-isabel](reports/result2-luz-isabel.md) | Vieira da Luz | Extended through a Probable 1761 marriage |
| [result-isabel](reports/result-isabel.md) | Isabel da Silva | Father of Maria, born 1869, never named |
| [result-chacha](reports/result-chacha.md), [result2-chacha](reports/result2-chacha.md) | Chá-chá line | Stops at Inácio Vieira |
| [verify-chacha](reports/verify-chacha.md) | Independent check of that line | Solid to 1777, likely to 1747, doubtful at 1701 |
| [result-gaspar](reports/result-gaspar.md), [result2-gaspar](reports/result2-gaspar.md) | Gaspar line | Extended above the 1820 marriage |
| [r2-deponte](reports/r2-deponte.md) | De Ponte family | Proved the 1645 marriage and found the 1614 one |
| [r2-simao](reports/r2-simao.md) | Simão Vieira | Found a Probable marriage in São Vicente, 1633 |
| [r2-habilitacoes](reports/r2-habilitacoes.md) | Inquisition and military-order files | No new ancestor |
| [r2-proc1578](reports/r2-proc1578.md) | 1578 Canhas document | Images not read, no new ancestor |

## Traps

- **Some scans show the wrong page.** Many Canhas marriage entries from 1693 to 1743 open a page a few entries away. Read them in parent book 41777. In that book, the front of folio N is image 2N+2 and the back is image 2N+3.
- **Spelling varies.** Search for Brás as well as Braz, and Vieira as well as Vieyra. `scripts/q.py` ignores accents and treats Pitta as Pita.
- **Nossa Senhora da Luz is the parish of Ponta do Sol.**
- **Do not merge the two Augustas.** Augusta Pita, born in 1912, was the sister of Antónia Pita.

## Rejected matches

The reports list each rejected record with the reason. The ones most likely to be picked up again are:

- Gonçalo Pita and Isabel de Carvalho as the parents of António Pita, in the tampered 1571 entry (602760).
- 167971 (1819) for Manuel Vieira Chá-chá.
- 167918 (1818) and 168023 (1820) for João Coelho and Ana Pita.
- 600029 (1821) for José da Silva de Gaspar.
- 170333 (1672) for Inácio Vieira and Maria Rodrigues.
- 602553 (1671) for Brás Fernandes and Isabel Lopes.
