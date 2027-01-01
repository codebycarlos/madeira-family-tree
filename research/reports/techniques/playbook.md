# Playbook: pushing lines back and upgrading links

Ranked by judgement from `notes/`: none found a published case of a pre-1700 Madeiran wall being broken by any method. Most external links were not opened again for this page.

## Rules for every method

- One archive request per 5 seconds. Record: `https://arquivo-abm.madeira.gov.pt/descriptions/ID`. Data: `/api/descriptions/ID`. Scans: under `/digitalobjects`.
- `scripts/harvest.py` pauses 1.2 s. Raise it to 5 s before running it.
- Check [searched.md](../../searched.md) and [open-leads.md](../../open-leads.md) first.
- A blank search proves nothing. Names, godparents and naming patterns only pick candidates.

## 1. Read marriage scans for dispensations and kinship trees

The best return so far: one 1757 entry named four grandparents and drew a tree ([r2-dispensas](../r2-dispensas.md)).

1. Open every direct-line marriage, then those of siblings, children and cousins. Read margins and the next page.
2. Look for `dispensados`, `grau`, `consanguinidade`, `afinidade`, or a drawn tree. Index notes rarely mention these.
3. Read the degree: 2nd means shared grandparents, 3rd great-grandparents, 4th great-great-grandparents ([degrees](https://tombo.pt/en/content/kinship-degrees)).
4. Build both ancestries and find the couple or sibling pair that fits. One fit is a hypothesis.
5. An affinity note points to an earlier spouse: search that marriage.

## 2. Page through unindexed parish books

1. Start with the pages already listed in open-leads: Ponta do Sol baptisms [23990](https://arquivo-abm.madeira.gov.pt/descriptions/23990) and book 44085, and Canhas burials (book 2195, f. 51-79v).
2. Read every child of a couple. One entry may name grandparents or another parish.
3. Burials can give spouse, will, executor and chapel ([book 36003](https://arquivo-abm.madeira.gov.pt/descriptions/36003)). Mixed books hide deaths and confirmations.
4. Check [confirmation rolls 1643-1774](https://arquivo-abm.madeira.gov.pt/descriptions/2828); some name a parent.
5. Estimate the page from the book's date span, halve the range, then step. Log pages read and gaps.
6. Where ABM lacks or blurs a book, try [FamilySearch Madeira](https://www.familysearch.org/en/search/collection/4426199) (owner's free account; some images only at its centres; [parish start years](https://www.familysearch.org/en/wiki/Portugal,_Madeira,_Church_Records_-_Inventory)).

## 3. Cluster table and identity test (upgrades links)

1. For each event of a couple and their siblings, log date, parents, `sítio`, title, nickname, godparents, witnesses, signature and page.
2. Follow recurring people into their own marriages and wills, looking for stated kinship.
3. Support identity with two independent ties: spouse, parents, property, `viúvo de`, a dispensation degree.
4. Disprove with burial before a later event, impossible age, two living spouses, or conflicting parents.
5. List every same-name rival before choosing.

## 4. Search the ABM index harder

`https://arquivo-abm.madeira.gov.pt/api/descriptions/search?page=1&perPage=50&filter.*.ContainsAllWords=NAME&filter.UnitDateInitial.LessThan=1700-01-01`

- The request was accepted today. One note saw the date filter rejected, so check dates locally too.
- `?q=` and `?search=` are ignored.
- Try variants: Roiz/Rodrigues, Glz/Gonçalves, Frz/Fernandes, Vra/Vieira, and bynames.
- Search spouses, godparents and `sítios`. Use `filter.ScopeContent.ContainsAllWords` for description text.
- Marriages are indexed best (from 1539). [Ponta do Sol marriage abstracts](https://arquivo-abm.madeira.gov.pt/api/media?filename=IDD_49_LPC.pdf) are a second route.
- Reread the entries open-leads lists where reports disagree or do not say whose parents were whose.

## 5. Chapel court files (Resíduos e Capelas)

The richest source outside parish books: wills, deeds copied into later files, heirs and chains of administrators.

1. Run the search above with `&filter.CompleteUnitId.Like=PT/ABM/JRC*` for each ancestor, spouse, founder, property and parish.
2. Read the descriptions. [Example](https://arquivo-abm.madeira.gov.pt/descriptions/2762887): will date and named administrators.
3. Check each hit for scans. Only 3.35% of chapel files had them in 2024 ([Barros](https://ahm-abm.madeira.gov.pt/index.php/ahm/article/download/124/121/463)), so the description may be all there is.
4. Holding a chapel does not prove descent: they passed to collaterals.

Also search [Vinculum](https://www.vinculum-database.fcsh.unl.pt) for founders and successors.

## 6. Orphans' courts, lawsuits and family archives

- Pull all pre-1700 files: `filter.CompleteUnitId.Like=PT/ABM/JOFUN*`, then `JOCLT*`, `JOMCH*` (about 124). Match widows, children, guardians and in-laws. None has a scan.
- Search `libelo`, `demanda`, `embargos`, `autos cíveis`, `apelação`. Some `embargos` and `demanda` hits have scans.
- Search family archives (`PT/ABM/FBM`, `FBPV`) and copied [notarial instruments from 1568](https://arquivo-abm.madeira.gov.pt/descriptions/2815773).
- Do not hunt for notary books: almost none survive online before 1700.

## 7. Machine transcription, to find names only

1. `sh scripts/htr.sh out-dir image...` (Kraken with TraPrInq, about 25 s a page, local).
2. Fuzzy-match surnames, places and `dispens`. Our test read about half the name words correctly.
3. Verify every hit on the image; misses prove nothing.
4. Read with [BYU abbreviations](https://script.byu.edu/portuguese-handwriting/tools/common-abbreviations). Build a letter table per priest from names already certain.

## 8. Holy Office and other Torre do Tombo files

High value when a file exists, but few families have one. Earlier work found no new ancestor ([r2-habilitacoes](../r2-habilitacoes.md)). [DigitArq](https://digitarq.arquivos.pt) needs a browser.

1. Search ancestors, their spouses, siblings, sons and grandsons, with `Funchal`, `Madeira` and parish names.
2. Check habilitações (`PT/TT/TSO-CG/A`), including [incomplete ones](https://digitarq.arquivos.pt/details?id=2344023); trials (read the genealogy session); [1591-92 ratifications](https://digitarq.arquivos.pt/documentDetails/fc76571de0ff4d709c8f289f9b345faa).
3. For officers and gentry, also Order of Christ habilitações (`PT/TT/MCO/A-C/002`) and Registo Geral de Mercês (from 1639).
4. [Santa Clara convent](https://digitarq.arquivos.pt/details?id=4638278) papers (`PT/TT/CSCF`) hold dowries and rents.
5. Catalogue text alone is Possible at best.

## 9. Download and text-search printed sources

Match our surnames, spouses and places; treat every hit as a lead.

- [Clode, Registo Genealógico](https://archive.org/stream/document.onl_luiz-peter-clode-registo-genealogico-de-familias-que-passaram-a-madeira/document.onl_luiz-peter-clode-registo-genealogico-de-familias-que-passaram-a-madeira_djvu.txt)
- Noronha, Nobiliário: [G-V](https://purl.pt/38474), [volume 1](https://archive.org/details/nobiliario_id0378097) (reliability disputed; gentry only)
- [Arquivo Histórico da Madeira](https://ahm-abm.madeira.gov.pt/index.php/ahm/issue/archive), including 1618 Inquisition [studies](https://ahm-abm.madeira.gov.pt/index.php/ahm/article/download/94/107/400)
- [AHU Madeira catalogue](https://ahu.dglab.gov.pt/wp-content/uploads/sites/24/2017/12/146-Madeira.pdf), 1562-1859 (server sometimes returns 503)

## 10. Owner-account extras

Untested, and need the owner to sign in.

- [FamilySearch Full-Text Search](https://www.familysearch.org/search/full-text): surname plus `ilha da Madeira`. Madeiran coverage unconfirmed.
- Online trees ([FamilySearch](https://www.familysearch.org/tree/find/name), [Geneall](https://geneall.net)): take only cited sources, then check them.

## 11. Recent links and emigrant branches

Before 1700 these help only by naming a parish and parents to climb from.

- Civil birth entries can name all four grandparents; search `registo nascimento SURNAME` on ABM. Read margins. Deceased people only.
- [ABM marriage search](https://drabl.madeira.gov.pt/pesquisa/casamento/) and [tombo.pt](https://tombo.pt) for book scans.
- ABM passport files 1872-1890 name parents ([example](https://arquivo-abm.madeira.gov.pt/descriptions/799372)).
- Known emigrants only: [Hawaii passports](https://www.familysearch.org/search/collection/3021682), [Venezuela](https://www.familysearch.org/search/collection/1951777), [Rio banns index](https://www.asbrap.org.br/revista/artigos/rev26_revista_asbrap_26.pdf) (17th-18th century).

## Left out

- Not usable online: diocesan dispensation and ordination files, unscanned originals, print-only genealogies.
- Very low yield: muster rolls, tax and rent rolls, confraternity rolls (none found online before 1700).
