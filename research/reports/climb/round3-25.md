# Climb, round 3, share 25

Every 32nd person with an unknown parent, from index 24, sorted by id (330 such pages; 10 people): antonia-francisca-parent-m1647, bartolomeu-fernandes-parent-m1598, domingos-lopes-parent-m1603, goncalo-anes-parent-m1569, isabel-rodrigues-or-maria-da-silva-parent-m1693, luzia-goncalves-parent-m1719, manuel-pires-m1569, maria-fernandes-grandparent-m1751, maria-parent-m1621, pedro-goncalves-m1571.

Result: **no new parent link.**

## New reading

[316334](https://arquivo-abm.madeira.gov.pt/descriptions/316334), Ribeira Brava, Liv. 389, f. 25 v., 1559: Bartolomeu Fernandes x Violante Rodrigues. Earlier reports only held the title. I read the scan (`research/scans/1416/0055.jpg`, heavy bleed-through). A priest, Manuel Rodrigues, clérigo of the church of São Vicente of the vila, received the couple; banns were read on three Sundays; witnesses include Diogo Dias Delgado and others, all residents of the vila. **No parents are named for either party.** The marriage stays Possible as the 1598 Bartolomeu Fernandes (dead by 1598).

## Searches tried (API, all-fields, before 1780, 1 request per 2.5 s)

| Person | Search | Result |
|---|---|---|
| bartolomeu-fernandes-parent-m1598 | "Bartolomeu Fernandes Camacho"; "Violante Rodrigues"; "Guiomar Camacha" | Only 524323 (Ribeira Brava 1629, Bartolomeu Fernandes Camacho x Isabel Rodrigues): another couple. Guiomar Camacha hits are her own 1598 marriage (602930), her son's 1624 entry (603102, parents Tomé Rodrigues and Guiomar Camacha) and unrelated women |
| goncalo-anes-parent-m1569 | "Gonçalo Anes ferreiro" | Funchal marriages (558534 caldeireiro 1547, 558989 witness "Gonçalo Anes, albardeiro", 560604 father of Francisco Ferreira, wife Maria Gil, Calheta 1585). Nothing places a Ponta do Sol blacksmith. Not linked |
| pedro-goncalves-m1571 / margarida de Góis | "Margarida de Gois Pero Gonçalves" | One irrelevant hit |
| antonia-francisca-parent-m1647 | "Antonia Francisca Calheta viuva" | Only chapel and lawsuit noise. 230118 (Madalena do Mar 1616) is catalogue-only with no scan (HasDigitalRepresentation false), so it cannot be read |
| domingos-lopes-parent-m1603 | "Domingos Lopes Mecia" | No marriage; only chapel noise. Canhas book 2195 holds the 1592-1639 marriages and burials |
| manuel-martins / luzia-goncalves-parent-m1719 | "Luzia Gonçalves Manuel Martins" | Nothing |
| Web | "Guiomar Camacha", "Tomé Rodrigues Tinoco", Bartolomeu Fernandes with Violante Rodrigues | No page names them. The Vinculum database has a Tomé Rodrigues (before 1624), an institutor with Leonor Rodrigues: a different wife, no tie shown |

Not retried (settled in earlier reports): 169759 (read in round 3: João Gonçalves, son of Manuel Gonçalves and Isabel Rodrigues, x Maria Fernandes, daughter of Manuel da Silva and Maria Fernandes; not linked because of dates), 170548, 602757, 602747, 169510.

## Still open

- Ponta do Sol baptism books 23990 and 44085 and Canhas burial book 2195 (f. 51-79 v.) have not been paged for Rodrigo Anes, Domingos Lopes or Mécia Fernandes. Burials may not name parents.
- The 1598 father of Tomé Rodrigues Tinoco (602930) is under a blue blot, not recovered.
- Arco da Calheta registers for António Francisco (the 1647 entry 98461 has no scan online).
- Note for the maintainers: `scripts/img.py` returns nothing for 316334 (the entry has no digital objects of its own; use the parent book's images, here `research/scans/1416`).
