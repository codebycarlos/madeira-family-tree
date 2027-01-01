# Handwriting model test, 31 Dec 2026

**Verdict: useful for finding your way around 19th-century pages, not for reading names as proof.** On clear pages of 1812-1820 it gets most of the running text. It still gets about one name word in five wrong there, and about half on 1641-1749 pages.

## Setup

- Kraken 7.3 from PyPI, Python 3.12, with the line segmentation model bundled in Kraken.
- TraPrInq, newer version: [record 14543904](https://zenodo.org/records/14543904), 22 Dec 2024, `traprinq.mlmodel`, 160 MB, CC BY 4.0, md5 `b7f84ede75a0665c275346d94fdc1b95` (matches Zenodo). Same project and title as record 14538271, which it replaces.
- Everything is in `../familia-vieira-htr/` (1.3 GB). Delete the folder to remove it.
- Run: `scripts/htr.sh out-dir image...`, about 25 seconds a page on this Mac.

## Scores

| Page (record) | Year | Full names | Name words | Characters, sample lines |
|---|---|---|---|---|
| 167982 | 1819 | 6/10 | 25/28 | 97% |
| 167983 | 1819-20 | 7/12 | 24/27 | 98% |
| 167993 | 1820 | 5/13 | 19/30 | 95% |
| 167918 | 1818 | 6/12 | 21/27 | 97% |
| 168023 | 1820 | 4/9 | 16/20 | 98% |
| 167373 | 1812 | 8/16 | 30/38 | 95% |
| 167095 | 1890 | 0/6 | 3/14 | 69% |
| 169413 | 1749 | 0/14 | 11/32 | 75% |
| 170396 | 1682 | 3/9 | 17/21 | 78% |
| 170161 | 1641 | 1/4 | 4/10 | 83% |
| **Total** | | **40/105 (38%)** | **170/247 (69%)** | **90%** |

## How it was scored

- **Full names:** the whole name had to appear unbroken in the output. A name split over two lines counts as wrong, so this understates what a reader could recover.
- **Name words:** each forename or surname had to appear somewhere on the page. A common word such as Maria can match from another person, so this overstates.
- **Characters:** up to four lines a page, matched against the closest stretch of output.
- Case, accents, i/j, i/y and u/v were ignored.
- The reference readings were typed from the images for this test, after the model had run. Only one reader made them, and the 17th and 18th century ones are the least certain. The reports in this folder give names and facts, not full transcriptions.

## What goes wrong

- Surnames fail in ways that look plausible: Pitta came out as "Sitta", "Pella" and "Vitta" on different pages.
- On the 1641 and 1749 pages the dates and formula are partly readable, and the names mostly are not.
- The images are small (668 to 1030 pixels wide).
