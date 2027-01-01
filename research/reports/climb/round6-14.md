# Climb round 6, share 14 (start index 13, step 32)

Run on 31 December 2026. **No new parent link is proposed.**

People (11, of 339 with an unknown parent, sorted by id): ana-da-silva-parent-m1802, antonio-pita-m1571,
cecilia-fernandes-parent-m1596, francisco-nunes-parent-m1802, inacio-vieira-croro-parent-m1701,
joao-de-abreu-parent-m1699, manuel-da-silva-do-serrado-m1689, manuel-rodrigues-parent-m1718,
maria-fernandes-parent-m1612-2, maria-rodrigues-parent-m1651, tome-fernandes-m1665.

I read the person files and every earlier report that names them (climb 1 to 32, rounds 2 to 6, r2-*, result*) before searching.

## What I tried that earlier reports did not

### Tomé Fernandes x Catarina Fernandes, 170286 (Canhas, 1665)

- Earlier reports only enlarged the 662 x 994 image. I fetched the facing page (`PT-ABM-PPTS01-2-477_033.jpg`, 668 x 980, from [48626](https://arquivo-abm.madeira.gov.pt/descriptions/48626) digital objects), mirrored it, scaled it to match, aligned it by cross-correlation (best shift 2 px, -4 px, correlation only 0.23) and subtracted it from `img/170286-1.jpg` (verso, f. 33 v.).
- The bleed-through is reduced, but the entry (the lower block, "Thome ... filho de ... Manoel Fernandes ...") is still not readable at this resolution. The page is the same one that carries 170285 (Francisco Martins x Apolónia Fernandes). **No name read.** A larger original from the archive is still the only real fix.
- The archive's own record gives no more: 170286 is "Liv. 477, f. 33 v.º", no ScopeContent.
- Result: still Possible, do not climb.

### Canhas baptism book 9, 42493 (1780 to 1790)

Checked in the archive API that [42493](https://arquivo-abm.madeira.gov.pt/descriptions/42493) is 187 f., has scans, and notes that f. 169 to 184 v. are stained and perforated by ink acid. Earlier reports read folios 0 to 110 (margins) and 300 to 379 (margins), and not the middle. I did not page it (no name index, bulk paging was ruled out earlier). It remains the way to separate the 1775 and 1779 Francisco Nunes couples (see below).

## Findings per person (all unchanged)

| Person | Result |
|---|---|
| ana-da-silva-parent-m1802 | Only [168857](https://arquivo-abm.madeira.gov.pt/descriptions/168857) (1773, José Gonçalves x Ana da Silva, her parents Estêvão de Gouveia and Maria da Silva) exists, Possible because the groom is not called Pita. Sons Vicente (168412) and António (168498) are Proven as hers. Test left: a baptism of Vicente or António in a Canhas book before 1810, or a Ponta do Sol book 32435/32440. |
| antonio-pita-m1571 | Parents Gonçalo Pita and Isabel de Carvalho stay rejected (tampered text, 602760). 603005 (1609) names him with Maria Afonso as a couple. Nothing else found. Not retried. |
| cecilia-fernandes-parent-m1596 | Her will (42120 f. 54, 1597) is the only path and no will is catalogued. Not found. |
| francisco-nunes-parent-m1802 | Two rival couples remain: Francisco Nunes and Domingas Rodrigues (168913, 1775, bride's parents Manuel da Silva and Ana da Costa) versus Francisco Nunes and Apolónia da Silva (168995, 1779, bride's parents Salvador da Silva and Quitéria da Silva). Both give an Isabel da Silva, so this stays Probable. The 1782 baptism (42493 image 036) names no grandparents. Unread: 42493 folios 111 to 187 and 35905 for Maria's baptism. |
| inacio-vieira-croro-parent-m1701 | "Croró" appears in one title only (169376). Mother-in-1747 conflict with 169604 stands. No new source. |
| joao-de-abreu-parent-m1699 | Dead by 1699, of São Bento, Ribeira Brava (198325, 198328). No marriage indexed. Ribeira Brava baptisms about 1665 to 1685 would name the children but not his parents. |
| manuel-da-silva-do-serrado-m1689 | Father unread on 602714 (suggested "Glz", low). The 1665 twin baptism (44101 f. 117v, "Joseph[?] Gonçalves" and Isabel Rodrigues) stays Possible. A larger image is needed. |
| manuel-rodrigues-parent-m1718 | Byname "da Fonte do Leão" doubtful. Funchal 437086 (1687) not tied to him. Nothing found. |
| maria-fernandes-parent-m1612-2 | 170523 gives her late husband as "[abbrev.] Enes". Chapel 2630781 (Afonso Enes) rejected earlier. Nothing new. |
| maria-rodrigues-parent-m1651 | No marriage or baptism for her. Nothing found. |

## Dead ends this round

- No request to the archive's search endpoints beyond four record lookups (170285, 170286, 42493, 48626) and one image, all at 2 seconds or more apart through `scripts/fetch.py`.

## Next steps

1. Ask the archive for a larger original of 170286 (and 602714, 170269).
2. Page Canhas baptism book 42493, folios 111 to 187, for Maria da Silva (daughter of Francisco Nunes and Isabel da Silva).
3. Page Canhas baptism books before 1810, or 32435 and 32440, for sons of José Gonçalves Pita and Ana da Silva.

The saved working images are in the session scratchpad, not in the repository.
