# Audit of "Proven" parent links, part 0

Links are the lines of `links.tsv` where the line number (from 0) mod 30 is 0. Images are in
`research/scans/` (`scans/`) or the audit scratch folder
`/private/tmp/claude-501/s/941281921152/scratchpad/audit/0/` (`audit/`). Rival checks used the
offline index only and were not exhaustive.

Counts: holds (scan read) 14, doubtful 1, not checked 1.

| # | Child -> parent | Verdict | Record | Image | What I saw |
|---|---|---|---|---|---|
| 1 | francisco-vieira-cha-cha-1901 -> father joao-vieira-cha-cha-1869 | holds (scan read) | 164541 | scans/164541/image-1.jpg | Baptism, Canhas, 14 Jul 1901: Francisco, born 4 Jun, son of João Vieira Chá-chá and Maria da Silva. |
| 2 | jose-da-silva-de-gaspar-m1820 -> mother maria-vieira-m1791 | doubtful | 599972; also 169243, 168040 | scans/599972/image-1.jpg, audit/c599972.jpg, audit/169243-1.jpg | The cited marriage (Ponta do Sol, 16 Nov 1820) names José's mother as Maria da SILVA, not Maria Vieira. 168040 (24 May 1821) names "Maria Vieira" as mother of a João da Silva de Gaspar, taken to be a brother on the father's name alone. 169243 (1791) read only in part. |
| 3 | ana-pita-m1780 -> father manuel-goncalves-carpinteiro-m1757 | holds (scan read) | 169011 | scans/169011/image-1.jpg | 17 Apr 1780, Canhas: Anna Pitta, daughter of Manoel Gonçalves Carpinteiro. |
| 4 | joao-da-silva-m1765 -> father gaspar-da-silva-m1732 | holds (scan read) | 198166 | audit/198166-1.jpg | 7 Feb 1765, Estreito: João da Silva, widower, son of Gaspar da Silva and Luiza Vieira, natives of Canhas. |
| 5 | maria-lourenca-m1749 -> father filipe-da-silva-m1722 | holds (scan read) | 169413 | scans/169413/image-1.jpg | 17 Aug 1749: daughter of Felippe da Silva and Izabel Vieira Pitta. |
| 6 | petronilha-da-silva-m1738 -> mother luzia-de-abreu-parent-m1738 | holds (scan read) | 197863 | audit/197863-1.jpg, audit/e.jpg | Daughter of Domingos Gomes and Luzia de Abreu. Date 11 Aug: the third digit of the year looked like 2 or 3 to me (1728 or 1738); check it. |
| 7 | ana-da-silva-m1722 -> mother maria-fernandes-m1687 | holds (scan read) | 169838 | audit/169838-1.jpg | 7 May 1722: Anna da Sylva, daughter of Salvador da Silva and Maria Fernandes. |
| 8 | joao-ferreira-gago-m1720 -> father joao-ferreira-m1675 | not checked | 169813 (book 41777) | audit/41777-p128.jpg | Found the 28 Oct 1720 entry (f. 63); the mother, Maria da Silva, deceased, is legible. The line with the father's name is too faint for me to confirm it. The catalogue scan of 169813 shows another leaf. |
| 9 | inacio-de-gouveia-m1709 -> mother maria-fernandes-m1688 | holds (scan read) | 169711 (book 41777) | audit/41777-p81.jpg | 30 Nov 1709: Inácio de Gouveia, son of Inácio de Gouveia (dead) and Maria Fernandes, with Isabel Vieira. The scan in scans/169711 does not show this entry. |
| 10 | mariana-da-silva-m1713 -> mother maria-fernandes-m1687 | holds (scan read) | 169738 (book 41777) | audit/41777-p92.jpg | 31 Aug 1713: Mariana da Silva, daughter of Salvador da Silva and Maria Fernandes, with Francisco de Gouveia. The scan in scans/169738 does not show this entry. |
| 11 | angela-rodrigues-m1667 -> mother maria-dos-anjos-parent-m1665 | holds (scan read) | 170298 | scans/170298/image-1.jpg | 7 Nov 1667: Angella Rodrigues, daughter of Álvaro Gomes and Maria dos Anjos. |
| 12 | maria-pita-m1665 -> mother ines-rodrigues-m1641 | holds (scan read) | 170287, 170161 | audit/170287-1.jpg, scans/170161/image-1.jpg | Feb 1665: Maria Pita, daughter of Diogo Pita and Inês Rodrigues. One indexed Diogo Pita x Inês Rodrigues marriage. |
| 13 | antonio-correia-m1657 -> father manuel-correia-m1622 | holds (scan read) | 170236 | scans/170236/image-1.jpg | 26 Nov 1657: Antonio Correa, son of Manuel Correa and Francisca Lopes. |
| 14 | isabel-gomes-m1654 -> mother isabel-goncalves-m1620 | holds (scan read) | 170224 | scans/170224/image-1.jpg | 26 Apr 1654: Isabel Gomes, daughter of Pedro Martins Patinha and Isabel Gonçalves. |
| 15 | ana-barreto-m1623 -> father manuel-fernandes-barreto-parent-m1623 | holds (scan read) | 170551 | scans/170551/image-1.jpg | 6 Feb 1623: Anna Barreto, daughter of Manuel Fernandes Barreto and Maria Gonçalves. The page still grades this marriage "Possible"; climb/4 says it can be Proven, so the label looks stale. |
| 16 | jeronimo-dias-m1599 -> father gaspar-dias-parent-m1599 | holds (scan read) | 602938 (book 48721) | audit/48721-p80.jpg | 21 Jan 1599: Jerónimo Dias, son of Gaspar Dias and Francisca Fernandes (dead), with Catarina Rodrigues. It is folio 43, file 80 of the book; the entry 602938 returns no images of its own. |
