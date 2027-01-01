# Reading guide: old Madeira parish hands

A summary of notes 01 to 10 in this folder, followed by a second pass at unread names (31 December 2026).

## Routine for a hard name

1. Read the formula first, so you know which slot the word fills: date, groom, his parents, bride, her parents, witnesses ([04](04.md), [05](05.md)).
2. Crop, then enlarge and set the contrast on the crop, not the whole page.
3. Build an alphabet from sure words by the same priest ("filho", "sua", "molher", the month).
4. Match the doubtful word stroke by stroke. Mark unsure letters with [?].
5. Check the margin, signatures and other entries for the same person.
6. Keep the reading Possible until a second record agrees.

```sh
magick in.jpg -crop WxH+X+Y +repage -filter Lanczos -resize 300% -colorspace Gray -normalize out.png
```

Enlarging adds no detail. A larger image or a second record helps more than filters.

## Letters that mislead

- Long s looks like f without a full crossbar. As a capital-like initial in some hands it is a detached arch before the next letter.
- Often confused: c/e, r/v, u/v/n, j/s.
- Spelled interchangeably: i/y/j, u/v. Added or dropped: h.

## Abbreviations

| Written | Read |
|---|---|
| Frz | Fernandes |
| Glz | Gonçalves |
| Roiz | Rodrigues |
| Miz | Martins |
| V.ra | Vieira |
| M.el, M.a, Ant.o, Fran.co | Manuel, Maria, António, Francisco |
| Dom.os, Go, P.o | Domingos, Gonçalo, Pedro (or Paulo) |
| f.o, f.a, m.er | filho, filha, mulher |

More in [03](03.md) and [06](06.md).

## Courses, tools and the word list

- [BYU Portuguese script tutorial](https://script.byu.edu/portuguese-handwriting/introduction), free ([07](07.md)).
- Bleed-through removal, tested with no new word read ([08](08.md)).
- Handwriting recognition tools, none tried ([09](09.md)). Treat machine-read names as guesses.
- Ranked list of unread words ([10](10.md)).

## Second pass, 31 December 2026

### The father of Domingos de Braga

[170479](https://arquivo-abm.madeira.gov.pt/descriptions/170479), Canhas, 30 May 1596, reads "de **Suzarte** de Bragua".

- The letters "uzarte" are clear. The initial matches the priest's long s in both uses of "sua" in the same entry. It is not his F or J. Confidence: high.
- "Suzarte" is a spelling of the old first name Juzarte or Zuzarte. Local saved material writes one man as both "Juzarte Ribeiro" and "Zuzarte Ribeiro". No link to him is claimed, and no published source for the equivalence was found.
- The words above the line read "ja defuntos", apparently plural: both of Domingos's parents (named as Suzarte and Maria Gonçalves) were dead. Confidence: moderate.
- Domingos's burial (31 December 1624, book 42120, image 072) names no parents. No baptism naming his father was found in the reports. The 1624 marriage of his son (170561) was not reread.

### Other unread words

| Record | Result | Confidence |
|---|---|---|
| 170171 (1643) | The bride's mother is Maria Roiz (Rodrigues). 170190 (1648), as reported, gives the same wife for Pedro Fernandes | Moderately high |
| 170171 (1643) | The groom's mother's surname may be Frz (Fernandes) | Low |
| 602994 (1607) | The bride's father looks like "Bras Miz" (Brás Martins). The groom's parents stay unread | Low |
| 170269 (1662) | Manuel Fernandes Rocha's father: unread at 668 px wide. The archive lists a larger original that it does not serve | Unread |
| 170512 (1610) | The groom's father's first name: a looped capital joined to "frz", with a word written above | Unread |
| 603056 (1616, f. 75) | Maria Fernandes's parents: under heavy bleed-through | Unread |
| 170246 (1659) | The bride's parents: ink has eaten holes in the leaf | Unread |

The 1607 entry is on file 058v.jpg of book 48721, the 110th image in filename order (an earlier report says 109, which is 058.jpg). Later check: 603056 is saved as `research/scans/48721/075.jpg`.

Not retried: 602714, 602546, 148899, 170520 and the second name on 170190.

To ask the archive for: larger images of 170269, 170246 and 603056.

## Third pass

See [1](pass3-1.md), [2](pass3-2.md) and [3](pass3-3.md). Settled: António Fernandes (170512). A check lowered Antónia Dias (148899) to low confidence.
