#!/usr/bin/env python3
"""Draws visuals/pedigree.svg: Carlos's ancestors, read from people/*.md."""
import html, pathlib, re

from tree import sides

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, DEPTH = "carlos-vieira", 7

texts = {path.stem: path.read_text() for path in (ROOT / "people").glob("*.md") if path.read_text().startswith("---")}
people = {pid: dict(re.findall(r"^(\w+): *(.*)$", text.split("---")[1], re.M)) for pid, text in texts.items()}


def parents(pid):
    return [(people[pid][k], people[pid].get(k + "_grade", "")) for k in ("father", "mother") if people[pid].get(k) in people]


def ancestors(pid, seen):
    for parent, _ in parents(pid):
        if parent not in seen:
            seen.add(parent)
            ancestors(parent, seen)
    return seen


def year(pid):
    p = people[pid]
    for key, mark in (("born", "b."), ("baptised", "bapt."), ("married", "m.")):
        found = re.search(r"\b1[4-9]\d\d\b", p.get(key, ""))
        if found:
            return f"{mark} {found.group()}"
    return ""


DASH = {"Confirmed": "", "Proven": "", "Archive record": ' stroke-dasharray="14 3"'}
W, ROW, COL, BOX = 2204, 44, 272, 248
boxes, links, rows = [], [], [0]


def place(pid, gen):
    kids = [(place(p, gen + 1), g) for p, g in parents(pid)] if gen < DEPTH else []
    if kids:
        y = sum(k[1] for k, _ in kids) / len(kids)
    else:
        y = 150 + rows[0] * ROW
        rows[0] += 1
    x = 24 + gen * COL
    for (kx, ky), grade in kids:
        dash = DASH.get(grade, ' stroke-dasharray="5 4"')
        links.append(f'<path d="M{x + BOX} {y} H{x + BOX + 12} V{ky} H{kx}" fill="none" stroke="#2f4858" stroke-width="1.5"{dash}/>')
    older = ancestors(pid, set())
    note = year(pid)
    if side[pid] == "both":
        note = " · ".join(filter(None, [note, "both sides"]))
    if not kids and older:
        note = " · ".join(filter(None, [note, f"+{len(older)} earlier"]))
    boxes.append(
        f'<rect x="{x}" y="{y - 19}" width="{BOX}" height="38" rx="6" fill="#fff" stroke="#dfe4e8"/>'
        f'<text x="{x + 10}" y="{y - 3}" font-size="13" font-weight="600" fill="#1c2730">{html.escape(people[pid]["name"][:34])}</text>'
        f'<text x="{x + 10}" y="{y + 13}" font-size="11" fill="#5b6872">{note}</text>')
    return x, y


side = sides(people)
ax, ay = place(START, 0)


# The sister is not an ancestor, so she has no page. She sits under the start and shares its parents.
sy = ay + 60
boxes.append(
    f'<rect x="24" y="{sy - 19}" width="{BOX}" height="38" rx="6" fill="#fff" stroke="#dfe4e8"/>'
    f'<text x="34" y="{sy + 4}" font-size="13" font-weight="600" fill="#1c2730">Claudia Patricia Vieira</text>')
links.append(f'<path d="M{24 + BOX} {sy} H{24 + BOX + 12} V{ay}" fill="none" stroke="#2f4858" stroke-width="1.5"/>')
rows[0] = max(rows[0], int((sy - 150) // ROW) + 1)
H = 150 + rows[0] * ROW + 30
heads = ["Carlos and Claudia", "Parents", "Grandparents", "Great-grandparents"]
heads += [f"{n}× great-grandparents" for n in range(2, DEPTH - 1)]


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="#f7f8fa"/>',
       '<text x="24" y="44" font-size="28" font-weight="700" fill="#1c2730">Ancestors of Carlos Vieira</text>',
       ]
for x, label, dash in ((24, "Proven or family-confirmed", ""), (250, "Archive record, scan not read", DASH["Archive record"]), (500, "Probable or possible", ' stroke-dasharray="5 4"')):
    svg.append(f'<path d="M{x} 66 h36" stroke="#2f4858" stroke-width="1.5"{dash}/><text x="{x + 44}" y="71" font-size="14" fill="#5b6872">{label}</text>')
for i, head in enumerate(heads):
    svg.append(f'<text x="{24 + i * COL}" y="108" font-size="12" font-weight="600" fill="#5b6872">{head}</text>')
(ROOT / "visuals" / "pedigree.svg").write_text("\n".join(svg + links + boxes + ["</svg>"]))
print(rows[0], "rows,", len(boxes), "boxes")
