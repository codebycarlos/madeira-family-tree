# Round 6, share 28

31 December 2026. Share: every 32nd person with an unknown parent, from index 27 of 339 ids.

## Proposed links

| Person | Proposed | Grade | Record |
|---|---|---|---|
| isabel-gomes-m1598 | Father: Estêvão G[surname unread], dead by November 1598 | Probable (partial name, one reading) | [603983](https://arquivo-abm.madeira.gov.pt/descriptions/603983) |

## Isabel Gomes: 603983 reread

Book 48721, file `042.jpg` (f. 42), Ponta do Sol, 6 November 1598, last entry on the page:

> a Cosmo Dias f.o de Lourenço Dias e de sua mãi Barbora [...] com Isabel Gomes f.a de estevo g[...] e de sua mãi [...] ia defuntos moradores nesta freguesia

- "estevo" is clear. Round 3 gave "Estêvão or Domingos".
- The word after it starts with g. It may be "Gomes", which would fit the bride's name, but the letters are not readable, so no surname is given.
- The mother's name, at the start of the last line, is too faint to read.
- "ia defuntos": both of the bride's parents were dead.
- `042v.jpg` holds the end of the entry (banns, witnesses) and names nobody else in the family.
- The only Estêvão in the saved Ponta do Sol index before 1600 is [602858](https://arquivo-abm.madeira.gov.pt/descriptions/602858) (1584, Estêvão Gonçalves and Domingas Fernandes). A daughter of that marriage would be 14 at most in 1598, so it is not linked.
- An archive title search for "Estevão Gomes" before 1700 found no marriage of an Estêvão Gomes.

## Bartolomeu Ribeiro: bleed-through removal on 602498

New angle: subtract the mirrored other side of the leaf. Book 48722, `0013.jpg` (f. 10 v.) minus the flipped `0012.jpg`, registered in 240 px tiles at 2x with OpenCV template matching. The match score was about 0.9 on most sampled tiles.

- The lines are much more legible than in the original, including the small interlinear words above the line naming the bride's parents.
- The groom's parents and the bride's mother are still not secure enough to name. No link.
- The same method is worth trying on other entries lost to bleed-through (170269, 603056, 170246), with a gentler subtraction (factor 0.15 to 0.45) so the front ink survives.

## Dead ends

| Person | Tried | Result |
|---|---|---|
| antonia-dias-parent-m1628 | Archive title search "Antónia Dias" before 1700 (10 rows) | [126605](https://arquivo-abm.madeira.gov.pt/descriptions/126605) (1622) pairs an Antónia Dias with a Domingos Gonçalves, not an António. Nothing for this couple |
| domingos-goncalves-parent-m1651 | Title search "Domingos Gonçalves Maria Rodrigues" before 1700 (13 rows) | Funchal couples (561187 of 1600, 441758 of 1627), [603257](https://arquivo-abm.madeira.gov.pt/descriptions/603257) (1649) and later ones. None tied to him |
| nicolau-fernandes-parent-m1619 | Title search "Nicolau Fernandes" before 1700 (9 rows) | No marriage with an Isabel Álvares |
| bartolomeu-ribeiro-parent-m1686 | See above | Unread |
| gaspar-parent-m1625, joao-rodrigues-parent-m1610, manuel-ferreira-parent-m1769, maria-alvares-parent-m1648, maria-goncalves-parent-m1623 | Earlier reports only | No new source tried |

## Not done

- 603257 and 561187 were not opened.
- A larger original of 48721 f. 42 from the archive would probably settle both of Isabel Gomes's parents.
