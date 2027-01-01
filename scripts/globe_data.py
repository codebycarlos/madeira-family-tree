#!/usr/bin/env python3
"""Writes visuals/data.js: Carlos and every ancestor linked to him by solid steps only, read from people/*.md.

globe_data.py fernandes-spinola writes visuals/data-fernandes-spinola.js instead: every ancestor of the family reached by solid steps,
opening only their pages, never people/carlos-vieira.md, with no SITES or RELATIVES.

Only names, years, places, parents, grades and archive record ids are written.
PLACES holds [longitude, latitude] from OpenStreetMap; Madeira points are parish churches.
"Estreito" is Estreito de Câmara de Lobos, whose books (PT/ABM/PCML03) hold those marriages,
not Estreito da Calheta. RELATIVES are not direct ancestors, so they have no page in people/.
"""
import json, pathlib, re, sys

import tree
from tree import relations, sides

ROOT = pathlib.Path(__file__).resolve().parent.parent
JOINT = sys.argv[1:] == ["fernandes-spinola"]
if sys.argv[1:] and not JOINT:
    sys.exit("usage: globe_data.py [fernandes-spinola]")
START = "fernandes-spinola-family" if JOINT else "carlos-vieira"
NEVER_OPEN = {"carlos-vieira"} if JOINT else set()

PLACES = {
    "Funchal": {"at": [-16.90830, 32.64780], "region": "Madeira", "point": "Funchal cathedral"},
    "Canhas": {"at": [-17.11068, 32.69433], "region": "Madeira", "point": "Canhas parish church"},
    "Ponta do Sol": {"at": [-17.1046, 32.6801], "region": "Madeira", "point": "Church of Nossa Senhora da Luz"},
    "Estreito": {"at": [-16.98004, 32.67133], "region": "Madeira", "label": "Estreito de Câmara de Lobos",
                 "point": "Church of Nossa Senhora da Graça"},
    "Ribeira Brava": {"at": [-17.06449, 32.67113], "region": "Madeira", "point": "Church of São Bento"},
    "São Vicente": {"at": [-17.0471, 32.80375], "region": "Madeira", "point": "Church of São Vicente"},
    "Arco da Calheta": {"at": [-17.14726, 32.7137], "region": "Madeira", "point": "Church of Arco da Calheta"},
    "Calheta": {"at": [-17.17694, 32.72315], "region": "Madeira", "point": "Church of Espírito Santo"},
    "Madalena do Mar": {"at": [-17.1352, 32.6996], "region": "Madeira", "point": "Church of Santa Maria Madalena"},
    "Turmero": {"at": [-67.48658, 10.22172], "region": "Aragua, Venezuela", "point": "Town centre"},
    "Maracay": {"at": [-67.58902, 10.23751], "region": "Aragua, Venezuela", "point": "City centre"},
    "Santos": {"at": [-46.33360, -23.96080], "region": "São Paulo, Brazil", "point": "City centre"},
}

# Places only the family's map needs.
if JOINT:
    PLACES |= {
        "Machico": {"at": [-16.76592, 32.71887], "region": "Madeira", "point": "Church of Nossa Senhora da Conceição"},
        "Santo António da Serra": {"at": [-16.82053, 32.72423], "region": "Madeira", "point": "Village centre"},
        "Camacha": {"at": [-16.84487, 32.67944], "region": "Madeira", "point": "Parish centre"},
        "Santa Maria Maior, Funchal": {"at": [-16.89768, 32.64714], "region": "Madeira", "label": "Santa Maria Maior",
                                       "point": "Church of Santa Maria Maior (Socorro)"},
        "São Gonçalo": {"at": [-16.88225, 32.64948], "region": "Madeira", "point": "Church of São Gonçalo"},
        "Caniçal": {"at": [-16.73629, 32.73911], "region": "Madeira", "point": "Church of Caniçal"},
        "Porto da Cruz": {"at": [-16.82812, 32.77202], "region": "Madeira", "point": "Church of Porto da Cruz"},
        "Faial": {"at": [-16.85329, 32.78932], "region": "Madeira", "point": "Faial parish church"},
        "Turmero, Aragua, Venezuela": PLACES["Turmero"],
    }

RELATIVES = {
    "claudia": {"name": "Claudia Patricia Vieira", "relatedTo": "carlos-vieira", "relation": "Sister of", "lines": ["Augusta", "Alfredo"],
                "events": [], "parents": []},
    "relative-joao-pita-1897": {
        "name": "João, brother of Antónia Pita", "born": "1897", "died": "1985", "relatedTo": "antonia-pita-1903",
        "relation": "Brother of", "lines": ["Augusta"], "source": "From a margin note in the archive catalogue.",
        "events": [["Died", "Maracay", 1985]], "parents": []},
}

# Churches are the parish pins above. SITES are the other locations. "at" is OpenStreetMap ("osm" is the object).
# Every event here was read on a scan or comes from an archive entry. Never guess a burial place.
# "line" says whose ancestors the event is about, for the page's filter.
OSM = "https://www.openstreetmap.org/"
SITES = [
    {"name": "Canhas parish cemetery", "kind": "Parish cemetery", "at": [-17.11045, 32.69450],
     "osm": OSM + "way/134743123", "note": "Beside Canhas church. Only one burial below is recorded in a death entry.",
     "events": [{"line": "Augusta", "type": "burial", "year": 1864, "text": "Ana Pita, widow of João Coelho da Vera Cruz, died on 5 August 1864 and was buried in the parish cemetery.", "record": "42928"},
                {"line": "Augusta", "type": "died", "year": 1973, "text": "Francisco Vieira Chá-Chá died in Canhas. Burial place not recorded.",
                 "record": "729670"}]},
    {"name": "Lombo da Piedade", "kind": "Hamlet in Canhas", "at": [-17.11209, 32.69624], "osm": OSM + "node/3995321026",
     "note": "Marker shows the hamlet, not a house.",
     "events": [{"line": "Augusta", "type": "died", "year": 1870, "text": "Francisca de Jesus died here on 30 June 1870, aged 71, with no will.",
                 "record": "5992"}]},
    {"name": "Sé, Funchal cathedral", "kind": "Church", "at": [-16.90830, 32.64780], "osm": "", "note": "",
     "events": [{"line": "Augusta", "type": "slavery", "year": 1692, "text": "Manuel de Amil, held in slavery by João Barreto de Amil, married Felícia dos Santos here on 5 December 1692.",
                 "record": "491124"}]},
    {"name": "Canhas church registers", "kind": "Church", "at": [-17.11068, 32.69433], "osm": "",
     "note": "The household that held Maria and her son Manuel in slavery.",
     "events": [
         {"line": "Augusta", "type": "slavery", "year": 1693, "text": "Canhas entered Manuel de Amil's marriage, calling him a servant (servo) and his late mother Maria a slave of João Barreto de Amil.", "record": "169509"},
         {"line": "Augusta", "type": "slavery", "year": 1693, "text": "The will of D. Maria da Candelária, João Barreto's wife, promised freedom to a young woman, Maria (not Manuel's mother), and to a 'Manoel the elder'. That he is our Manuel is only possible.", "record": "5094"},
         {"line": "Augusta", "type": "burial", "year": 1708, "text": "João Barreto de Amil, who held Manuel in slavery, died. His will asked for burial in Nossa Senhora da Piedade; which chapel that is has not been identified.", "record": "5094"}]},
    {"name": "Rio de Janeiro", "kind": "Planned destination", "at": [-43.46384, -22.93815], "osm": OSM + "relation/2697338",
     "note": "Passport file only; arrival not proven. Marker shows the city.",
     "events": [{"line": "Augusta", "type": "emigration", "year": 1885, "text": "Paulino Vieira Chá-Chá, brother of João Vieira Chá-chá (born 1829), asked for a passport to Rio de Janeiro with his wife and three children.",
                 "record": "827556"}]},
]

EVENTS = {"born": "Born", "baptised": "Baptised", "married": "Married", "died": "Died"}

def header_of(pid):
    """The page's header fields, or None where there is no page or it must not be opened."""
    path = ROOT / "people" / f"{pid}.md"
    if pid in NEVER_OPEN or not path.is_file():
        return None
    text = path.read_text()
    return dict(re.findall(r"^(\w+): *(.*)$", text.split("---")[1], re.M)) if text.startswith("---") else None


# Carlos's map loads every page. the family's loads a page only when a solid step reaches it.
meta = {} if JOINT else {p.stem: h for p in (ROOT / "people").glob("*.md") if (h := header_of(p.stem)) is not None}
if JOINT and (head := header_of(START)) is not None:
    meta[START] = head
if START not in meta:
    sys.exit(f"people/{START}.md is missing, so nothing was written")

SOLID = {"Confirmed", "Proven", "Archive record"}
generation, queue = {START: 0}, [START]
for pid in queue:
    for key in ("father", "mother"):
        parent = meta[pid].get(key)
        if meta[pid].get(key + "_grade") not in SOLID or parent in generation:
            continue
        if JOINT and (head := header_of(parent)) is not None:
            meta[parent] = head
        if parent in meta:
            generation[parent] = generation[pid] + 1
            queue.append(parent)


def year_of(pid, key):
    """'1903', 'about 1836' or '': never the rest of the line, which can hold document numbers."""
    found = re.match(r"(about )?(1[4-9]\d\d)\b", meta[pid].get(key, ""))
    return found.group() if found else ""


def place_of(pid, key):
    if key == "married":
        return meta[pid].get("marriage_place", "")
    parts = re.sub(r"\(.*?\)", "", meta[pid].get(key, "")).split(",")
    return parts[1].strip() if len(parts) > 1 else ""


if JOINT:
    tree.CONFIG["root_person"] = START  # relations() words each ancestor from the root.
    SIDE, RELATION = {}, relations(meta)
    LINES = {"José Nelson": "jose-nelson-fernandes-fernandes-1964", "Marlene": "marlene-vieira-dos-santos",
             "José Luís": "jose-luis-spinola-rodrigues", "Elena": "elena-maria-carvalho-batista"}
else:
    SIDE, RELATION = sides(meta), relations(meta)
    LINES = {"Augusta": "augusta-vieira-cha-cha", "Alfredo": "alfredo-vieira-alves"}


def solid_ancestors(head):
    found, queue = {head}, [head]
    for pid in queue:
        for key in ("father", "mother"):
            parent = meta[pid].get(key)
            if parent in meta and parent not in found and meta[pid].get(key + "_grade") in SOLID:
                found.add(parent)
                queue.append(parent)
    return found


ANCESTORS = {line: solid_ancestors(head) for line, head in LINES.items()}


def lines_of(pid):
    """Whose line a person is on. Someone below every head shows under the lines above them: all for the start."""
    above = solid_ancestors(pid)
    return [line for line in LINES if pid in ANCESTORS[line]] or [line for line, head in LINES.items() if head in above] or list(LINES)


def record(pid):
    p = meta[pid]
    years = {key: year_of(pid, key) for key in EVENTS if year_of(pid, key)}
    if p.get("marriage_grade") not in SOLID:
        years.pop("married", None)
    data = {"name": p.get("name", pid), "gen": generation[pid], **({} if JOINT else {"side": SIDE[pid]}), "toStart": RELATION[pid], "lines": lines_of(pid), **years,
            "events": [[EVENTS[key], place_of(pid, key), int(year[-4:])] for key, year in years.items() if place_of(pid, key)],
            "parents": [[p[k], p.get(k + "_grade", "")] for k in ("father", "mother") if p.get(k) in generation and p.get(k + "_grade") in SOLID]}
    if p.get("spouse") in generation:
        data["spouse"] = p["spouse"]
    if p.get("marriage_grade") in SOLID and re.fullmatch(r"\d+", p.get("marriage_record", "")):
        data |= {"record": p["marriage_record"], "recordGrade": p.get("marriage_grade", "")}
    return data


if JOINT:
    RELATIVES, SITES = {}, []
people = {pid: record(pid) for pid in generation} | RELATIVES
unmapped = {place for p in people.values() for _, place, _ in p["events"]} - PLACES.keys()
if unmapped:
    print(f"WARNING: listed but not on the map, add to PLACES: {', '.join(sorted(unmapped))}")

if JOINT:
    used = {place for p in people.values() for _, place, _ in p["events"]}
    PLACES = {name: point for name, point in PLACES.items() if name in used}
(ROOT / "visuals" / ("data-fernandes-spinola.js" if JOINT else "data.js")).write_text(
    "const PLACES = " + json.dumps(PLACES, ensure_ascii=False) + ";\n"
    "const PEOPLE = " + json.dumps(people, ensure_ascii=False) + ";\n"
    "const SITES = " + json.dumps(SITES, ensure_ascii=False) + ";\n")
placeless = sum(not p["events"] for p in people.values())
print(f"{len(generation)} people and {len(RELATIVES)} relatives, {placeless} with no recorded place")
