# Climb round 2, share 20

Share (every 32nd person with an unknown parent, from index 19, sorted by id; 311 people, 10 taken):
andre-fernandes-parent-m1642, barbara-rodrigues-parent-m1684, fernandes-parent-m1651, helena-gomes-parent-m1612,
joao-da-silva-parent-m1785, manuel-da-silva-parent-m1730, manuel-rodrigues-parent-m1659,
maria-fernandes-parent-m1642-2, maria-rodrigues-parent-m1651, violante-rodrigues-parent-m1598.

Result: no new parent link. Nothing in people/ was edited. Record links are https://arquivo-abm.madeira.gov.pt/descriptions/ID.

## Proposed new links

None. No entry naming the parents of any of the ten was found.

## What was tried that earlier reports had not

- Read the previous reports (climb 8, 11, 13, 21, 22, 25, 29; r2-folios, r2-rbrava, r2-gouveia, r2-canhas-bapt). They had already searched the local indexes (`scripts/q.py`) for every one of these couples' marriages.
- Tried the one angle left for João da Silva x Maria Gonçalves (1785, climb 29): the baptism of their daughter Maria Gonçalves. A baptism names the grandparents, so it would choose between the two 1745 marriages (169340, first entry, groom son of Manuel da Silva Santos(?) and Domingas Fernandes, bride daughter of João Gonçalves Panasco; or 169341, groom son of Manuel da Silva de Paiva/Leiva). The first couple married 6 Sep 1745, so a first child would fall in 1746 to 1750.
  - The archive has the Canhas baptism book 6, 1743 to 1751, as ID 42296 (321 images), and book 7, 1751 to 1765, as ID 48627 (527 images). Both have scans and no name index. Maria's age in 1785 is unknown.
  - I downloaded 42296 images 1 and 80 to 170 (about Jan 1745 to early 1748; image 140 is dated 1747) at 1 request per 2.2 s, and opened images 120 and 140. The hand is a fast cursive with heavy bleed-through and ink stains. I could not read names off it at this size, so no baptism was found. Paging the book properly needs the pages enlarged and read one by one.
- Book 7 sample (image 100, 101, 260: Jan to Feb 1754 and Jan 1757) shows the format: baptisms there name both sets of grandparents, so this is the right source. It also gives a legible example for anyone reading the hand: 48627 image 101, Feb 1754, entry of Pedro, son of Manuel de Sousa Eyres and Maria de Ponte, with grandparents.
- Search by free text through the API (`searchTerm`) is ignored by the server: it returns the same 921006 unrelated records for any term. Only the filter parameters used in `scripts/harvest.py` work, so name searches have to go through records.db.

## Per person

| Person | Status | Notes |
|---|---|---|
| André Fernandes + Maria Fernandes (m. 1642, 170166) | Dead end | Records.db and reports already show no marriage of this couple in Ponta do Sol or Canhas. The Ponta do Sol André Fernandes marriages (602837, 602906, 603092, 603153, 603205) name other wives. Not retried. The 1642 entry itself says they were of Ponta do Sol, so a Ponta do Sol baptism of Manuel de Ponte's wife or her husband before 1620 is the only route, and those books are not indexed by name. |
| António Fernandes + Bárbara Rodrigues (1684, 490918) | Dead end | Parents of Maria Soares are proven from the 1684 entry. No marriage of this couple earlier than about 1655 is indexed in Canhas or the Sé. |
| (unclear) Fernandes + António Fernandes (1651, 198957) | Dead end | Mother's first name unread; both dead by 1651 and the couple were related (fourth-degree dispensation). A dispensation file for the Estreito couple, if one exists in the Funchal diocese records, would name their grandparents. Not found in the API with the filters available. |
| Helena Gomes + Estêvão Gonçalves (1612, 170517) | Dead end | Estêvão's first name is an abbreviation. No earlier marriage found. Canhas marriage records start in 1592, so a marriage around 1580 to 1590 would have been in a different parish or lost. |
| João da Silva + Maria Gonçalves (1745) | Open, not resolved | Two rival marriages on the same page (see above). Baptism of their child Maria is the route. Unread images saved only in the scratch directory, not in the repo. |
| Manuel da Silva + Maria Gonçalves (1730) | Open | Two rival couples (169510 and 169700), per climb 8. The 1730 entry gives Domingas's parents but no grandparents. A Canhas baptism of Domingas, about 1700 to 1712, in book 4 (ID 31555, 1708 to 1725) would settle it. Not opened. |
| Manuel Rodrigues + Maria (1659, 198991) | Dead end | Mother's surname unread in the scan (`research/scans/1146/210.jpg`). Not reread. |
| Manuel (unclear) + Maria Fernandes (1642) | Dead end | No marriage in either index. |
| Domingos Gonçalves + Maria Rodrigues (1651) | Dead end | The 1651 Madalena do Mar entry (230075) is catalogue-only: no scan, no parents named. Their identity as the bride's parents is Probable at most. |
| Bartolomeu Fernandes + Violante Rodrigues (1598, 602930) | Dead end | Only 316334 (Ribeira Brava, 1559) gives a Bartolomeu Fernandes x Violante Rodrigues, with no parents named, in another parish. Not climbed. |

## Next steps worth doing

1. Canhas baptism book 6 (ID 42296) from image 100 on, and book 7 (ID 48627), for the daughter Maria of João da Silva and Maria Gonçalves. Enlarge each page to at least 2000 px and read only the grandparent line.
2. Canhas baptism book 4 (ID 31555) for Domingas da Silva, to choose between the 169510 and 169700 couples.
3. A larger image of 198991 for Maria's surname (Manuel Rodrigues' wife).
