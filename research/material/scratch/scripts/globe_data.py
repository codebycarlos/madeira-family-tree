#!/usr/bin/env python3
"""Writes visuals/data.js: Augusta and every ancestor, read from people/*.md.

Only names, years, places, parents, grades and archive record ids are written.
PLACES holds [longitude, latitude] from OpenStreetMap; Madeira points are parish churches.
"Estreito" is Estreito de Câmara de Lobos, whose books (PT/ABM/PCML03) hold those marriages,
not Estreito da Calheta. RELATIVES are not direct ancestors, so they have no page in people/.
"""
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = "augusta-vieira-cha-cha"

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
    "Turmero": {"at": [-67.48658, 10.22172], "region": "Aragua, Venezuela", "point": "Town centre"},
    "Maracay": {"at": [-67.58902, 10.23751], "region": "Aragua, Venezuela", "point": "City centre"},
    "Santos": {"at": [-46.33360, -23.96080], "region": "São Paulo, Brazil", "point": "City centre"},
}

RELATIVES = {
    "relative-joao-pita-1897": {
        "name": "João, brother of Antónia Pita", "born": "1897", "died": "1985", "relatedTo": "antonia-pita-1903",
        "relation": "Brother of", "source": "From a margin note in the archive catalogue.",
        "events": [["Died", "Maracay", 1985]], "parents": []},
    "relative-joao-vieira-alves": {
        "name": "João Vieira Alves", "died": "1950", "relatedTo": START, "relation": "Father-in-law of",
        "source": "A note on his 1928 marriage entry in the Madeira archive says he died on 1950 at the Santa Casa hospital in Santos, Brazil (doc. 68, maço 4). The family accepts this official note as enough. The supporting document it cites has not been seen.",
        "events": [["Died", "Santos", 1950]], "parents": []},
}

EVENTS = {"born": "Born", "baptised": "Baptised", "married": "Married", "died": "Died"}

texts = {p.stem: p.read_text() for p in (ROOT / "people").glob("*.md") if p.read_text().startswith("---")}
meta = {pid: dict(re.findall(r"^(\w+): *(.*)$", t.split("---")[1], re.M)) for pid, t in texts.items()}
if START not in meta:
    sys.exit(f"people/{START}.md is missing, so data.js was left as it was")

generation, queue = {START: 0}, [START]
for pid in queue:
    for key in ("father", "mother"):
        parent = meta[pid].get(key)
        is_new = parent in meta and parent not in generation
        if is_new:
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


def record(pid):
    p = meta[pid]
    years = {key: year_of(pid, key) for key in EVENTS if year_of(pid, key)}
    data = {"name": p.get("name", pid), "gen": generation[pid], **years,
            "events": [[EVENTS[key], place_of(pid, key), int(year[-4:])] for key, year in years.items() if place_of(pid, key)],
            "parents": [[p[k], p.get(k + "_grade", "")] for k in ("father", "mother") if p.get(k) in generation]}
    if p.get("spouse") in generation:
        data["spouse"] = p["spouse"]
    if re.fullmatch(r"\d+", p.get("marriage_record", "")):
        data |= {"record": p["marriage_record"], "recordGrade": p.get("marriage_grade", "")}
    return data


people = {pid: record(pid) for pid in generation} | RELATIVES
unmapped = {place for p in people.values() for _, place, _ in p["events"]} - PLACES.keys()
if unmapped:
    print(f"WARNING: listed but not on the map, add to PLACES: {', '.join(sorted(unmapped))}")

(ROOT / "visuals" / "data.js").write_text(
    "const PLACES = " + json.dumps(PLACES, ensure_ascii=False) + ";\n"
    "const PEOPLE = " + json.dumps(people, ensure_ascii=False) + ";\n")
placeless = sum(not p["events"] for p in people.values())
print(f"{len(generation)} people and {len(RELATIVES)} relatives, {placeless} with no recorded place")
