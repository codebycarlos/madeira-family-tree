import os,re
R='/Users/carlossalazar/Code/familia-vieira/'; O=R+'ruled-out/'; os.makedirs(O,exist_ok=True)
C='Canhas';P='Ponta do Sol'
def parse(s):
    out=[]
    for l in s.strip().splitlines():
        a=[x.strip() for x in l.split(' ; ')]; assert len(a)==5,(len(a),l); out.append(a)
    return out
pages={}
pages['chacha']=('Chá-chá line','''
Manuel Vieira × Maria da Silva ; 1819, Canhas ; 167971 ; Groom is son of João Vieira and Maria de Sousa, and the bride is a widow. Ours married in 1828 (167501). ; result-chacha
Manuel Vieira Nunes × Maria da Silva ; 1815, Canhas ; 167839 ; Rival for the same 1828 marriage. The parents differ. ; verify-chacha
Manuel, son of João Vieira Chá-chá × Maria da Silva ; baptised 18 May 1873, Canhas ; 160858 ; Born 17 years before our João married. ; result-chacha
Maria dos Santos, second wife of Manuel Vieira ; 1783, Canhas ; 169067 ; Not Francisco's mother: a son of this marriage would be 14 at most in 1797. The husband is ours. ; result-chacha, verify-chacha
Manuel Vieira × Maria de Gouveia ; 1706, Canhas ; 169683 ; The bride's father differs. ; verify-chacha
Manuel Vieira Garcês × Maria Vieira ; 1695, Canhas ; 169536 ; The bride's father differs. ; verify-chacha
Inácio Vieira × Isabel Rodrigues (Pita) ; 13 Nov 1672, Canhas ; 170333 ; Another family: this wife was still having children in 1683. His parents, Simão Vieira and Isabel Fernandes, fall with him. ; r2-inacio, r2-canhas-bapt
Inácio Fernandes Jardim × Isabel da Silva ; 1663, Canhas ; 170279 ; Another Inácio, with children baptised 1668 to 1683. ; r2-canhas-bapt
Inácio Fernandes da Silva × Inácia Rodrigues ; children baptised 1669 and 1671, Canhas ; - ; Another Inácio with another wife. ; r2-canhas-bapt
Manuel Pires × Maria Fernandes ; 1631, Ponta do Sol ; 603136 ; Too late to have a daughter marrying in 1642. ; r2-folios
Pedro Fernandes × Maria Gonçalves ; 8 Aug 1637, Ponta do Sol ; 603170 ; Too late to have a child marrying in 1642. Rejected on the date; the scan was not read. ; r2-castanho
Diogo Delgado × Apolónia Fernandes ; 22 Nov 1610, Arco da Calheta ; 98574 ; This Diogo is son of João António and Leonor Delgada, so he is another man. An earlier report, r2-madalena, had him as Possible. ; r2-calheta
Francisco Rodrigues Jardim's namesakes: Manuel Rodrigues × Isabel Rodrigues ; 1668, Canhas ; 170302 ; Neither spouse has a Jardim parent. ; r2-folios, r2-silvacoelho
Manuel Rodrigues × Isabel Rodrigues ; 1676, Canhas ; 170363 ; Neither spouse has a Jardim parent. ; r2-folios, r2-silvacoelho
Manuel Rodrigues × Isabel Rodrigues ; 1677, Canhas ; 170371 ; Neither spouse has a Jardim parent. ; r2-folios, r2-silvacoelho
Manuel Rodrigues × Isabel Rodrigues ; 22 Oct 1679, Canhas ; 170382 ; Neither spouse has a Jardim parent. ; r2-folios, r2-silvacoelho
Manuel Rodrigues × Isabel Rodrigues ; 1686, Ponta do Sol ; 602679 ; Neither spouse has a Jardim parent. ; r2-silvacoelho
Manuel Rodrigues × Isabel Rodrigues ; 1689, Ponta do Sol ; 602717 ; Neither spouse has a Jardim parent. ; r2-silvacoelho
Manuel da Silva × Isabel Rodrigues ; 23 May 1727, Canhas ; 169906 ; Groom is son of Salvador da Silva; bride is daughter of Manuel Fernandes Rocha. ; r2-silvacoelho
Manuel da Silva × Isabel Rodrigues ; 30 Sep 1720, Ponta do Sol ; 602336 ; Groom is a widower and son of Domingos Fernandes; bride is daughter of Pascoal Rodrigues. ; r2-silvacoelho, r2-pds-bapt
Manuel da Silva × Isabel Rodrigues ; 10 Jul 1708, Ponta do Sol ; 602168 ; The bride's parents differ. ; r2-pds-bapt
'''.replace("Francisco Rodrigues Jardim's namesakes: ",''))
pages['coelho']=('Coelho and Isabel da Silva lines','''
Anna Pitta Betencourt, wife of Manoel Coelho, daughter of Francisco Vieira and Anna Pitta Betencourt ; died 27 Jul 1865 aged 72, Canhas ; 42929 ; Wrong husband. Death no. 42, image 22. ; r2-coelho-deaths, r2-deaths
Anna Pitta, widow of Manoel Cabral ; died 25 Mar 1868, Canhas ; 42932 ; Wrong husband. Death no. 12, image 9. ; r2-coelho-deaths, r2-deaths
Brás Fernandes × Isabel Rodrigues ; 1671, Ponta do Sol ; 602553 ; Wrong wife, and too late. ; r2-braz
Manuel Gonçalves Alho × Domingas Gonçalves ; 10 Sep 1696, Canhas ; 169544 ; Groom is son of Manuel Gonçalves Alho and Inês Martins, so he is not the man who married Isabel Rodrigues in 1697 (169556). ; r2-alho
José Coelho × Maria da Silva ; 27 Jan 1825, Canhas ; 168163 ; Other parents. Ours married on 5 Mar 1832 (167603). ; result-isabel, r2-deaths
Maria da Silva, widow of José Coelho, daughter of João Gomes and Maria da Silva ; died 7 Oct 1870 aged 71, Canhas ; 5992 ; Her parents match the 1825 couple above, not ours. Death no. 79, image 43. ; r2-deaths
António, son of Isabel da Silva ; baptised 28 Jun 1861, Canhas ; 159335 ; The grandparents differ, so he is not Isabel's child. ; result-isabel
Francisco, son of Isabel da Silva ; baptised 20 May 1886, Canhas ; 162462 ; The grandparents differ, so he is not Isabel's child. ; result-isabel
''')
pages['pita']=('Pita line','''
Manuel Rodrigues Baeta × Juliana Pita ; 1825, Canhas ; 168161 ; The grandparents named in an 1861 baptism rule this couple out. ; r2-audit-maria
Manuel Rodrigues Baeta × Ana Gonçalves ; 1807, Canhas ; 167234 ; The grandparents named in an 1861 baptism rule this couple out. ; r2-audit-maria
Simão da Costa de Novais × Isabel Fernandes ; 1599, Ponta do Sol ; 602942 ; The husband's name does not fit. ; result2-pita
Diogo Martins × Inês Gonçalves, of Caniço ; Apr 1581, Ponta do Sol ; 602846 ; Wrong husband for the Inês Gonçalves sought. ; r2-vieira1616
André Fernandes × Guiomar Afonso ; 1580, Ponta do Sol ; 602837 ; Wrong wife. Index only. ; r2-vieira1616
André Fernandes × Maria Martins ; 1595, Ponta do Sol ; 602906 ; Wrong wife. Index only. ; r2-vieira1616
Diogo, son of Diogo Martins and Inês Gonçalves ; baptised 6 May 1583, Ponta do Sol ; 23990 ; Not Diogo Fernandes Pita the elder: other parents. Image 32. ; r2-pita-bapt1
Diogo, son of Bento Gonçalves and Margarida Rodrigues ; baptised 31 Jul 1585, Ponta do Sol ; 23990 ; The same. Image 37. ; r2-pita-bapt1
Diogo, son of Diogo Afonso and Guiomar Fernandes ; baptised 11 Apr 1595, Ponta do Sol ; 23990 ; The same. Image 103. ; r2-pita-bapt1
Diogo, son of Diogo Lourenço and Barbora Dias ; baptised 19 May 1598, Ponta do Sol ; 23990 ; The same. Image 123. ; r2-pita-bapt1
Diogo, son of António Gonçalves and Francisca Rodrigues ; baptised 16 Aug 1598, Ponta do Sol ; 23990 ; The same. Image 126. ; r2-pita-bapt1
''')
pages['gaspar']=('Gaspar line','''
José da Silva de Gaspar × Maria de Jesus ; 1821, Ponta do Sol ; 600029 ; Groom is a widower and son of António; bride is daughter of Manuel de Canha. ; result-gaspar, r2-gaspar-gen2
José da Silva × Maria de Jesus ; 1814, Ponta do Sol ; 600538 ; Other parents. The couple lived in Lombada. ; r2-gaspar-gen2
José da Silva Banano × Maria de Jesus ; 1815, Ponta do Sol ; 600567 ; Other parents. The couple lived in Lombada. ; r2-gaspar-gen2
José da Silva × Maria da Conceição ; 1823, Ponta do Sol ; 600089 ; Other parents. The couple lived in Lombada. ; r2-gaspar-gen2
Domingos Gonçalves × Ana Fernandes ; 1624, Canhas ; 170559 ; Wrong wife. Ours married Ana Gomes in 1635 (170602). ; result2-gaspar
Manuel Lopes × Maria Rodrigues ; 1661, Canhas ; 170262 ; Wrong wife for Manuel Lopes senior. ; result2-gaspar
Manuel Fernandes × Ana da Silva ; 1644, Canhas ; 170174 ; Too late to have a son marrying in 1657. ; r2-rbrava
Bartolomeu de Bairos × Isabel da Silva ; 1707, Canhas ; 169692 ; A later man of the same name. ; r2-rbrava
Bartolomeu de Bairos × Maria da Silva ; 1740, Canhas ; 170107 ; A later man of the same name. ; r2-rbrava
António de Azevedo Souto Maior × Catarina Homem ; 1617, Calheta ; 126550 ; From Lisbon, with another wife. Not our António de Florença. ; r2-florenca
Belchior Gomes × Catarina Rodrigues ; 1611, Estreito da Calheta ; 179242 ; Wrong wife. Ours married Maria Afonso. Index only. ; r2-florenca
Álvaro Rodrigues × Maria Lopes ; 1569, Ponta do Sol ; 602744 ; Wrong wife. Ours married Maria Rodrigues. ; r2-florenca
Sebastião Henriques × Catarina Gonçalves ; 1610, Canhas ; 170511 ; Not a brother: his mother is Ana Henriques, of the Sé, Funchal. ; r2-sardinha
''')
pages['luz']=('Luz line','''
António Vieira da Luz × Josefa Rodrigues ; 1806, Ponta do Sol ; 600327 ; Groom is a widower, son of Francisco Vieira da Luz and Antónia da Silva de Barros. ; r2-luz1807, result2-luz-isabel
Nazário Vieira da Luz × Antónia dos Santos ; 1791, Ponta do Sol ; 600613 ; Different father. ; result2-luz-isabel
António Vieira da Luz × Maria de Jesus ; 1802, Ponta do Sol ; 600218 ; Different father, says result2-luz-isabel. r2-luz1807 notes that the entry runs on to a page it did not view. ; result2-luz-isabel, r2-luz1807
João Vieira da Luz × Josefa da Silva ; 1807, Canhas ; 168529 ; Different father. ; result2-luz-isabel
Estêvão Vieira da Luz × Maria Gonçalves ; 1811, Canhas ; 167340 ; Different father. ; result2-luz-isabel
Manuel Vieira × Vitória da Silva ; 1807, Canhas ; 168518 ; Not a sibling of the 1807 groom: other parents. ; r2-luz1807
Francisco Vieira da Luz × Maria da Silva ; 1785, Canhas ; 169101 ; Not a sibling: son of Francisco Vieira da Luz. Also rejected as the Isabel line's couple. ; r2-luz1807-bapt, r2-luz1807, result-isabel
Francisco Vieira da Luz × Antónia da Silva Vieira ; 1787, Canhas ; 169144 ; Not a sibling: other parents. ; r2-luz1807
Manuel Vieira da Luz × Isabel Pita ; 1787, Canhas ; 169145 ; Not a sibling: son of Francisco Vieira da Luz. ; r2-luz1807-bapt, r2-luz1807
Filipe Vieira × Antónia da Silva ; 1809, Canhas ; 167292 ; Not a sibling: son of José Vieira and Ana Pita. ; r2-luz1807-bapt, r2-luz1807
Maria da Luz × António Rodrigues Moreno ; 1788, Canhas ; 169185 ; Not a sibling: daughter of João de Gouveia. ; r2-luz1807-bapt, r2-luz1807
Maria Vieira da Luz × Manuel dos Ramos ; 1817, Ponta do Sol ; 599839 ; Not a sibling: other parents. ; r2-luz1807
Antónia Gonsalves, widow of Francisco Vieira da Luz ; died 31 Mar 1867, Canhas ; 42931 ; Wrong wife. Ours married Ana de Jesus. Death no. 15, image 11. ; r2-deaths
Pedro de Ponte × Inês de Azeredo ; 1600, Canhas ; 170483 ; The groom sought is Manuel de Ponte. Inês is not a sister of Maria de Azeredo, though they may be cousins. ; result-luz, r2-sardinha
António de Azeredo × Maria Gonçalves ; 1597, Canhas ; 170481 ; Not a brother of Maria de Azeredo: son of Pedro Afonso de Azeredo. May be a cousin. ; r2-sardinha
José Pereira × Maria Vieira ; 1780, Canhas ; 169017 ; Other parents or spouse. ; result-luz
Manuel Rodrigues × Maria Rodrigues ; 1669, Canhas ; 170309 ; Other parents or spouse. ; result-luz
Manuel Rodrigues × Maria Rodrigues ; 1678, Canhas ; 170373 ; Other parents or spouse. ; result-luz
Manuel Nunes × Maria de Gouveia Barreto ; 1684, Canhas ; 170410 ; Other parents or spouse. ; result-luz
''')
pages['slavery']=("Maria and the Amil household",'''
Maria, the "molatinha" of the 1693 will ; died 27 Jan 1704, Canhas ; 5094 ; Not Manuel de Amil's mother, who was already dead by February 1693. Image 0128. ; r2-will-candelaria
Felícia dos Santos × António da Silva ; 1696, Canhas ; 169548 ; Not our Felícia dos Santos: other parents. ; r2-will-candelaria
''')
ne=[('Rival marriages for a couple in the tree','''
João Coelho × Ana Pita ; 12 Jan 1818, Canhas ; 167918 ; Groom is son of João Coelho and Antónia da Silva. Reports reject it for the 1819 couple (167982), but 1819 is itself only Probable. ; r2-coelho-gen3
João Coelho × Ana Pita ; 30 Nov 1820, Canhas ; 168023 ; The same groom, remarrying. The kinship note does not decide between 1819 and 1820. ; r2-dispensas, r2-coelho-gen3
Francisco Vieira Nunes × Maria da Silva ; 1808, Canhas ; 167254 ; Rival for 1802 (168400). Not excluded. ; result-isabel
Francisco Nunes × Isabel da Silva ; 1775, Canhas ; 168913 ; One of two candidates. The grooms are father and son, so the Nunes side is shared. ; r2-dispensas, result-isabel
Francisco Nunes × Isabel da Silva ; 1779, Canhas ; 168995 ; The other candidate. ; r2-dispensas, result-isabel
Francisco da Silva × Maria Vieira ; 1773, Canhas ; 168867 ; Rival for 1761 (168653), which the tree uses. ; result-luz, result2-luz-isabel
Francisco Gonçalves × Maria Gonçalves ; 1662 or 1673, Arco da Calheta ; 98724, 98834 ; The tree cites both. Either may be the right marriage. ; r2-castanho, r2-madalena
António Rodrigues × Isabel Rodrigues ; 30 Oct 1673, Ponta do Sol ; 602572 ; Groom is son of André Lopes. Rejected for the 1662 couple; still a rival for another couple of these names. ; r2-alho, r2-silvacoelho
António Rodrigues × Isabel Rodrigues ; 26 Oct 1692, Ponta do Sol ; 601997 ; Bride is daughter of Pedro Gonçalves Salgado and Isabel Rodrigues. ; r2-silvacoelho, r2-pds-bapt
António Rodrigues da Costa × Isabel Rodrigues ; 23 Sep 1703, Ponta do Sol ; 602109 ; The bride is a widow. ; r2-silvacoelho, r2-pds-bapt
[...] Rodrigues × Madalena Rodrigues ; 1628, Ponta do Sol ; 603113 ; Unread rival. ; r2-silvacoelho
Amaro Martins × Isabel Rodrigues ; 25 Jul 1648, Ponta do Sol ; 603254 ; The only entry with these names, but early for grandparents of a man marrying in 1754. ; r2-silvacoelho, r2-pds-bapt
'''),('Candidates nobody has confirmed','''
Inácio Vieira × Maria Rodrigues ; 1670, Ponta do Sol ; 602546 ; Probable as the couple in the tree. The scan is almost unreadable. ; r2-inacio
Pedro da Silva de Azeredo × Domingas Fernandes ; 1666, Canhas ; 170292 ; Candidate, not checked. ; result2-luz-isabel
João da Silva × Maria Gonçalves (two couples on one day) ; 1745, Canhas ; 169340, 169341 ; Possible. Nothing chooses between them. ; result-pita
Domingos Dias × Maria da Silva ; 1699, Canhas ; 169586 ; Possible. ; result-pita
José Gonçalves × Ana da Silva ; 21 Jan 1773, Canhas ; 168857 ; Possible as Vicente's parents. "Pita" is missing. ; r2-dispensas
Manuel Gonçalves "Miudeiro" × Maria da Candelária ; 1660, Canhas ; 170250 ; Possible. The 1757 entry says "Panasco". ; r2-dispensas
Francisco Gonçalves × Isabel de Ponte ; Jan 1585, Ponta do Sol ; 602861 ; The groom's surname and father do not fit, but she could have remarried. ; r2-deponte
Bento Henriques × Maria Fernandes ; 1583, Ponta do Sol ; 602853 ; Nothing ties him to our Bento. ; r2-sardinha
Gregório Sardinha × Isabel Fernandes ; 1602, Canhas ; 170486 ; Son of Manuel Sardinha and Maria Álvares. No link to Sebastião shown. ; r2-sardinha
Sebastião Fernandes, blacksmith × Antónia Fernandes ; 20 Jun 1578, Ponta do Sol ; 602814 ; Could be a first marriage of ours. ; r2-sardinha, r2-simao
Sebastião Fernandes, shoemaker × Maria F[...] ; 1593, Ponta do Sol ; 602899 ; Could be a first marriage of ours. ; r2-sardinha, r2-simao
Mecia Gonçalves, wife of a Sebastião ; buried 22 Jul 1598, Canhas ; 2195 ; Possible first wife of Sebastião Fernandes. The surname is overwritten. Folio 55v. ; r2-leads1600
Gonçalo Afonso × Ana Afonso ; 25 Oct 1574, Ponta do Sol ; 602787 ; Possible. Common names. ; r2-sardinha
António Ferreira × Inês Gonçalves ; Jun 1585, Ponta do Sol ; 602863 ; Fits only if an unclear word reads "António F". ; r2-vieira1616
João Garcês × Maria Vieira ; 1593, Madalena do Mar ; 230092 ; Probably not ours: first name and surname conflict. Catalogue only. ; r2-vieira1616
Simão Vieira × Maria dos Anjos ; 1670, Ponta do Sol ; 602547 ; Not read, and looks too late. ; r2-simao
Francisco Rodrigues × Maria Alves ; 1597, Ponta do Sol ; 602923 ; Lead, not read. ; r2-alho
Afonso Gonçalves × Maria Francisca ; 1584, Ponta do Sol ; 602856 ; The wife's name does not match 170492. Not taken. ; r2-alho
João de Abreu × Luzia Martins ; 1651, Campanário ; 157550 ; The bride's name differs. Not taken. ; r2-rbrava
João Rodrigues × Maria Pita de Mendonça ; 11 Jan 1662, Ponta do Sol ; 602528 ; Possible as Amaro's parents. ; r2-gouveia, r2-madalena
Bartolomeu Fernandes × Violante Rodrigues ; Jul 1559, Ribeira Brava ; 316334 ; Names only, in another parish. ; r2-gouveia
João Rodrigues × Maria Gonçalves ; 13 Jun 1691, Arco da Calheta ; 98920 ; Lead, not accepted. ; r2-castanho
Baltazar de Sousa × Madalena da Costa ; 24 Nov 1622, Calheta ; 126608 ; Possible as the 1657 groom's parents. Rests on a doubtful reading. ; r2-calheta
Francisco Pires × Antónia Dias ; 19 Jan 1615, Calheta ; 126533 ; Possible as Catarina's parents. ; r2-calheta
Margarida Simoa × Francisco Vieira ; 1607, Arco da Calheta ; 98547 ; An earlier marriage of ours, or a namesake. Index only. ; r2-florenca
António de Florença de Azevedo × Joana Rodrigues de Abreu ; 1616, Arco da Calheta ; 98609 ; Not our couple. Kinship is likely but not shown. ; r2-florenca
Francisco Fernandes × Maria Álvares ; chapel, 1595 ; 2761998 ; Could be the parents of Filipe Rodrigues. ; r2-notarial
Ana Gonçalves, daughter of Álvaro Afonso ; chapel, 1637 ; 2762025 ; Common names. ; r2-notarial
Manuel Lopes × Madalena Delgada ; 6 Apr 1636, Canhas ; 170609 ; Grandparents in an outside file. Her parents, Lucas Delgado and Margarida Lopes, have the same names as a couple in the tree. ; r2-habilitacoes
Manuel Rodrigues Garcês (groom's name follows the entry) × Manuel Dias's rival ; 1659, Canhas ; 170245 ; X ; result-luz
'''),('Rejected without a stated reason','''
João da Silva × Maria da Silva ; 1776, Canhas ; 168948 ; Rejected; the report gives no reason. ; result-gaspar
João da Silva × Maria da Silva (two entries) ; 1787, Canhas ; 169162, 169163 ; The same. ; result-gaspar
João da Silva × Maria Vieira ; 1777, Canhas ; 168974 ; The same. ; result-gaspar
Manuel da Silva × Maria Gonçalves ; 1707, Canhas ; 169700 ; The same. ; result-gaspar
Manuel Rodrigues × Maria Gonçalves (four entries) ; 1706, 1714, 1722 and 1727, Canhas ; 169679, 169743, 169839, 169910 ; The same. ; result-gaspar
Manuel Rodrigues de Gregório × Maria Gonçalves ; 1727, Canhas ; 169900 ; The same. ; result-gaspar
António da Silva × Francisca de Jesus ; 1826, Canhas ; 168193 ; The same. ; result-pita
António Rodrigues Baeta × Maria Gonçalves ; 1792, Canhas ; 169268 ; The same. ; result-pita
Francisco Fernandes × Domingas de Ponte ; 1770, Canhas ; 168813 ; The same. ; result-pita
Francisco Vieira × Maria da Silva ; 1792, Canhas ; 169260 ; The same. Rival for 1802. ; result-isabel
Francisco Vieira × Maria da Silva ; 1819, Canhas ; 167956 ; The same. Rival for 1802. ; result-isabel
Francisco Vieira da Luz, other marriages ; 1698, 1736, 1749 and 1775, Canhas ; 169571, 170056, 169399, 168917 ; Called unconnected, without evidence. ; result-luz
'''),('Claims and families with no link shown','''
Gonçalo Pita × Isabel de Carvalho, as António Pita's parents ; 20 Sep 1551, Funchal ; 602760, 558743 ; Rejected: the names were added to the 1571 entry later. The 1551 entry names no parents, so nothing ties this couple to ours. ; r2-pita-goncalo, r2-funchal
Manuel Nunes × Maria Pita ; 1569, Ponta do Sol ; 602749 ; Bride is daughter of Diogo Afonso and Mecia Fernandes. No link shown. ; result2-pita, r2-pita-bapt1
Francisco Fernandes × Maria Pita ; 1658, Ponta do Sol ; 602504 ; From Clode's "Pita Fernandes" family. Not read. ; r2-noronha-pita
João Pita × Isabel Fernandes ; 1633, Ponta do Sol ; 603143 ; Probably Maria Pita's parents. Link to our Diogo unknown. ; r2-noronha-pita
Baltasar Fernandes × Maria André ; late 1500s, Ponta do Sol ; - ; Head of the same printed family. ; r2-clode, r2-noronha-pita
Diogo, parents left blank ; baptised 2 Feb 1592, Ponta do Sol ; 23990 ; Cannot be used either way. Image 77. ; r2-pita-bapt1
Pitas in Funchal marriages ; before 1650, Funchal ; 559117, 559572, 561176, 491567 ; No link shown. ; r2-funchal
Manuel Fernandes Barreto × Maria Gonçalves ; 1587, Funchal ; 560668 ; His parents had lived near Ponta do Sol. Scan not read. ; r2-funchal
João Barreto × Isabel de Amil, as António Barreto's grandparents ; 1661 or 1662, Canhas ; 170271 ; The names were squeezed in between the lines later. ; r2-will-amil
João Barreto de Amil's household ; 1656, Ponta do Sol ; 602489 ; They enslaved Maria. Manuel de Amil's father is unknown, so do not attach the family. ; r2-will-amil, r2-will-candelaria
Pedro Dias de Gouveia ; before 1606, Canhas ; - ; Printed genealogy. No link to Inácio de Gouveia. ; r2-noronha-pita, r2-clode
Canha and Berenguer families ; 1630, Canhas ; 2858909 ; Dowry deed. The report says "Not ancestors". ; r2-notarial
Joaquina Gonçalves, daughter of Francisco Vieira Chá-Chá ; passport, Jan 1889 ; 780005 ; Possible relative. ; r2-emigrants
João Coelho de Vera Cruz ; passport, Apr 1890 ; 781326 ; Possible nephew of an ancestor. ; r2-emigrants
Manuel Vieira "Chá Chá", son of Joaquim ; passport, Mar 1896 ; 783914 ; Link unknown. ; r2-emigrants
Namesakes in the 1865-1870 deaths: 1866 no. 34; 1867 nos. 12 and 13; 1868 no. 25; 1869 no. 35; 1870 nos. 2, 7 and 69 ; 1866-1870, Canhas ; 42930, 42931, 42932, 42933, 5992 ; Same names, not identified. The report lists each one. ; r2-deaths
Files at the Torre do Tombo: Vogado 1769, Abreu Lisboa 1765, Bettencourt Vilela 1747, Lopes da Silva 1745 ; 1745-1769 ; - ; No link found. The report gives each file's ID. ; r2-habilitacoes
Files for Freitas Barreto 1682, Maria Coelho 1611, Catarina Luísa de Meneses, Tavares Pita 1757 ; 1611-1757 ; - ; Same surnames, other places. ; r2-habilitacoes
''')]
def fix(s): return '\n'.join('Manuel Dias × Isabel Rodrigues ; 1659, Canhas ; 170245 ; The groom is "de Azeredo", not "dos Anjos". A byname alone is weak evidence. ; result-luz' if l.startswith('Manuel Rodrigues Garcês (g') else l for l in s.splitlines())
rep=set(f[:-3] for f in os.listdir(R+'research/reports'))
people={f:open(R+'people/'+f).read() for f in os.listdir(R+'people') if f.endswith('.md') and f!='carlos-vieira.md'}
A='https://arquivo-abm.madeira.gov.pt/descriptions/'; lookup={}; clash={}
def table(rows,page,st):
    o='| Who | When and where | Record | Why | Report |\n|---|---|---|---|---|\n'
    for w,d,r,y,rp in rows:
        ids=[] if r=='-' else r.split(', ')
        for i in ids:
            lookup.setdefault(int(i),[]).append((w,page,st))
            u=[f for f,t in people.items() if re.search(r'(?:marriage_record|parent_records):.*\b'+i+r'\b',t)]
            if u: clash[i]=(w,u)
        for x in rp.split(', '): assert x in rep,x
        o+=f"| {w} | {d} | {', '.join(f'[{i}]({A}{i})' for i in ids) or 'none given'} | {y} | {', '.join(f'[{x}](../research/reports/{x}.md)' for x in rp.split(', '))} |\n"
    return o
nd=0;idx=[]
for k,(t,s) in pages.items():
    rows=parse(s); nd+=len(rows)
    open(O+k+'.md','w').write(f'# Ruled out: {t}\n\nEach row was rejected because of what a record or its catalogue entry says. "Ours" means the person in the tree.\n\n'+table(rows,k,'ruled out'))
    idx.append((k,t,len(rows)))
nn=0;b='# Not established\n\nThese people may still be family. Nobody has shown that they are, and nobody has shown that they are not. Do not add them to the tree without new evidence.\n'
for t,s in ne:
    rows=parse(fix(s)); nn+=len(rows); b+=f'\n## {t}\n\n'+table(rows,'not-established','not established')
open(O+'not-established.md','w').write(b)
r=f'''# People ruled out

Check here before you search. These people look like family because the names match, but they are not in the tree.

- **Ruled out ({nd} entries):** a record shows this is another person or couple.
- **[Not established](not-established.md) ({nn} entries):** rivals, unread leads and claims with no proof. They may still be family.

| Page | Entries |
|---|---|
'''+''.join(f'| [{t}]({k}.md) | {n} |\n' for k,t,n in idx)+f'''| [Not established](not-established.md) | {nn} |

## In the tree, but wrong for one link

These couples are family. A report rejected them only as the answer to a different question.

| Record | In the tree as | Not |
|---|---|---|
| [169558]({A}169558) | Manuel Gonçalves Alho × Francisca Fernandes, 1697 | The Manuel Gonçalves Alho who married Isabel Rodrigues that year ([169556]({A}169556)) |
| [169593]({A}169593) | Manuel Vieira × Maria Rodrigues, 1700 | The Manuel Vieira who married in 1701 |
| [169644]({A}169644) | Inácio Vieira × Isabel Vieira, 1704 | The parents of the man who married in 1701 |
| [170586]({A}170586) | Filipe Rodrigues × Ana Gomes, 1630 | The Ana Gomes who married Domingos Gonçalves in 1635 |
| [602782]({A}602782) | Álvaro Rodrigues × Catarina Rodrigues, 1573 | The Álvaro Rodrigues who married Maria Rodrigues |
| [170336]({A}170336) | Manuel Lopes × Isabel da Silva, 1673 | Rejected in result2-gaspar, then accepted as Probable in r2-notarial |

Two more names cause confusion. Augusta Pita, born 1912 ([2603930]({A}2603930)), is Antónia Pita's sister, not Augusta Vieira. João Rodrigues Castanho's 1740 marriage ([170097]({A}170097)) is the same man marrying again, not a rival.

## Add an entry

Give the name, date, place, record link, reason and report. Use a "ruled out" page only when a record contradicts the match. Otherwise use [Not established](not-established.md).

## Find a record number

| Record | Who | Page |
|---|---|---|
'''+''.join(f'| {i} | {w} | [{st}]({p}.md) |\n' for i,v in sorted(lookup.items()) if i not in (23990,5992,5094,2195,42929,42930,42931,42932,42933) for w,p,st in v)
open(O+'README.md','w').write(r)
print(nd,nn,len(lookup)); print('clash',clash)
print('dup',[(i,v) for i,v in lookup.items() if len({x[2] for x in v})>1])
