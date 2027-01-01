# Scripts and page format

## Scripts

They need Python 3 and nothing else.

| Command | What it does | Uses the internet |
|---|---|---|
| `scripts/q.py amil escrava` | Finds entries whose title or notes contain every word | No |
| `scripts/tree.py check` | Checks that every link, grade and table agrees | No |
| `scripts/tree.py update` | Rewrites `weakest_link` and the tables in `tree/lines/` | No |
| `scripts/tree.py path PERSON` | Shows the route from a person down to the youngest generation | No |
| `scripts/fetch.py URL` | Fetches a page slowly and keeps a copy in `cache/` | Yes |
| `scripts/img.py ID` | Saves a record's scans in `img/` | Yes |
| `scripts/harvest.py` | Refills `research/records.db` from the searches in `family.json` | Yes |

After editing a page in `tree/people/`, run `scripts/tree.py update`.

## How sure we are

Every link from a person to a parent has its own grade.

| Grade | Meaning |
|---|---|
| Confirmed | The family confirmed it from their own knowledge |
| Proven | Someone read the record, it names the parents, and no rival fits |
| Archive record | The official archive entry names the parents and no one else fits; the scan has not been read |
| Probable | The names, place and dates fit, but there is a rival, an unclear word or another doubt |
| Possible | The match rests on a catalogue title, a doubtful reading or a printed book. Do not build on it |

- **Each grade covers one step only.** A Proven step can sit above a Probable one. `weakest_link` on each page gives the lowest grade on the best route down to the youngest generation. It is `none` where every step on the way is Confirmed.
- **When two reports disagree, the page normally uses the lower grade.** It uses the higher one only where a later report resolved the disagreement.

## Page format

Each page in `tree/people/` starts with a block of `key: value` lines. The scripts read these keys:

- `id` is the file name. The ending tells people with the same name apart:
  - `-1866` is a birth year.
  - `-m1861` is a marriage year.
  - `-parent-m1616` means a parent of someone who married in 1616.
  - `-grandparent-m1754` means a grandparent of someone who married in 1754.
- `father` and `mother` hold another page's `id`, or `unknown`.
- `father_grade` and `mother_grade` hold a grade, or `none` when the parent is unknown.
- `parent_records` and `marriage_record` hold record numbers from the Madeira archive.

Names use modern Portuguese spelling, so a record may say Pitta, Manoel or Izabel.

## Starting another family's repository

1. Copy `scripts/` and `family.json`.
2. In `family.json`, set `root_person` and `extra_roots` to the `id`s of the people the tree starts from, and empty `skip_people`.
3. Replace the `harvest` searches. `harvest.py` and `img.py` only work with the Madeira archive, so records from elsewhere need their own collector.
4. Add pages to `tree/people/` in the format above.
5. In each page in `tree/lines/`, put `<!-- tree:PERSON -->` and `<!-- /tree -->` on separate lines, then run `scripts/tree.py update`.

## Building the pages

`scripts/tree_view.py` rebuilds the tree and `scripts/globe_data.py` rebuilds the map's data.
