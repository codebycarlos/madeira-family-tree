# Climb round 2, share 22 (31 December 2026)

Every 32nd person with an unknown parent, from index 21 (311 such pages, ten people). Result: one new line to add, all of it Probable. Record links are https://arquivo-abm.madeira.gov.pt/descriptions/ID.

## New: Isabel de Ponte's parents are very likely the couple of 1600

Climb 30 left the 1600 marriage [170483](https://arquivo-abm.madeira.gov.pt/descriptions/170483) unjoined, because the groom is Pedro (Pero) de Ponte and the 1631 entry says Manuel. A third Canhas entry, not used for this before, sides with Pedro.

| Record | Scan read | What it says |
|---|---|---|
| [170483](https://arquivo-abm.madeira.gov.pt/descriptions/170483), October 1600 | Yes | Pero de Ponte, son of Diogo de Ponte and Margarida Fernandes (both dead), marries Inês de Azeredo, daughter of Pero Afonso (dead) and his wife Inês Fernandes |
| [170547](https://arquivo-abm.madeira.gov.pt/descriptions/170547), 17 February 1621, lower entry | Yes, names enlarged | The bride is Maria de Ponte, "filha de P.o de Ponte e de Inês de Azeredo sua mulher defunta" |
| [170588](https://arquivo-abm.madeira.gov.pt/descriptions/170588), October 1631 | Yes, enlarged | Isabel de Ponte, daughter of "M.el de Ponte" and Inês de Azeredo, both dead |

So Pedro de Ponte and Inês de Azeredo were a real couple with a daughter, and Inês was dead by 1621. No marriage of a Manuel de Ponte to an Inês de Azeredo turned up. The 1631 entry does read "M.el", so this is a conflict in the sources: most likely the priest wrote the wrong first name after Pedro had died.

### Proposed links

| Person | Father | Mother | Grade |
|---|---|---|---|
| isabel-de-ponte-m1631 | Pedro (Pero) de Ponte, in place of Manuel de Ponte | Inês de Azeredo (unchanged) | Father Probable |
| ines-de-azeredo-parent-m1631 | Pero Afonso (new) | Inês Fernandes (new) | Probable |
| Pedro de Ponte (new) | Diogo de Ponte (new) | Margarida Fernandes (new) | Probable on this line (the scan proves them for Pedro) |

- Pedro's marriage: Inês de Azeredo, 1600, 170483.
- Sister of Isabel: Maria de Ponte, married Filipe Rodrigues in 1621 (170547). `filipe-rodrigues-m1630` already cites that entry.
- [170481](https://arquivo-abm.madeira.gov.pt/descriptions/170481) (1597) is indexed as the marriage of António de Azeredo, whom r2-sardinha reads as a son of the same Pero Afonso and Inês Fernandes. Not reread.
- Do not merge this Pero Afonso with `pedro-afonso-m1574`, who married Beatriz Rodrigues.
- r2-deponte says Diogo de Ponte and Margarida Fernandes were formerly of Seixal. No marriage of either older couple turned up in the catalogue search (entries before 1660 and 1620).
- What would settle the father: the baptism of Isabel (about 1601 to 1615) or the burial of Pedro or Inês.

## Other people: nothing new

| Person | Tried (new angle: whole-record API search, which covers chapels, orphan inventories and other parishes) | Outcome |
|---|---|---|
| antonia-dias-parent-m1624 | "Antónia Dias" and "Gonçalo Lopes Antónia Dias" before 1660 | Many marriages of other Antónia Dias, no Lopes couple. Chapel hits not opened |
| bartolomeu-or-domingos-ferreira... (Francisco Ferreira de Azevedo) | His name and "Francisco Ferreira Maria de Ponte" | No couple. The Francisco Gonçalves de Azevedo of Porto do Moniz (married 1729) is another man |
| fernao-vieira-parent-m1599 | "Fernão Vieira" and with "Isabel", before 1700 and 1660 | Chapel and family-archive hits only. None opened or shown to be him |
| inacio-de-gouveia-parent-m1701 | "Inácio de Gouveia" before 1760 | Only the Canhas marriages already known for this parish (170445, 169663, 169711) and namesakes elsewhere. No parents |
| joao-delgado-parent-m1602 | "João Delgado", "Catarina Álvares Delgado" before 1660 | Lead below |
| manuel-vieira-da-levada-parent-m1695 | "Vieira da Levada", "Manuel Vieira Maria da Luz levada" | Nothing on him |
| maria-fernandes-parent-m1688 | "João Rodrigues Maria Fernandes Canhas" before 1672 | Nothing |
| maria-rodrigues-parent-m1704 | "Inácio Vieira" and with "Maria Rodrigues" | Only 1670, [602546](https://arquivo-abm.madeira.gov.pt/descriptions/602546), already worked and nearly unreadable |
| vitoria-rodrigues-parent-m1619 | "Vitória Rodrigues" and with "Manuel Fernandes" | No marriage, will or chapel of hers |

### Lead for João Delgado (not a link)

The catalogue has two Delgado chapels of Madalena:

- [2763306](https://arquivo-abm.madeira.gov.pt/descriptions/2763306): Joana Rodrigues, wife of Vicente Delgado of Madalena (1595 file).
- [2762023](https://arquivo-abm.madeira.gov.pt/descriptions/2762023): Diogo Delgado, son of Vicente Delgado, will of 1571. A João Delgado is the heir who signs for the chapel. The file is withdrawn from consultation because of its condition.

Nothing says this João Delgado is the one who married Catarina Alves. Genealogy of the Delgados of Madalena might connect them.

## Limits

- No web, Inquisition, passport or dispensation search outside the Madeira catalogue.
- The Canhas mixed book (42120) and early baptism books were not paged through. They are the best chance for the Ponte burials.
- About 30 API requests, at least 2 seconds apart, no errors. One image fetched: [170616](https://arquivo-abm.madeira.gov.pt/descriptions/170616), which is an unrelated Francisco de Ponte of Madalena.
