# Research

Everything found while tracing the family, including the searches that failed.

**Before a new search**, check [people ruled out](../tree/ruled-out/README.md) and [what has been searched](searched.md).

## What is where

| Path | What it holds |
|---|---|
| [open-leads.md](open-leads.md) | What to try next, in order |
| [searched.md](searched.md) | What has been searched |
| [source-gaps.md](source-gaps.md) | Parent links with no source link |
| [reports/](reports/) | The original reports, with readings of the records |
| `records.db` | 16,489 catalogue entries, mostly Canhas |
| [material/ps.db](material/) | Index of Ponta do Sol marriages before 1845 |
| [material/workdir/](material/workdir/) | Scripts, briefs, notes and search output, as the researchers left them |
| [material/responses/](material/responses/) | Saved replies from the archives. `index.tsv` says what each file is |
| [scans/](scans/) | 2,094 pages from the archive, one folder for each record. `index.tsv` gives the record, page and link |

### Limits of the saved material

- **Pages identified by file name.** The archive's own file list identifies 1,859 scans. The other 208 were matched by the name the researcher gave them. The `how_identified` column says which.
- **Wrong pages served.** The archive shows the wrong page for many Canhas marriages from 1693 to 1743. A scan in a record's folder may therefore show another couple.
- **Left out:** 1,319 crops, enlargements and contact sheets (585 MB) made from the pages. Also the full text of Clode's 1952 book, which is probably still in copyright. [r2-clode](reports/r2-clode.md) links to it.
- **Removed for privacy:** civil records from 1926 on that aren't about this family, because the people may be living.
- **Old scripts.** Those in `workdir/` have paths that no longer work. Use the ones in [scripts/](../scripts/).

## Search what is saved

Run these from the top folder of the repository:

```sh
python3 scripts/q.py "Joao Coelho" "Pita"
grep -i "azeredo" research/material/responses/index.tsv
grep "169011" research/scans/index.tsv
sqlite3 research/material/ps.db "select id, date, title from r where title like '%Pita%'"
```

## Search the Madeira archive

The archive is at `https://arquivo-abm.madeira.gov.pt`. A record's page is `/descriptions/ID`.

| To get | Address |
|---|---|
| One record | `/api/descriptions/ID` |
| Its page images | `/api/descriptions/ID/digitalobjects` |
| Search results | `/api/descriptions/search?` with the filters below |

| Filter | Use |
|---|---|
| `filter.CompleteUnitId.Like` | The series, such as `PT/ABM/PPTS01/002*` |
| `filter.UnitTitle.ContainsAllWords` | Names in the title |
| `filter.DescriptionLevel.In=D` | Single entries, not whole books |
| `filter.UnitDateInitial.LessThan` | Entries before a date |
| `page`, `perPage=200` | Paging |

| Series | Records |
|---|---|
| `PT/ABM/PPTS01` | Canhas |
| `PT/ABM/PPTS02` | Madalena do Mar |
| `PT/ABM/PPTS03` | Ponta do Sol |
| `PT/ABM/CRCPTS` | Civil records, Ponta do Sol |
| `PT/ABM/GCFUN/003` | Passports |
| `PT/ABM/JRC` | Chapels |

In a parish series, `/001` is baptisms, `/002` marriages and `/003` deaths.

- **Go slowly.** `python3 scripts/fetch.py URL` waits between requests and keeps a copy. If the archive refuses a request, stop.
- **Find the right page in book 41777.** For folio N, the front is file 2N+2 and the back is file 2N+3.
- **Book 42120 is mislabelled.** It is the Canhas mixed book, with marriages and burials.
- **Book 48721** holds Ponta do Sol marriages from 1565 to 1652.

## What to try next

[open-leads.md](open-leads.md) has the full list. These need no new request to the family:

1. Look for a record that names the grandparents of João Coelho, born in 1833. The 1819 marriage of his parents is only Probable.
2. Finish the unread pages of the Ponta do Sol baptism books 23990 and 44085. [r2-pita-bapt1](reports/r2-pita-bapt1.md) lists what was read.
3. Check the leads under [Not established](../tree/ruled-out/not-established.md), starting with those marked "not read".
