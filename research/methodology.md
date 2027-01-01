# How we research, and how to dig deeper

In the next actions, "agent" means an AI research session and "owner" means you.

## What we do now

- We trace mainly from parish marriage entries in the Madeira regional archive (ABM) online catalogue, reading scans where the catalogue gives only a title.
- Each parent link has a grade, defined in [README.md](../README.md). Dead ends are recorded in [ruled-out](../tree/ruled-out/) and [open-leads.md](open-leads.md).
- We have also used burials, some baptisms, chapel and court catalogue titles, passports and the [Vinculum wills database](https://www.vinculum-database.fcsh.unl.pt/index.php/will-2054). See [searched.md](searched.md) and [reports](reports/).
- The tree has 828 people and passes `scripts/tree.py check`. 322 have neither parent recorded, and 41 of those have a marriage record.

## How others do it

- The [Genealogical Proof Standard](https://bcgcertification.org/ethics-standards/) asks for a reasonably exhaustive search, full citations, analysis of the evidence, resolution of conflicts and a written conclusion.
- Researchers [log every search](https://www.familysearch.org/en/wiki/Research_Logs), including what was covered and found nothing.
- When direct records run out, they study [family, associates and neighbours](https://www.evidenceexplained.com/content/quicklesson-11-identity-problems-fan-principle): godparents, witnesses and neighbours who tie one person to a family.
- In Madeira they also use property and inheritance files. Chapel accounts form about [11,200 cases](https://ahm-abm.madeira.gov.pt/index.php/ahm/article/download/124/121/463), many in very poor condition or withdrawn, and only about 4% are scanned.
- They check compiled work: Jorge Forjaz's [*Genealogias da Madeira e Porto Santo*](https://www.letraslavadas.pt/genealogias-da-madeira-e-porto-santo/) (10 volumes) and the Ponta do Sol marriage abstracts listed in [ABM's finding aid 49](https://arquivo-abm.madeira.gov.pt/api/media?filename=IDD_49_LPC.pdf).

## Gaps

- **Searches aren't logged by page.** What was read, how closely and for which names is spread across many reports.
- **Godparents and witnesses aren't data.** The `records.db` index has no field for them.
- **Unindexed books were read for one name at a time.** [Ponta do Sol baptisms 23990](https://arquivo-abm.madeira.gov.pt/descriptions/23990) was searched for Pita up to image 142 of 359, so other families there need another pass.
- **Some sources are barely used.** These include the burials in [Ponta do Sol book 36003](https://arquivo-abm.madeira.gov.pt/descriptions/36003) (folios 140 to 184) and most [confirmation rolls, 1643 to 1774](https://arquivo-abm.madeira.gov.pt/descriptions/2828).
- **The diocesan archive hasn't been asked.** A [drafted request](reports/1819/dispensa.md) for marriage dispensation files is unsent.
- **Notes disagree.** The 1819 couple is Proven on the [person page](../tree/people/joao-coelho-m1819.md) but still Probable in `open-leads.md`, `tree/ruled-out/not-established.md` and the research README.

## Next actions, best first

1. **Send the diocesan request (owner).**
   - What: send the drafted email to the address on the [diocese's page](https://www.diocesedofunchal.com/curia/). Add the 1791 marriage of João da Silva and Maria Vieira, and ask which confession rolls exist and for Jorge Guerra's catalogue of microfilms, which ABM [cites](https://arquivo-abm.madeira.gov.pt/descriptions/631371).
   - Why and gain: a dispensation file sets out how a couple were related, so one file can prove generations at once.
   - Effort and money: one email. Asking is free, and we don't know the copy fees.
2. **Log and index the early burials (agent).**
   - What: read book 36003 folios 140 to 184, and reread [Canhas book 42120](https://arquivo-abm.madeira.gov.pt/descriptions/42120) folios 51 to 79v, recording every entry. The Canhas pages were only partly read.
   - Why and gain: death dates, spouses and wills. Burials seldom name parents, so expect few new links.
   - Effort and money: medium, on your Claude plan.
3. **Index the confirmation lists (agent).**
   - What: transcribe the Canhas lists, starting with [book 42092](https://arquivo-abm.madeira.gov.pt/descriptions/42092) images 126 to 131v, then the 1643 to 1774 rolls.
   - Why and gain: our readings of the 1611 and 1621 lists often found a parent named. The later rolls may do the same.
   - Effort and money: medium, on your Claude plan.
4. **Add a research log and an associates table (agent).**
   - What: one row per page read, and one per godparent, witness, residence and byname. Start with António Pita (1571 link), the 1791 couple and Inácio Vieira. Reread doubtful entries without seeing the first reading. Correct the 1819 notes.
   - Why and gain: turns weak links into testable ones and stops repeat reading.
   - Effort and money: medium, on your Claude plan.
5. **Follow chapels and court cases by neighbour and place (agent, then owner).**
   - What: widen the catalogue and Vinculum searches beyond the couple's names. Then ask ABM about files [2762035](https://arquivo-abm.madeira.gov.pt/descriptions/2762035), [2761999](https://arquivo-abm.madeira.gov.pt/descriptions/2761999) and [1260872](https://arquivo-abm.madeira.gov.pt/descriptions/1260872).
   - Why and gain: an inheritance dispute can recite a whole line of ancestors, if a file fits our family.
   - Effort and money: medium, then an archive request. The [2016 fee table](https://joram.madeira.gov.pt/joram/1serie/Ano%20de%202016/ISerie-162-2016-09-14.pdf) gives €2 an image, and fragile files may not be copied.
6. **Check the compiled genealogies (owner).**
   - What: ask a library or ABM to check Forjaz's indexes for our surnames, and to see two works. They are Rodrigues de Oliveira's Ponta do Sol marriage abstracts (book 613) and the Menezes Vaz notes on Azeredo.
   - Why and gain: may give leads past 1571. Treat each as a lead until a record supports it.
   - Effort and money: an enquiry or a visit. Buying Forjaz is €480.
7. **Index the baptism books once, for all names (agent).**
   - What: transcribe 23990 and [44085](https://arquivo-abm.madeira.gov.pt/descriptions/44085) with parents and godparents. First test a free [handwriting model](https://zenodo.org/records/14538271) on 10 pages we have already read.
   - Why and gain: the best chance of finding children and siblings across all families. The model was trained on Inquisition hands, and its reported word accuracy is 74.59%, so every hit needs a human-style check against the image.
   - Effort and money: large, so agree a usage budget first.

## Smaller options

- Index neighbouring parishes' marriages and rematch unlinked people.
- Do a DNA test through the [Madeira project](https://www.familytreedna.com/groups/madeira/about/background). In our judgement it can help with recent generations but can't confirm links in the 1500s.

## Not checked

- We didn't open FamilySearch, so we don't know what its full-text search covers for Madeira.
- We don't know whether the families are in Forjaz, or what Guerra's catalogue holds.
- We don't know which dispensation files or early confession rolls still exist.
- The fee table is from 2016, and we didn't confirm current fees or DNA prices.
- We didn't open ABM finding aids 55 or 93 for this review.
