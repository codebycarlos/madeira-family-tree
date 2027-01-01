#!/usr/bin/env python3
"""tree.py check         : validate people/*.md (links, grades, weakest_link, line tables)
tree.py update        : rewrite weakest_link and the tables in lines/*.md
tree.py path PERSON   : show the best-supported route from PERSON to the root

weakest_link is the lowest grade on that route, not counting the root person's own parent links."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = json.load(open(os.path.join(ROOT, "family.json"), encoding="utf-8"))
SCORE = {"Confirmed": 3, "Proven": 3, "Probable": 2, "Possible": 1}
LABEL = {v: k for k, v in SCORE.items()}
TABLE = re.compile(r"(<!-- tree:([\w-]+)(?: stop:([\w-]+))? -->\n).*?(<!-- /tree -->)", re.S)


def path_of(person):
    return os.path.join(ROOT, "people", person + ".md")


def load():
    people = {}
    for file in sorted(os.listdir(os.path.join(ROOT, "people"))):
        name = file[:-3]
        if not file.endswith(".md") or name in CONFIG["skip_people"]:
            continue
        with open(path_of(name), encoding="utf-8") as f:
            header = f.read().split("---\n")[1]
        people[name] = dict(line.split(": ", 1) for line in header.splitlines())
    return people


def parents(person):
    for role in ("father", "mother"):
        if person[role] != "unknown":
            yield person[role], person[role + "_grade"]


def weakest_links(people):
    root = CONFIG["root_person"]
    # The root's own links are left out: they lie under every route, so they would cap every score.
    start = [parent for parent, _ in parents(people[root])]
    best, child_of, queue = {root: 3} | dict.fromkeys(start, 3), dict.fromkeys(start, root), start
    while queue:
        current = queue.pop(0)
        for parent, grade in parents(people[current]):
            score = min(best[current], SCORE[grade])
            if score > best.get(parent, 0):
                best[parent], child_of[parent] = score, current
                queue.append(parent)
    return best, child_of


def check_links(people):
    errors = []
    for name, p in people.items():
        if p["id"] != name:
            errors.append(f"{name}: id is {p['id']}")
        for role in ("father", "mother"):
            known, grade = p[role] != "unknown", p[role + "_grade"]
            if known and p[role] not in people:
                errors.append(f"{name}: no file for {role} {p[role]}")
            if known != (grade in SCORE):
                errors.append(f"{name}: {role} is {p[role]} but its grade is {grade}")
    return errors


def table(people, best, start, stop):
    rows = ["| Gen | Person | Married | Father | Mother | Weakest link on the way up |", "|---|---|---|---|---|---|"]
    seen, level, generation = set(), [start], 1

    def link(person):
        return f"[{people[person]['name'].replace('[', '(').replace(']', ')')}](../people/{person}.md)"

    while level:
        above = []
        for name in level:
            if name in seen or name == stop:
                continue
            seen.add(name)
            p = people[name]
            cells = [f"{link(p[r])}, {p[r + '_grade']}" if p[r] != "unknown" else "unknown" for r in ("father", "mother")]
            rows.append(f"| {generation} | {link(name)} | {p.get('married', '')} | {cells[0]} | {cells[1]} | {LABEL[best[name]]} |")
            above += [parent for parent, _ in parents(p)]
        level, generation = above, generation + 1
    return "\n".join(rows) + "\n"


def expected_files(people, best):
    root = CONFIG["root_person"]
    above_parents = set(people) - {root} - {parent for parent, _ in parents(people[root])}
    for name in people:
        with open(path_of(name), encoding="utf-8") as f:
            text = f.read()
        label = LABEL[best[name]] if name in above_parents else "none"
        yield path_of(name), text, re.sub(r"(?m)^weakest_link: .*$", f"weakest_link: {label}", text, count=1)
    folder = os.path.join(ROOT, "lines")
    for file in sorted(os.listdir(folder)):
        with open(os.path.join(folder, file), encoding="utf-8") as f:
            text = f.read()
        yield os.path.join(folder, file), text, TABLE.sub(lambda m: m[1] + table(people, best, m[2], m[3]) + m[4], text)


def main():
    if len(sys.argv) < 2 or sys.argv[1] not in ("check", "update", "path"):
        sys.exit(__doc__)
    people = load()
    errors = check_links(people)
    if errors:
        sys.exit("\n".join(errors))
    best, child_of = weakest_links(people)
    if sys.argv[1] == "path":
        person = sys.argv[2]
        while person != CONFIG["root_person"]:
            child = child_of[person]
            grade = next(g for parent, g in parents(people[child]) if parent == person)
            print(f"{people[person]['name']} ({person})\n  {grade}")
            person = child
        print(people[person]["name"])
        return
    unreached = set(people) - set(best)
    if unreached:
        sys.exit("not connected to the root: " + ", ".join(sorted(unreached)))
    stale = [(path, new) for path, old, new in expected_files(people, best) if old != new]
    if sys.argv[1] == "update":
        for path, new in stale:
            with open(path, "w", encoding="utf-8") as f:
                f.write(new)
        print(f"{len(people)} people, {len(stale)} files updated")
    elif stale:
        sys.exit("run tree.py update; out of date: " + ", ".join(os.path.relpath(p, ROOT) for p, _ in stale))
    else:
        print(f"{len(people)} people, all links and tables are consistent")


if __name__ == "__main__":
    main()
