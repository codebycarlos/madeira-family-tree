# Round 2, batch 15

Checked on 31 December 2026.

This batch is every 32nd person, from index 14, among the pages in `people/` with `father` or `mother` marked `unknown`, sorted by id.

## Searches

- Archive API full-text search (`/api/descriptions/search`, `filter.*.ContainsAllWords`) for each couple or name. It covers all record types, not only marriage titles. Only entries dated before 1760 were looked at, the first 100 hits per query, filtered by name and place.
- Marriage titles in `records.db` and `material/ps.db`.

| Person | Query or record | Result |
|---|---|---|
| ana-goncalves-parent-m1667 | "Baltasar Fernandes Ana Gonçalves" (1 hit, a family fonds, not about them); titles 1600-1660 | No marriage of the couple found. [603985](https://arquivo-abm.madeira.gov.pt/descriptions/603985) (1640) not reread: as [report 9](9.md) describes it, it names a bride's parents, so it could not name Ana's |
| baltasar-fernandes-parent-m1683 | Same | Nothing |
| domingos-goncalves-parent-m1651 | "Domingos Gonçalves Maria Rodrigues" (356 hits); titles | The one title found, [603257](https://arquivo-abm.madeira.gov.pt/descriptions/603257) (Ponta do Sol, 1649), is too late for a daughter married in 1651, if [230075](https://arquivo-abm.madeira.gov.pt/descriptions/230075) is her marriage. Not read |
| goncalo-gomes-parent-m1569 | "Gonçalo Gomes Antónia Gonçalves" (17 hits) | Nothing |
| isabel-rodrigues-parent-m1699 | "Manuel Dias Isabel Rodrigues" (123 hits), "Dias dos Anjos" (33); looked at the saved scan of [170245](https://arquivo-abm.madeira.gov.pt/descriptions/170245) | No new record. The scan is eaten through by ink. [result-luz](../result-luz.md) reads the 1659 groom as "de Azeredo", not "dos Anjos", while [report 8](8.md) still calls 170245 Probable for this couple. |
| luzia-rodrigues-parent-m1699 | "João Abreu Luzia Rodrigues" (85 hits), "Luzia Abreu"; titles | No marriage found. [602027](https://arquivo-abm.madeira.gov.pt/descriptions/602027) (1696, Manuel de Abreu and Luzia Rodrigues) is another groom |
| manuel-pires-parent-m1673 | "Manuel Pires Maria Lopes" (34 hits); titles | No marriage of the couple found |
| maria-fernandes-parent-m1588 | None | Not searched: her own link to João Rodrigues is only Possible |
| maria-pires-parent-m1612 | "Álvaro Martins Maria Pires" (16 hits); `ps.db` before 1600 | Nothing |
| sebastiao-pires-m1566 | Fetched image `006.jpg` of book 48721 again, cropped and contrast-raised the lower half | Only the later note reads ("15 dias do mes ... 1566", "[S]abastião Pirz e Ana Vaz"). The entry under it is too faded to read any parent |

## Proposed links

None.

## What could still help

- Multispectral or ultraviolet photography of book 48721, f. 6, for the 1566 entry. Ask the archive.
- The Madalena do Mar marriage book scans, for Manuel Pires and Maria Lopes (the 1673 entry says they were of that parish, per [r2-notarial](../r2-notarial.md)) and to test 230075.
