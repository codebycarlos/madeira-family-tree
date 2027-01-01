# Round 6, share 5

Run on 31 December 2026. Share: every 32nd person with an unknown parent, starting at index 4, sorted by id (339 people, 11 picked).

**Result: no new parent link.** One mother's name looks wrong on an existing page.

Record links are https://arquivo-abm.madeira.gov.pt/descriptions/ID.

## To check on existing pages

- **`margarida-parent-m1624` should probably be Marquesa Gomes.** I viewed the scan of [126624](https://arquivo-abm.madeira.gov.pt/descriptions/126624) (Calheta, 14 April 1624, `research/scans/126624/052.jpg`). The bride is Maria de Barcelos, daughter of Lucas Gonçalves and "Marqueza Go|mes". An earlier palaeography note read the same. The page is faint, so the link stays Probable.
- **`mateus-goncalves-parent-m1633` and `filipa-fernandes-parent-m1633` may not have been married.** [543209](https://arquivo-abm.madeira.gov.pt/descriptions/543209) (São Vicente, 14 November 1633, `research/scans/543209/001.jpg`) appears to read "filha de Mateus Gonçalves e de sua **mãe** Filipa Fernandes", not "sua mulher". The other entry on the same leaf uses "sua mulher" for its couple. If the reading holds, there may be no marriage of this couple to find. It gives no parents for either.

## Searched

| Person | Tried this round | Outcome |
|---|---|---|
| lucas-goncalves-parent-m1624 | All-field search "Lucas Gonçalves Marquesa" (1 hit) | A family archive, matching separate words. No parents |
| margarida-parent-m1624 | All-field search "Marquesa Gomes" (2 hits), "Marqueza Gomes" (21 hits, pre-1760 reviewed); `q.py marquesa gomes` (0) | No entry for her |
| filipa-fernandes-parent-m1633 | Viewed the 1633 scan; all-field "Mateus Gonçalves Filipa Fernandes" (2 hits) | Two unrelated chapel files |
| agueda-fernandes-parent-m1614 | Viewed [170524](https://arquivo-abm.madeira.gov.pt/descriptions/170524) (1614) | Names João Gomes (dead) and Águeda Fernandes as the groom's parents, nothing earlier |
| maria-fernandes-grandparent-m1751 | All-field "João Gonçalves c.c. Maria Fernandes" (1998 hits; only the first 100 fetched) | No 1695-1735 entry among those fetched. The search is too broad to rule one out |
| manuel-nunes-parent-m1684 | All-field "Manuel Nunes sangrador" (2 hits) | 1722 and 1738 court files matching separate words. Nothing |
| antonio-francisco-parent-m1647, catarina-alves-parent-m1602, goncalo-parent-m1609, isabel-rodrigues-or-maria-da-silva-parent-m1693, maria-parent-m1621, pereira-parent-m1651 | Read the person pages and searched earlier reports | No new source found to try |

## Not tried

- Lisbon, Santo Estêvão de Alfama, marriage books C2 and C5 and the unread C4 margins, and baptism books B5-B7, for Manuel Nunes (see climb/22).- Torre do Tombo inquisition and habilitação records.

## API note

The filters work on `/api/descriptions/search`. On `/api/descriptions` they are ignored and the total is about 921,000.
