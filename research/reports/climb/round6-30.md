# Climb, round 6, share 30

Run on 31 December 2026. Share: every 32nd person with an unknown parent, starting at index 29, sorted by id (339 people, 10 in the share). Records: https://arquivo-abm.madeira.gov.pt/descriptions/ID.

## Result

No new parent links.

## What was tried

Archive API search over all fields, entries before 1800, one request per 2.2 seconds, aimed at wills and chapel files. Entries titled "Registo de ..." were skipped. Only the first 100 hits and the first few hundred characters of each description were looked at, and no file was opened.

| Person | Search (hits) | Outcome |
|---|---|---|
| paulo-lopes-parent-m1604 | "Paulo Lopes Beatriz" (6), "Paulo Lopes Azeredo" (0) | Chapel files of other families. Nothing shown that names him |
| beatriz-de-azeredo-parent-m1673 | "Francisco Dias Brites Azeredo" (0) | Nothing |
| manuel-gomes-parent-m1602 | "Manuel Gomes Maria Gil" (11) | No title names the couple |
| maria-correia-parent-m1609 | "Pascoal Vaz Maria Correia" (1) | Only the Canhas book 2195 |
| antonia-goncalves-parent-m1569 | "Gonçalo Gomes Antónia Gonçalves" (15) | No title names the couple |
| isabel-goncalves-parent-m1616 | "Panasco Isabel" (0) | Nothing |
| domingos-lopes-parent-m1603 | "Domingos Lopes Mécia" (11) | No title names the couple. Book 2195 lists their marriage without parents |
| goncalo-afonso-grandparent-m1602 | "Gonçalo Afonso Canhas testamento" (8) | Nothing tied to him |

Not searched again:

- **maria-goncalves-parent-m1730:** the 1693 (169510) and 1707 (169700) couples are still rivals. An earlier report suggests finding Domingas da Silva's baptism in Canhas book 3 (1680-1708). This run did not page through it.
- **jose-goncalves-pita-parent-m1802:** [168857](https://arquivo-abm.madeira.gov.pt/descriptions/168857) (1773) stays Possible. It names João Gonçalves Alho and Maria da Silva as the groom's parents, but he is not called Pita there.

## Still open

- Canhas book 3 for Domingas da Silva's baptism.
- [167926](https://arquivo-abm.madeira.gov.pt/descriptions/167926) (1818) is still unread. It is probably a later generation, so it is unlikely to name the older José's parents.
