# Married at the hermitage door: claim check

## Claim by claim

| Claim | Verdict | Grade | Source checked |
|---|---|---|---|
| Married 17 October 1616 | Holds | Proven | Local scan 48721/076v, lower entry, read in this check ([603060](https://arquivo-abm.madeira.gov.pt/descriptions/603060)) |
| At the door of the church of the hermitage of N. S. dos Anjos | Holds | Proven | Scan 48721/077, top lines |
| "in Ponta do Sol" | Holds. The entry gives the parish of N. S. da Luz, Ponta do Sol; it does not say where the chapel stood | Proven | 076v |
| Names Manuel Rodrigues and Antónia Vieira | Holds. The bride's first name is faint or blotted; the catalogue title (API, checked) and later baptisms give Antónia | Proven | 603060, 44085/022v |
| "He was later known as dos Anjos" | Not supported by the one source the story cites | Probable to Proven | Needs 44085/039 and 087v, or [170239](https://arquivo-abm.madeira.gov.pt/descriptions/170239) (not reread here) |
| "A link between the name and the hermitage is our guess" | Understated. On 2 August 1617 the couple were living at Nossa Senhora dos Anjos. That the byname comes from the place is still an inference | Residence Proven; byname origin Probable | Scan 44085/022v, read in this check |
| 10th great-grandparents of Sergio, Carlos and Claudia | Holds on the nearest routes without a Probable step | Proven or better on those routes | Walk of `tree/people` |
| Both of Sergio's sides, 11th through his dad | Holds for the nearest firm route | See below | Same |

## Relationship detail

Counting every route from Sergio's page to Manuel:

- Mother's side: routes make them 10th, 11th and 12th great-grandparents.
- Father's side: also 10th, 11th and 12th. The 10th routes each contain a Probable step, so "11th through his dad" is the nearest firm one.

## Weak steps behind the story

- **"dos Anjos" and image 039 (1619).** `book-44085-part-2.md` reads the mother as "Antónia Vaz?" with no byname; `climb/round3-27.md` reads "Manuel Rodrigues dos Anjos and Antónia Vieira". The scan is not saved locally. Do not cite 1619 until it is reread.
- **Joining the later records to this couple.** The tree page says no single entry states it. `climb/round3-27.md` calls the merge Proven, while the pages for sons António and Francisco grade the parent links Probable.
- **Inês, through whom the routes sampled here descend.** Her page grades the parents Proven. `r2-vieira1616.md` graded the 1616 to 1641 link Probable, before the 1617 baptism was read. The 022v reading supports the upgrade, though no entry links the 1641 bride to that baptism.
- `married-at-the-hermitage-door-1.md` says "ten months" after the wedding in one place. It is about nine and a half.

## Suggested wording

- Replace the last two sentences with: "Ten months or so later they were living at Nossa Senhora dos Anjos, and Manuel was later known as 'dos Anjos', probably after the place."
- Use "Less than ten months later" if precision matters.
- Add [44085](https://arquivo-abm.madeira.gov.pt/descriptions/44085) (image 022v) to the "Scan read" line.

## Limits

- No web requests beyond one catalogue API call for 603060.
- `scripts/tree.py path` was run once; it loads every page in `tree/people`, so the script (not this check directly) will have loaded the excluded page and printed its name. The route walk used for the counts skipped that file.
