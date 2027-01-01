#!/usr/bin/env python3
"""tree.py check         : validate tree/people/*.md (links, grades, weakest_link, line tables)
                        and list Proven links that a doubtful marriage grade puts in question
tree.py update        : rewrite weakest_link and the tables in tree/lines/*.md
tree.py path PERSON   : show the best-supported route from PERSON to the root

weakest_link is the lowest grade on that route. It is none where every link on the way is Confirmed."""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONFIG = json.load(open(os.path.join(ROOT, "family.json"), encoding="utf-8"))
SCORE = {"Confirmed": 4, "Proven": 4, "Archive record": 3, "Probable": 2, "Possible": 1}
LABEL = {v: k for k, v in SCORE.items()}
# The youngest generation. Everything is drawn from these people alike.
STARTS = [CONFIG["root_person"], *CONFIG["extra_roots"]]
STARTS = STARTS[1:] + STARTS[:1]
TABLE = re.compile(r"(<!-- tree:([\w-]+)(?: stop:([\w-]+))? -->\n).*?(<!-- /tree -->)", re.S)


def path_of(person):
    return os.path.join(ROOT, "tree", "people", person + ".md")


def load():
    people = {}
    for file in sorted(os.listdir(os.path.join(ROOT, "tree", "people"))):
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
    best, child_of, queue = {root: SCORE["Proven"]}, {}, [root]
    while queue:
        current = queue.pop(0)
        for parent, grade in parents(people[current]):
            score = min(best[current], SCORE[grade])
            if score > best.get(parent, 0):
                best[parent], child_of[parent] = score, current
                queue.append(parent)
    # Other roots only fill in people the first root does not reach, so its grades never change.
    for extra in CONFIG.get("extra_roots", []):
        own = walk(people, extra)
        for name, (score, child) in own.items():
            if name not in best:
                best[name] = score
                if child:
                    child_of[name] = child
    return best, child_of


def walk(people, root):
    found, queue = {root: (SCORE["Proven"], None)}, [root]
    while queue:
        current = queue.pop(0)
        for parent, grade in parents(people[current]):
            score = min(found[current][0], SCORE[grade])
            if score > found.get(parent, (0, None))[0]:
                found[parent] = (score, current)
                queue.append(parent)
    return found


def family_known(people):
    """The root and everyone reached by Confirmed links alone. Their pages have weakest_link: none."""
    queue = [CONFIG["root_person"], *CONFIG.get("extra_roots", [])]
    known = set(queue)
    for name in queue:
        for parent, grade in parents(people[name]):
            if grade == "Confirmed" and parent not in known:
                known.add(parent)
                queue.append(parent)
    return known


def reachable(people, start):
    found, queue = {start}, [start]
    for name in queue:
        for parent, _ in parents(people[name]):
            if parent in people and parent not in found:
                found.add(parent)
                queue.append(parent)
    return found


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


def grade_conflicts(people):
    """Proven links that a Probable or Possible marriage grade puts in doubt, as (child, role, parent).

    own: the child's only record is their own marriage. parent: the parent's own marriage is doubtful."""
    weak = ("Probable", "Possible")
    own, parent = [], []
    for name, p in people.items():
        for role in ("father", "mother"):
            if p[role] == "unknown" or p[role + "_grade"] != "Proven":
                continue
            if p.get("marriage_grade") in weak and p.get("parent_records") == f"[{p.get('marriage_record')}]":
                own.append((name, role, p[role]))
            if people[p[role]].get("marriage_grade") in weak:
                parent.append((name, role, p[role]))
    return own, parent


def report_conflicts(people):
    """Print both lists. A warning: it does not fail the check."""
    titles = ("Proven parent resting only on the child's own Probable or Possible marriage",
              "Proven link to a parent whose marriage is Probable or Possible")
    for title, links in zip(titles, grade_conflicts(people)):
        print(f"{title}: {len(links)} links")
        for child, role, parent in links:
            print(f"  {child} {role} {parent}")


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
    known = family_known(people)
    for name in people:
        with open(path_of(name), encoding="utf-8") as f:
            text = f.read()
        label = "none" if name in known else LABEL[best[name]]
        yield path_of(name), text, re.sub(r"(?m)^weakest_link: .*$", f"weakest_link: {label}", text, count=1)
    folder = os.path.join(ROOT, "tree", "lines")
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
        while person in child_of:
            child = child_of[person]
            grade = next(g for parent, g in parents(people[child]) if parent == person)
            print(f"{people[person]['name']} ({person})\n  {grade}")
            person = child
        print(people[person]["name"])
        return
    unreached = set(people) - set(best)
    if unreached:
        sys.exit("not connected to the root: " + ", ".join(sorted(unreached)))
    if sys.argv[1] == "check":
        report_conflicts(people)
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
