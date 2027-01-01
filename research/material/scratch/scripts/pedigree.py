#!/usr/bin/env python3
"""Draws visuals/pedigree.svg: Augusta's ancestors, read from people/*.md."""
import html, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
START, DEPTH = "augusta-vieira-cha-cha", 5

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


W, ROW, COL, BOX = 2204, 44, 272, 248
boxes, links, rows = [], [], [0]


def place(pid, gen):
    kids = [(place(p, gen + 1), g) for p, g in parents(pid)] if gen < DEPTH else []
    if kids:
        y = sum(k[1] for k, _ in kids) / len(kids)
    else:
        y = 150 + rows[0] * ROW
        rows[0] += 1
    x = 24 + (gen + 2) * COL
    for (kx, ky), grade in kids:
        dash = "" if grade in ("Proven", "Confirmed") else ' stroke-dasharray="5 4"'
        links.append(f'<path d="M{x + BOX} {y} H{x + BOX + 12} V{ky} H{kx}" fill="none" stroke="#8a94a6" stroke-width="1.5"{dash}/>')
    older = ancestors(pid, set())
    note = year(pid)
    if not kids and older:
        note += f" · +{len(older)} earlier"
    boxes.append(
        f'<rect x="{x}" y="{y - 19}" width="{BOX}" height="38" rx="6" fill="#fff" stroke="#cbd2dc"/>'
        f'<text x="{x + 10}" y="{y - 3}" font-size="13" font-weight="600" fill="#16202e">{html.escape(people[pid]["name"][:34])}</text>'
        f'<text x="{x + 10}" y="{y + 13}" font-size="11" fill="#5b6678">{note}</text>')
    return x, y


ax, ay = place(START, 0)


def relative(column, y, name, note):
    x = 24 + column * COL
    boxes.append(
        f'<rect x="{x}" y="{y - 19}" width="{BOX}" height="38" rx="6" fill="#fff" stroke="#cbd2dc"/>'
        f'<text x="{x + 10}" y="{y - 3}" font-size="13" font-weight="600" fill="#16202e">{name}</text>'
        f'<text x="{x + 10}" y="{y + 13}" font-size="11" fill="#5b6678">{note}</text>')


relative(1, ay - 30, "Lino Mateo Vieira Vieira", "b. 1970")
relative(1, ay + 30, "Margarita Salazar Jimenez", "")
for name, y in (("Carlos Vieira", ay - 30), ("Claudia Patricia Vieira", ay + 30)):
    relative(0, y, name, "")
    links.append(f'<path d="M{24 + BOX} {y} H{24 + BOX + 12}" stroke="#8a94a6" stroke-width="1.5"/>')
    links.append(f'<path d="M{24 + BOX + 12} {y} H{24 + COL}" stroke="#8a94a6" stroke-width="1.5"/>')
links.append(f'<path d="M{24 + BOX + 12} {ay - 30} V{ay + 30}" stroke="#8a94a6" stroke-width="1.5"/>')
links.append(f'<path d="M{24 + COL + BOX} {ay - 30} H{24 + COL + BOX + 12} V{ay} H{ax}" fill="none" stroke="#8a94a6" stroke-width="1.5"/>')
H = 150 + rows[0] * ROW + 30
heads = [("Me and my sister", ""), ("Mum and dad", ""), ("Grandmother", "")]
heads += [("Great-" * n, f"grandparents ({n})") for n in range(1, 6)]


svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica, Arial, sans-serif">',
       f'<rect width="{W}" height="{H}" fill="#f7f8fa"/>',
       '<text x="24" y="44" font-size="28" font-weight="700" fill="#16202e">Ancestors of Augusta Vieira Chá-Chá</text>',
       '<text x="24" y="70" font-size="14" fill="#5b6678">Read left to right. Solid line: proven from a record, or confirmed by family. Dashed: probable or possible.</text>']
for i, (top, bottom) in enumerate(heads):
    for line, y in ((top, 104), (bottom, 119)):
        svg.append(f'<text x="{24 + i * COL}" y="{y}" font-size="11" font-weight="700" fill="#5b6678">{line.upper()}</text>')
(ROOT / "visuals" / "pedigree.svg").write_text("\n".join(svg + links + boxes + ["</svg>"]))
print(rows[0], "rows,", len(boxes), "boxes")
