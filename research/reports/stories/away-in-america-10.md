# Away in America: claim-by-claim check (agent 10)

Checked 2 January 2027 against the catalogue API (`https://arquivo-abm.madeira.gov.pt/api/descriptions/ID`), the tree pages and reports 1, 4, 5 and 6. I did not open any scan.

## Claims in the story

| Claim | Check | Grade or verdict |
|---|---|---|
| Antónia is Carlos and Claudia's great-grandmother | Lino's page gives Alfredo as father ("Confirmed"). Alfredo to Antónia rests on 2676207 | Archive record. Lino to Carlos and Claudia not checked |
| Manuel is her brother | Catalogue titles of baptisms 165304 (Manuel) and 165861 (Antónia) name the same two parents. 682676 names them too | Proven (agent 1 read the baptisms) |
| Manuel married in 1926 | 682676 catalogue entry: 9 December 1926, both sets of parents | Proven |
| Father away in America, mother dead | Not in the catalogue text, which gives parents' names only. Agent 1 read "ausente na América" and "já falecida" on the scan | Proven, on agent 1's reading |
| The record does not say which country | Agent 1 transcribes only "América" | Holds |
| Alfredo to his parents rests on an unread description | 2676207: names João and Antónia, `HasDigitalRepresentation: false` | Holds: Archive record |
| "Not Sergio's or Luisana's" | Agrees with the grouping in `stories/README.md` | Holds as filed |

## Weak steps in the story

- "So everything here is less certain" is too broad. Antónia's parents, her brother and the 1926 statement are Proven. Only the step from Alfredo up to Antónia is Archive record.
- The link given for 682676 shows a catalogue page whose text does not mention America or the mother's death.

## Errors and weak steps in the related reports

- **"Orphans' inventory" (reports 4 table context and 6).** The catalogue for 1317094 says "I. O. de Manuel Peters ou Manuel de Coito Pita". The file's own type is "inventário obrigatório", so "I. O." most likely means that, not an orphans' inventory. Report 4 uses "inventory" only and is safe; report 6 says "orphans'".
- **Report 6: the file "would show that Vicência had died by the time it was opened (1918)".** Unsupported. The catalogue calls her "married to Manuel de Coito Pita (absent)" and does not call her dead or say whose estate it is. Do not use 1918 as a death date.
- **1317094 as this couple.** Probable. "Son-in-law" does not fit a couple married in 1904, and the 1889 couple (598682, Vicência Vieira) is a rival. The title says "Vicência do Espírito Santo", which favours the 1904 wife or her mother, not the 1889 wife.
- **1270652.** The title reads "Amaro Pita, viúva de Vicência do Espírito Santo" (feminine "viúva" after a man's name). The catalogue wording is garbled, so it does not show who had died.
- **"Manuel Peters".** Probable at most that it is Antónia's father. Keep it out as his name, as report 5 says.

## Tree page slips (not edited)

- `alfredo-vieira-alves.md` has `weakest_link: none`, but both parent grades are Archive record.
- `manuel-de-coito-pita-m1904.md` has `weakest_link: Archive record` although its parent and marriage grades are Proven.

## Safe wording for the last paragraph

"Alfredo's link to Antónia rests on an archive description that nobody has read yet. Her own parents and her brother are shown by the records."
