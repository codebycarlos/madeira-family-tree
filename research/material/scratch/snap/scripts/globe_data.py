#!/usr/bin/env python3
"""Writes visuals/data.js: Augusta and every ancestor, read from people/*.md."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
START = "augusta-vieira-cha-cha"
texts = {p.stem: p.read_text() for p in (ROOT / "people").glob("*.md") if p.read_text().startswith("---")}
meta = {pid: dict(re.findall(r"^(\w+): *(.*)$", t.split("---")[1], re.M)) for pid, t in texts.items()}

generation, queue = {START: 0}, [START]
for pid in queue:
    for key in ("father", "mother"):
        parent = meta[pid].get(key)
        is_new = parent in meta and parent not in generation
        if is_new:
            generation[parent] = generation[pid] + 1
            queue.append(parent)


def year(pid):
    for key in ("born", "baptised", "married"):
        found = re.search(r"\b1[4-9]\d\d\b", meta[pid].get(key, ""))
        if found:
            return int(found.group())
    return None


def record(pid):
    p = meta[pid]
    return {"name": p.get("name", pid), "year": year(pid), "gen": generation[pid],
            "place": p.get("marriage_place", ""), "married": p.get("married", "")[:4],
            "record": p.get("marriage_record", ""),
            "parents": [[p[k], p.get(k + "_grade", "")] for k in ("father", "mother") if p.get(k) in generation]}


data = {pid: record(pid) for pid in generation}
(ROOT / "visuals" / "data.js").write_text("const PEOPLE = " + json.dumps(data, ensure_ascii=False) + ";\n")
print(len(data), "people,", min(d["year"] for d in data.values() if d["year"]), "earliest")
