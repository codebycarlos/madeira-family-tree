# Transkribus test, 31 Dec 2026

**Verdict: better than the local model on names, still not proof of a name.** On the same 10 pages it gets 61% of full names against 38%, and 83% of name words against 69%. It cost 10 of the 50 free monthly credits.

## Setup

- Model: [Brazilian 19th Century Handwritten Documents](https://www.transkribus.org/models/brazilian-19th-century-handwritten-documents) (ID 272569, PyLaia, 5.62% error rate on its own validation set).
- Run on 31 Dec 2026 from the model's "Try It" tab on the free plan, at 1 credit a page.
- Images: the same 10 public archive pages as in [the local model test](handwriting-model-test.md).
- Scored with the same script and reference readings (`../familia-vieira-htr/work/score.py` and `truth.py`).
- Transcripts are in `../familia-vieira-htr/work/out-transkribus/`.

## Scores

Each cell reads Transkribus / local model.

| Page (record) | Year | Full names | Name words | Characters, sample lines |
|---|---|---|---|---|
| 167982 | 1819 | 5/10 / 6/10 | 26/28 / 25/28 | 97% / 97% |
| 167983 | 1819-20 | 10/12 / 7/12 | 27/27 / 24/27 | 97% / 98% |
| 167993 | 1820 | 10/13 / 5/13 | 27/30 / 19/30 | 96% / 95% |
| 167918 | 1818 | 7/12 / 6/12 | 22/27 / 21/27 | 99% / 97% |
| 168023 | 1820 | 8/9 / 4/9 | 19/20 / 16/20 | 97% / 98% |
| 167373 | 1812 | 11/16 / 8/16 | 33/38 / 30/38 | 96% / 95% |
| 167095 | 1890 | 2/6 / 0/6 | 9/14 / 3/14 | 80% / 69% |
| 169413 | 1749 | 6/14 / 0/14 | 26/32 / 11/32 | 91% / 75% |
| 170396 | 1682 | 4/9 / 3/9 | 15/21 / 17/21 | 86% / 78% |
| 170161 | 1641 | 1/4 / 1/4 | 2/10 / 4/10 | 84% / 83% |
| **Total** | | **64/105 (61%) / 40/105 (38%)** | **206/247 (83%) / 170/247 (69%)** | **93% / 90%** |

## Where it differs

- It is worse on name words on the 1641 and 1682 pages, which are outside its 19th-century training.
- Surnames still fail in plausible ways: "Pitta" also came out as "Pelta" and "Pella".

## Left in the account

The 10 scans and their transcripts are saved under "My Transcriptions". Delete them there if you don't want them kept.
