#!/usr/bin/env python3
"""Writes one zoomable page for each of Lino's parents, read from people/*.md: visuals/tree.html (Augusta)
and visuals/tree-alfredo.html (Alfredo). The two lines are never drawn together.

tree_view.py fernandes-spinola writes visuals/tree-fernandes-spinola.html instead: every ancestor of the family, opening only their pages."""
import json, pathlib, re, sys

from tree import sides

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = set(json.loads((ROOT / "family.json").read_text()).get("skip_people", []))
linked = set()

# Story text is hand-written here from stories/*.md and checked against the person page. Never copy page text in.
# A title or sentence about a doubtful event must say so.
STORIES = {
    "maria-mother-of-manuel-de-amil": {
        "title": "An enslaved woman in 1600s Madeira",
        "text": ["Maria was an enslaved woman in Madeira in the 1600s.",
                 "When her son Manuel\u2019s marriage was entered in 1693, the entry called her one of the slaves of João Barreto de Amil.",
                 "She had died by then.",
                 "An entry of 1730 calls her Maria Barroza and does not say that she had been enslaved."],
        "event": "Recorded", "unknown": "Where she came from, when she was born and whether she was ever freed",
        "records": ["169509", "169962"], "words": "slave slavery enslaved"},
    "manuel-de-amil-m1693": {
        "title": "Recorded as enslaved, married 1692",
        "text": ["Manuel was the son of Maria, an enslaved woman, and the records name no father for him.",
                 "He married Felícia dos Santos at the cathedral in Funchal in 1692, and the parish of Canhas entered the marriage in 1693.",
                 "That entry calls him the \u201cservo\u201d of João Barreto de Amil, and the archive catalogue calls him a slave."],
        "event": "Recorded", "unknown": "Who his father was and whether he was ever freed",
        "records": ["169509", "491124"], "words": "slave slavery enslaved"},
    "gaspar-afonso-parent-m1604": {
        "title": "Probably drowned at Ponta do Sol, 1613",
        "text": ["Gaspar Afonso probably drowned at Ponta do Sol in 1613.",
                 "He was probably buried in Canhas.",
                 "His second wife, Francisca Pires, had died in 1609."],
        "event": "Probably", "unknown": "Who his parents were and when he was born",
        "records": ["42120"], "words": "drowned drowning"},
    "manuel-nunes-barbeiro-m1684": {
        "title": "His parents came from Alfama, Lisbon",
        "text": ["Manuel Nunes married Maria das Neves in Canhas in 1684.",
                 "His mother and father had come from Santo Estêvão, in the Alfama part of Lisbon.",
                 "He was known as \u201cBarbeiro\u201d, a word that means barber."],
        "event": "Recorded", "unknown": "His parents\u2019 names and when he was born",
        "records": ["170408"], "words": "lisbon alfama"},
    "antonia-pita-1903": {
        "title": "Died in Turmero, Venezuela, 1997",
        "text": ["Antónia Pita, Augusta\u2019s mother, was born in 1903.",
                 "She married Francisco Vieira Chá-chá in Canhas in 1930, and he died in Canhas in 1973.",
                 "She died in Turmero, in the Venezuelan state of Aragua, in 1997."],
        "event": "Recorded", "unknown": "When she left Madeira",
        "records": ["729670", "164902"], "words": "venezuela turmero emigration"},
    "isabel-da-silva-mother-of-maria-1869": {
        "title": "Probably asked for a passport to Brazil, 1886",
        "text": ["In 1886 a single woman of 41 called Isabel da Silva Coelho asked for a passport to Brazil.",
                 "She was a daughter of José Coelho and Maria da Silva, so she is probably the Isabel da Silva in this tree.",
                 "A passport shows a plan to travel, not that she went."],
        "event": "Probably her. A passport does not show she went", "unknown": "Whether she travelled, arrived or stayed",
        "records": ["844414"], "words": "brazil passport emigration"},
}


def unquote(value):
    """Drops quotes only when they wrap the whole value, so a quoted nickname keeps both marks."""
    return value[1:-1] if len(value) > 1 and value[0] == value[-1] == '"' and '"' not in value[1:-1] else value


def names(raw):
    """The full name, and a shorter one for the card when a part of the name is unclear."""
    first = re.fullmatch(r"\[([^\]?]+ or [^\]?]+)\??\] (.+)", raw)
    if first:
        return f"{first[2]} (first name unclear: {first[1]})", f"{first[2]} ({first[1]}?)"
    last = re.fullmatch(r"(.+?) \[([^\]?]+ or [^\]?]+)\??\]", raw)
    if last:
        return f"{last[1]} (surname unclear: {last[2]})", f"{last[1]} ({last[2]}?)"
    return raw, ""


def year_of(value):
    """Only the year ever reaches the page, because some of these people may be living."""
    year = re.search(r"\b(?:1[4-9]|20)\d\d\b", value)
    if not year:
        return ""
    about = next((word + " " for word in ("about", "before", "after") if value.startswith(word)), "")
    return about + year.group() + (" (probably)" if "Probable" in value else "")


def read_person(path):
    """Copies named fields only. Never pass page text through: it can hold private details."""
    text = path.read_text()
    if path.stem in SKIP or not text.startswith("---"):
        return None
    linked.update(re.findall(r"arquivo-abm\.madeira\.gov\.pt/descriptions/(\d+)", text))
    meta = dict(re.findall(r"^(\w+): *(.*)$", text.split("---")[1], re.M))
    known = lambda key: meta.get(key, "") not in ("", "unknown", "none")
    name, short_name = names(unquote(meta.get("name", path.stem).strip()))
    person = {"n": name,
              "p": [[meta[k], meta.get(k + "_grade", ""), k] for k in ("father", "mother") if known(k)],
              "r": re.findall(r"\d+", meta.get("parent_records", ""))}
    if short_name:
        person["cn"] = short_name
    for short, key in (("b", "born"), ("c", "baptised"), ("m", "married"), ("d", "died")):
        if year_of(meta.get(key, "")):
            person[short] = year_of(meta[key])
    if known("spouse"):
        person["s"] = meta["spouse"]
    if known("marriage_place"):
        person["mp"] = meta["marriage_place"]
    if known("marriage_record"):
        person["mr"] = re.findall(r"\d+", meta["marriage_record"])
        person["mg"] = meta.get("marriage_grade", "")
    hint = re.search(r"-((?:great-)*)(parent|grandparent)-m(\d{4})$", path.stem)
    if hint:
        person["h"] = [hint[1] + {"parent": "child", "grandparent": "grandchild"}[hint[2]], hint[3], hint[1].count("great-") + (2 if hint[2] == "grandparent" else 1)]
    return person


JOINT = sys.argv[1:] == ["fernandes-spinola"]
if not JOINT:
    people = {p.stem: person for p in sorted((ROOT / "people").glob("*.md")) if (person := read_person(p))}
    root = json.loads((ROOT / "family.json").read_text())["root_person"]
    headers = {p.stem: dict(re.findall(r"^(\w+): *(.*)$", p.read_text().split("---")[1], re.M)) for p in (ROOT / "people").glob("*.md") if p.stem in people}
    for pid, side in sides(headers).items():
        if side:
            people[pid]["sd"] = side
    # The sister is not an ancestor, so she has no page.
    close_family = {"claudia": {"n": "Claudia Patricia Vieira", "p": people[root]["p"], "r": []}}
    if missing := sorted(set(STORIES) - set(people)):
        raise SystemExit("story for a person with no page: " + ", ".join(missing))
for path in (ROOT / "stories").glob("*.md"):
    linked.update(re.findall(r"arquivo-abm\.madeira\.gov\.pt/descriptions/(\d+)", path.read_text()))
PAGE = r"""<!doctype html>
<html lang="en">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>__FIRST__’s line</title>
<style>
:root{--ink:#1c2730;--muted:#5b6872;--edge:#7f888f;--proven:#2f4858;--archive:#0f7f78;--probable:#a85b00;--possible:#b3261e;--pick:#17567d;--bar:51px;--sheet:0px}
*{box-sizing:border-box}
[hidden]{display:none!important}
html,body{margin:0;height:100%;overflow:hidden;overscroll-behavior:none;background:#f7f8fa;color:var(--ink);font:14px/1.4 system-ui,-apple-system,"Segoe UI",sans-serif}
button,input{font:inherit;color:inherit}
button{cursor:pointer;background:#fff;border:1px solid #b9c1c9;border-radius:7px;padding:6px 11px;min-height:34px}
button:hover{background:#eef3f8}
button:disabled{opacity:.45;cursor:default}
:focus-visible{outline:3px solid var(--pick);outline-offset:1px}

#bands,#heads{position:fixed;left:0;right:0;pointer-events:none;overflow:hidden}
#bands{top:0;bottom:0}
#bands div{position:absolute;top:0;bottom:0;left:0}
#bands div::before{content:"";position:absolute;left:0;top:0;bottom:0;width:1px;background:#dfe4e8}
#bands div:first-child::before{display:none}
#heads{top:var(--bar);height:56px;background:#fffffff2;border-bottom:1px solid #cfd6dd}
#heads div{position:absolute;top:0;left:0;height:56px;padding:4px 0 0 8px;white-space:nowrap;overflow:hidden;font-size:11.5px;color:var(--muted)}
#heads b,#heads em,#heads span{display:block;line-height:1.3}
#heads b{font-size:12px;color:var(--ink)}
#heads em{font-style:normal;font-weight:700;font-size:12.5px;color:var(--ink);font-variant-numeric:tabular-nums}
#heads .tiny{overflow:visible;padding:14px 0 0 2px}
#heads #genback{width:auto;height:auto;padding:2px 8px;z-index:1;background:#fff;font-size:11px;border-radius:0 0 6px 0}

svg#tree{position:fixed;inset:0;width:100%;height:100%;cursor:grab;touch-action:none;user-select:none;-webkit-user-select:none}
svg#tree.drag{cursor:grabbing}
.node{cursor:pointer;outline:none}
.node rect{fill:#fff;stroke:var(--edge);vector-effect:non-scaling-stroke}
.node text{font-size:14px;font-weight:600;fill:var(--ink)}
.node .when{font-size:13px;font-variant-numeric:tabular-nums}
.node .lab,.node .none{font-weight:400;fill:var(--muted)}
.node .gen{font-size:12px;font-weight:700;fill:var(--ink);text-anchor:end;font-variant-numeric:tabular-nums}
.node .none{font-size:11px;font-style:italic}
.node .when.none{font-size:13px}
.node .end{stroke:var(--edge);stroke-width:2;fill:none}
.node.repeat rect{fill:#e3e6ec;stroke:#aab2bb}
.node.repeat text{font-weight:400}
.node:hover rect{stroke:var(--pick)}
.node:focus-visible rect{stroke:var(--pick);stroke-width:4}
.toggle{cursor:pointer;outline:none}
.toggle rect:not(.hit){fill:#fff;stroke:var(--edge);vector-effect:non-scaling-stroke}
.toggle:hover rect:not(.hit),.toggle:focus-visible rect:not(.hit){fill:#e6f0f6;stroke:var(--pick);stroke-width:2}
.toggle .hit{fill:transparent}
.toggle:focus-visible{outline:none}
.tale{pointer-events:none}
.tale circle{fill:#fff;stroke:var(--muted);stroke-width:1.6}
.tale path{fill:none;stroke:var(--muted);stroke-width:1.3;stroke-linejoin:round}
.toggle text{font-size:11px;font-weight:400;fill:var(--ink);text-anchor:middle;font-variant-numeric:tabular-nums}
.toggle text .big{font-size:13px;font-weight:700}
.link{fill:none;vector-effect:non-scaling-stroke}
.stub{fill:none;stroke:#8b959d;stroke-width:1.5;vector-effect:non-scaling-stroke}
.proven,.confirmed{stroke:var(--proven);stroke-width:2}
.archive{stroke:var(--archive);stroke-width:2}
.probable{stroke:var(--probable);stroke-width:2;stroke-dasharray:7 4}
.possible{stroke:var(--possible);stroke-width:2.5;stroke-dasharray:.1 5;stroke-linecap:round}
.ring{fill:#fff;stroke:var(--proven);stroke-width:1.8}
.badge circle{stroke:#fff;stroke-width:1.5}
.badge text{fill:#fff;font-size:13px;font-weight:700;text-anchor:middle}
.badge.probable,.badge.possible{stroke:none;stroke-dasharray:none}
.badge.probable circle{fill:var(--probable)}
.badge.possible circle{fill:var(--possible)}
.badge{cursor:pointer}
.sel .node:not(.route),.sel .toggle:not(.route),.sel .stub,.sel .ring:not(.route),.sel .square:not(.route),.sel .link:not(.route){opacity:.28}
.sel .link.route{stroke-width:4.5}
.square{fill:var(--archive);stroke:#fff;stroke-width:1}
.sel .link.route.proven,.sel .link.route.confirmed{stroke:var(--pick)}
.sel .link.route.probable{stroke-dasharray:10 5}
.sel .link.route.possible{stroke-dasharray:.1 8;stroke-width:6}
.node.route rect{stroke:var(--pick);stroke-width:2}
.node.picked rect{stroke:var(--pick);stroke-width:4;fill:#e6f0f6}
.far .node text,.far .node .end,.far .toggle,.far .ring,.far .square,.far .badge text{display:none}
.far .link,.far .stub{stroke-width:1.2}
.far .node.w0 rect{fill:var(--proven)}.far .node.w1 rect{fill:var(--probable)}.far .node.w2 rect{fill:var(--possible)}
.far .node.picked rect{fill:var(--pick)}

#bar{position:fixed;z-index:4;top:0;left:0;right:0;min-height:51px;display:flex;gap:7px;align-items:center;padding:6px 12px;background:#fff;border-bottom:1px solid #dde2e7}
#bar button{white-space:nowrap}
#menu{display:contents}
#more{display:none;order:2}
#back{order:-1}#me{order:1}#all{order:2}#fit{order:3}#deepest{order:3}#tales{order:4}
#bar .group{display:flex;order:5}
#bar .group button{border-radius:0;margin-left:-1px;min-width:36px}
#bar .group button:first-child{border-radius:7px 0 0 7px;margin:0}
#bar .group button:last-child{border-radius:0 7px 7px 0}
#search{position:relative;flex:1 1 260px;max-width:420px}
#q{width:100%;height:36px;padding:0 11px;border:1px solid #b9c1c9;border-radius:7px;font-size:16px;background:#fff}
#hits{position:absolute;z-index:5;top:42px;left:0;width:max(100%,360px);max-width:calc(100vw - 24px);max-height:min(60vh,480px);overflow:auto;background:#fff;border:1px solid #b9c1c9;border-radius:9px;box-shadow:0 8px 28px #0003}
#hits p{margin:0;padding:8px 12px;color:var(--muted);font-size:13px}
#hits [role=option]{padding:8px 12px;border-top:1px solid #edf0f2;cursor:pointer}
#hits [aria-selected=true]{background:#e6f0f6}
#hits small{display:block;color:var(--muted);font-size:12.5px}

#panel{position:fixed;z-index:2;top:var(--bar);right:0;bottom:0;width:370px;overflow:auto;overscroll-behavior:contain;background:#fff;border-left:1px solid #cfd6dd;box-shadow:-4px 0 18px #0001;padding:16px 18px calc(24px + env(safe-area-inset-bottom))}
#panel h2{margin:0 40px 2px 0;font-size:20px;line-height:1.25;outline:none}
#panel h3{margin:20px 0 6px;font-size:14px}
#panel p{margin:4px 0}
#close{position:absolute;top:12px;right:12px;min-width:34px;padding:0}
.muted{color:var(--muted);font-size:13px}
.verdict{margin:12px 0;padding:10px 12px;border-radius:8px;border-left:5px solid var(--proven);background:#eaf1f5}
.verdict b{display:block;font-size:16px}
.verdict.probable{border-color:var(--probable);background:#fdf1e0}
.verdict.possible{border-color:var(--possible);background:#fdeae8}
.strip{display:flex;gap:3px;margin:10px 0 2px}
.strip button,.strip span{flex:1;min-width:0;min-height:22px;height:22px;padding:0;border:0;border-radius:3px;background:var(--proven);color:#fff;font-size:12px;font-weight:700;line-height:22px;text-align:center;overflow:hidden}
.strip .archive{background:var(--archive)}
.strip .probable{background:var(--probable)}
.strip .possible{background:var(--possible)}
#panel .kin{margin-right:42px;font-size:16px;font-weight:600}
.story{margin:12px 0;padding:10px 12px;border:1px solid #dfe4e8;border-radius:8px;background:#f7f8fa}
#panel .story h3{margin:0 0 4px;font-size:15px}
.story dl{margin:8px 0;font-size:13px}
.source{display:block;margin:2px 0}
.source small{color:var(--muted);font-size:11.5px}
#panel details{margin:14px 0 0;border-top:1px solid #dde2e7}
#panel summary{cursor:pointer;font-weight:600;padding:10px 0;min-height:44px}
.weak{list-style:none;margin:0 0 12px;padding:0}
.weak li{margin:6px 0;padding:6px 10px;font-size:13px;border-left:3px dashed var(--probable);background:#fdf1e0}
.weak li.possible{border-left:4px dotted var(--possible);background:#fdeae8}
.ends{display:flex;justify-content:space-between;gap:12px;font-size:12px;color:var(--muted)}
.actions{display:flex;flex-wrap:wrap;gap:7px;margin:12px 0}
.chain{list-style:none;margin:0;padding:0}
.name{border:0;background:none;padding:2px 0;min-height:0;text-align:left;color:var(--pick);text-decoration:underline;text-underline-offset:2px}
.name:hover{background:none;color:#0f4160}
.step{margin:3px 0 3px 6px;padding:3px 8px 3px 14px;border-left:3px solid var(--proven);font-size:13px}
.step.archive{border-left-color:var(--archive)}
.step.probable{border-left:3px dashed var(--probable);background:#fdf1e0}
.step.possible{border-left:4px dotted var(--possible);background:#fdeae8}
.step b{margin-right:4px}
.step.probable b{color:#8a4a00}.step.possible b{color:var(--possible)}
.step .name{font-size:13px}
a{color:var(--pick)}
dl{display:grid;grid-template-columns:auto 1fr;gap:3px 12px;margin:0}
dt{color:var(--muted)}dd{margin:0}
#panel .facts{margin-top:14px}

#key{position:fixed;z-index:3;left:12px;bottom:calc(12px + var(--sheet) + env(safe-area-inset-bottom));max-width:310px;max-height:calc(100% - var(--bar) - var(--sheet) - 72px);overflow:auto;background:#fffffff5;border:1px solid #cfd6dd;border-radius:9px;padding:8px 12px;font-size:13px}
#key summary{cursor:pointer;font-weight:600}
#key ul{list-style:none;margin:6px 0 0;padding:0}
#key li{display:flex;gap:9px;align-items:center;margin:4px 0}
#key svg{flex:none}
#key .onlyfar{display:none}
#key.far .onlyfar{display:flex}
#lost{position:fixed;top:50%;left:50%;transform:translate(-50%,-50%);background:var(--pick);color:#fff;border:0;padding:12px 18px}
#whole{position:fixed;z-index:1;left:12px;top:calc(var(--bar) + 66px);background:var(--pick);color:#fff;border:0;font-weight:600}
#whole:hover,#lost:hover{background:#0f4160}
#branches button{position:fixed;white-space:nowrap;font-size:13px;font-weight:600;border:2px solid var(--proven);box-shadow:0 2px 10px #0003}
#book,#deep{width:min(440px,calc(100% - 24px));max-height:calc(100% - 24px);padding:14px 16px;border:1px solid #b9c1c9;border-radius:12px;color:var(--ink)}
#book::backdrop,#deep::backdrop{background:#1f2a3066}
#book h2,#deep h2{margin:0 0 8px;font-size:19px}
#book ul,#deep ol{list-style:none;padding:0;margin:0 0 10px;padding:0}
#book li button,#deep li button{display:block;width:100%;text-align:left;margin:6px 0;padding:8px 11px}
#book small,#deep small{display:block;color:var(--muted);font-size:12.5px}
@media (pointer:coarse){button{min-height:44px}.name,.strip button{min-height:32px}#q{height:44px}}
@media (max-width:760px){
  #bar{gap:6px;padding:6px 8px}
  #search{flex:1 1 0;min-width:0;max-width:none}
  #hits{position:fixed;top:var(--bar);left:8px;right:8px;width:auto;max-width:none}
  #bar button{padding:4px 8px;font-size:13px}
  #bar .group{display:none}
  #more{display:block}
  #menu{display:none;position:absolute;top:100%;right:6px;width:190px;flex-direction:column;gap:6px;padding:8px;background:#fff;border:1px solid #b9c1c9;border-radius:9px;box-shadow:0 8px 28px #0003}
  #menu.open{display:flex}
  #menu button{min-height:44px}
  #panel{top:auto;left:0;width:auto;height:48%;border-left:0;border-top:1px solid #cfd6dd;border-radius:14px 14px 0 0}
  body.searching #panel,body.searching #key{display:none}
}
@media (max-height:500px){
  #panel,body.searching #panel{display:block;top:var(--bar);left:auto;right:0;bottom:0;width:min(370px,48%);height:auto;border-top:0;border-left:1px solid #cfd6dd;border-radius:0}
  #panel[hidden]{display:none}
}
</style>
<noscript>This page needs JavaScript. Open the file in Chrome or Safari, not in a preview.</noscript>
<div id="bands"></div>
<svg id="tree" aria-label="Family tree"><g id="world"></g></svg>
<div id="branches"></div>
<div id="heads"><div id="genback" hidden>Generations back</div></div>
<div id="bar">
  <div id="search"><input id="q" type="search" enterkeyhint="search" autocomplete="off" spellcheck="false" placeholder="Search" role="combobox" aria-label="Find a person" aria-expanded="false" aria-controls="hits"><div id="hits" role="listbox" hidden></div></div>
  <button id="me">Back to me</button>
  <button id="more" aria-expanded="false" aria-controls="menu">More</button>
  <div id="menu">
    <button id="back" disabled title="Go back to the last person">&larr; Back</button>
    <button id="all">Expand all</button>
    <button id="fit">Fit tree</button>
    <button id="deepest">Furthest back</button>
    <button id="tales">Family stories</button>
  </div>
  <div class="group"><button id="out" aria-label="Zoom out">&minus;</button><button id="in" aria-label="Zoom in">+</button></div>
</div>
<button id="whole" hidden>Show full tree</button>
<details id="key"><summary>Key</summary><ul>
<li class="onlyfar"><svg width="46" height="14"><rect x="8" y="1" width="30" height="12" rx="3" fill="var(--proven)"/></svg>All links solid</li>
<li class="onlyfar"><svg width="46" height="14"><rect x="8" y="1" width="30" height="12" rx="3" fill="var(--probable)"/></svg>Includes a probable link</li>
<li class="onlyfar"><svg width="46" height="14"><rect x="8" y="1" width="30" height="12" rx="3" fill="var(--possible)"/></svg>Includes a possible link</li>
<li><svg width="46" height="14"><path class="link proven" d="M0 7H46"/></svg>Proven: record names parent</li>
<li><svg width="46" height="14"><path class="link confirmed" d="M0 7H46"/><circle class="ring" cx="36" cy="7" r="4"/></svg>Confirmed by family</li>
<li><svg width="46" height="14"><path class="link archive" d="M0 7H46"/><rect class="square" x="32" y="3" width="8" height="8"/></svg>Archive record: scan not read</li>
<li><svg width="46" height="14"><path class="link probable" d="M0 7H46"/></svg>Probable</li>
<li><svg width="46" height="14"><path class="link possible" d="M2 7H46"/></svg>Possible: do not rely on</li>
<li><svg width="46" height="18"><rect x="1" y="1" width="44" height="16" rx="4" fill="#e3e6ec" stroke="#aab2bb"/></svg>Repeated person</li>
<li><svg width="46" height="22"><g class="tale" transform="translate(23 11)"><circle r="10"/><path d="M-6-5C-4-6-1-5.5 0-4C1-5.5 4-6 6-5V5C4 4 1 4.5 0 6C-1 4.5-4 4-6 5ZM0-4V6"/></g></svg>Family story</li>
<li><svg width="46" height="18"><rect x="8" y="1" width="30" height="16" rx="4" fill="#fff" stroke="#b9c1c9"/><text x="23" y="13" font-size="11" text-anchor="middle" fill="#1c2730">+12</text></svg>Hidden ancestors, how far back they go, and their earliest year</li>
<li><b>Gen 3</b>generations back</li>
<li><b>–</b>date not found</li>
<li><b>b.</b>born <b>bap.</b>baptised <b>m.</b>married <b>d.</b>died</li>
<li><b>c.</b>about <b>bef.</b>before <b>aft.</b>after</li>
<li><b>?</b>probably, or reached by an uncertain link</li>
<li><i class="muted">child married 1650</i>no date of their own</li>
</ul></details>
<aside id="panel" aria-label="About this person" hidden></aside>
<button id="lost" hidden>Back to the tree</button>
<dialog id="book" aria-labelledby="booktitle"><h2 id="booktitle">Family stories</h2><ul id="booklist"></ul><button id="bookclose">Close</button></dialog>
<dialog id="deep" aria-labelledby="deeptitle"><h2 id="deeptitle">Furthest back</h2><p class="muted">Where the lines end: people with no parents found. Oldest first; with no date of their own, a child’s marriage counts as about 30 years later.</p><p id="deepsum"></p><ol id="deeplist"></ol><button id="deepclose">Close</button></dialog>
<script>
"use strict";
const DATA = __DATA__;
const people = DATA.people, linked = new Set(DATA.linked), STORIES = DATA.stories, ME = "carlos-vieira", SISTER = "claudia", MUM = "margarita-salazar-jimenez";
const BOX = 288, TALL = 44, COL = 416, ELBOW = 382, GUTTER = 20, PAIR = 52, APART = 66, OPEN_TO = innerWidth <= 760 ? 1 : 2, MAX = 2.5, FAR = 0.35;
const $ = id => document.getElementById(id);
const svg = $("tree"), world = $("world"), panel = $("panel"), q = $("q"), hits = $("hits");
const NS = "http://www.w3.org/2000/svg";
const make = (tag, attrs, parent, text) => {
  const e = parent.appendChild(document.createElementNS(NS, tag));
  for (const a in attrs) e.setAttribute(a, attrs[a]);
  if (text !== undefined) e.textContent = text;
  return e;
};
const esc = s => String(s).replace(/[&<>"]/g, c => ({"&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;"}[c]));
const has = id => Object.hasOwn(people, id);
for (const id in people) people[id].p = people[id].p.filter(p => has(p[0]));
const card = id => people[id].cn || people[id].n;
const BOOK = "M-6-5C-4-6-1-5.5 0-4C1-5.5 4-6 6-5V5C4 4 1 4.5 0 6C-1 4.5-4 4-6 5ZM0-4V6";
const small = () => innerWidth <= 760;

/* ---- who descends from whom, and the strongest line to each person ---- */
const GRADES = {
  Family: {css: "confirmed", weak: 0, word: "Family knowledge", why: "your family knows this first-hand"},
  Confirmed: {css: "confirmed", weak: 0, word: "Confirmed", why: "the family confirmed it"},
  Proven: {css: "proven", weak: 0, word: "Proven", why: "a record names the parent"},
  "Archive record": {css: "archive", weak: 0, word: "Archive record", why: "the official archive entry names the parents and no one else fits, but nobody has read the scan yet"},
  Probable: {css: "probable", weak: 1, word: "Probable", why: "it fits, but it is not certain"},
  Possible: {css: "possible", weak: 2, word: "Possible", why: "a lead only, do not rely on it"},
};
const grade = g => GRADES[g] || GRADES.Possible;
const kids = {}, sex = {};
for (const id in people) if (id !== SISTER) for (const [p, g, role] of people[id].p) { (kids[p] ||= []).push([id, g]); sex[p] = role; }
const near = {[ME]: 0}, home = {};
for (const queue = [ME]; queue.length;) {
  const id = queue.shift();
  for (const [p] of people[id].p) if (!(p in near)) { near[p] = near[id] + 1; home[p] = id; queue.push(p); }
}
const best = {[ME]: [0, 0, 0, 0]}, via = {};
const less = (a, b) => (a[0] - b[0] || a[1] - b[1] || a[2] - b[2] || a[3] - b[3]) < 0;
for (const todo = new Set([ME]); todo.size;) {
  let id;
  for (const t of todo) if (!id || less(best[t], best[id])) id = t;
  todo.delete(id);
  for (const [p, g] of people[id].p) {
    const w = grade(g).weak, from = best[id];
    const cost = [from[0] + (w === 2), from[1] + (w === 1), from[2] + (grade(g).css === "archive"), from[3] + 1];
    if (!best[p] || less(cost, best[p])) { best[p] = cost; via[p] = id; todo.add(p); }
  }
}
function route(id) {
  const steps = [];
  for (let p = id; via[p]; p = via[p]) {
    const [, g, role] = people[via[p]].p.find(x => x[0] === p);
    steps.unshift({child: via[p], parent: p, g: grade(g), raw: g, role, records: people[via[p]].r});
  }
  return steps;
}
/* For each depth a person sits at, the lowest worst-grade across the lines of that length. */
const memo = {};
const lines = id => memo[id] ||= id === ME ? {n: 1, depths: new Map([[0, 0]])} : (kids[id] || []).reduce((sum, [c, g]) => {
  const below = lines(c);
  below.depths.forEach((w, d) => sum.depths.set(d + 1, Math.min(sum.depths.get(d + 1) ?? 2, Math.max(w, grade(g).weak))));
  return {n: sum.n + below.n, depths: sum.depths};
}, {n: 0, depths: new Map()});
const worst = id => route(id).reduce((w, s) => Math.max(w, s.g.weak), 0);
const HEDGE = ["", "probably ", "possibly "];
const capital = s => s[0].toUpperCase() + s.slice(1);
function ancestors(id, seen = new Set()) {
  for (const [p] of people[id].p) if (!seen.has(p)) { seen.add(p); ancestors(p, seen); }
  return seen;
}

/* ---- dates, and how far back each person's ancestors go: worked out once ---- */
const shortYear = v => v.replace(/^about /, "c. ").replace(/^before /, "bef. ").replace(/^after /, "aft. ").replace(/ \(probably\)$/, "?");
const married = p => {
  const weak = p.mg ? grade(p.mg).weak : 0, v = shortYear(p.m);
  return weak === 2 ? "possibly " + v : weak && !v.endsWith("?") ? v + "?" : v;
};
/* At most birth (or baptism), marriage and death, all the person's own. */
const ownDates = p => [p.b ? ["b.", shortYear(p.b)] : p.c ? ["bap.", shortYear(p.c)] : null, p.m ? ["m.", married(p)] : null, p.d ? ["d.", shortYear(p.d)] : null].filter(Boolean);
/* A card always says whether birth and death are known; a dash is a date nobody has found. */
const WORDS = {"b.": "born", "bap.": "baptised", "m.": "married", "d.": "died"};
const cardDates = p => {
  const own = ownDates(p), get = (...names) => own.find(d => names.includes(d[0]));
  return [get("b.", "bap.") || ["b.", "–"], get("m."), get("d.") || ["d.", "–"]].filter(Boolean);
};
const noDate = p => p.h ? `${p.h[0]} married ${p.h[1]}` : "no date found";
const dateLine = p => ownDates(p).map(d => d.join(" ")).join(" · ") || noDate(p);
const yearOf = v => +/\d{4}/.exec(v)[0];
const ownYear = p => ["b", "c", "m"].filter(key => p[key]).map(key => ({
  year: yearOf(p[key]), text: shortYear(p[key]).replace(/\?$/, ""),
  weak: /probably/.test(p[key]) || (key === "m" && !!p.mg && grade(p.mg).weak > 0),
})).sort((a, b) => a.year - b.year || a.weak - b.weak)[0];
/* gen is the highest column among the ancestors, year their earliest own year. Either is marked weak
   when no route to it is free of probable or possible links. */
const reaches = {};
function reach(id) {
  if (reaches[id]) return reaches[id];
  const r = reaches[id] = {gen: 0, genWeak: false, old: null};
  const gen = (g, weak) => { if (g > r.gen || (g === r.gen && !weak)) { r.gen = g; r.genWeak = weak; } };
  const old = (y, weak) => { if (y && (!r.old || y.year < r.old.year || (y.year === r.old.year && !weak))) r.old = {year: y.year, text: y.text, weak}; };
  for (const [p, g] of people[id].p) {
    const weak = grade(g).weak > 0, above = reach(p), mine = ownYear(people[p]);
    gen(near[p], weak);
    if (above.gen) gen(above.gen, weak || above.genWeak);
    old(mine, weak || mine?.weak);
    old(above.old, weak || above.old?.weak);
  }
  /* A parent whose main box is nearer is still drawn one column beyond this one, as a repeat. */
  const top = Math.max(0, ...Object.values(near));
  if (people[id].p.length && near[id] < top) gen(near[id] + 1, people[id].p.every(([, g]) => grade(g).weak > 0));
  return r;
}
reach(ME);
const reachGen = id => `to Gen ${reach(id).gen}${reach(id).genWeak ? "?" : ""}`;
const reachYear = id => reach(id).old ? reach(id).old.text + (reach(id).old.weak ? "?" : "") : "";
const noParents = id => id !== MUM && !people[id].p.length;
const sideNote = p => p.sd === "both" ? "both sides" : "";

/* ---- words ---- */
const greats = d => d < 3 ? "" : d === 3 ? "great-" : `${d - 2}× great-`;
const relation = (id, d) => d === 1 ? sex[id] : greats(d) + "grand" + sex[id];
const sideOf = p => !p.sd ? "" : p.sd === "both" ? "both sides" : p.sd + "’s side";
const heading = c => ["You and Claudia", "Parents"][c] || capital(greats(c) + "grandparents");
const shortHeading = c => ["You", "Parents", "Grandpar.", "Great-gp", "2× gr-gp"][c] || `${c - 2}× gr-gp`;
function dates(p) {
  if (p.b) return "born " + p.b;
  if (p.c) return "baptised " + p.c;
  if (p.m) return HEDGE[p.mg ? grade(p.mg).weak : 0] + "married " + p.m;
  return "";
}
const called = id => people[id].n + (dates(people[id]) ? ` (${dates(people[id])})` : "");
const plural = (n, word) => `${n} ${word}${n === 1 ? "" : "s"}`;

/* ---- layout: only the open part of the tree, packed column by column ---- */
const START_OPEN = Object.keys(near).filter(id => near[id] < OPEN_TO && people[id].p.length);
let open = new Set(START_OPEN), nodes = new Map(), links = new Map(), picked = null, onRoute = new Map(), line = null;
const layers = ["stub", "link", "node", "badge"].map(() => make("g", {}, world));

/* The four grandparent branches: the first generation with four people. */
const depthIds = c => Object.keys(near).filter(id => near[id] === c);
let branchDepth = 2;
while (depthIds(branchDepth).length < 4 && depthIds(branchDepth + 1).length) branchDepth++;
const branches = depthIds(branchDepth).map(id => {
  let top = id;
  while (near[top] > branchDepth - 1) top = home[top];
  const hedge = worst(id), surname = card(id).split(" ").slice(1).join(" ") || card(id);
  const label = `${capital(greats(near[top]) + "grand" + sex[top])}\u2019s side: ${surname}${hedge ? ` (${HEDGE[hedge].trim()})` : ""}`;
  const button = $("branches").appendChild(document.createElement("button"));
  button.textContent = label;
  button.hidden = true;
  button.onclick = () => { const n = nodes.get(id); if (n) run(centred(n, small() ? 0.95 : 1)); };
  return {id, button};
});

function drop(n) { n.g.remove(); n.toggle?.remove(); n.tale?.remove(); }
function unlink(l) { [l.stub, l.path, l.ring, l.badge].forEach(e => e?.remove()); }
function wipe() {
  nodes.forEach(drop); links.forEach(unlink);
  nodes = new Map(); links = new Map();
}

function layout() {
  const seen = new Map(), joins = [];
  const put = (key, id, col, repeat, branch) => {
    const n = nodes.get(key) || {key, id, col, repeat, x: col * COL};
    n.branch = branch;
    seen.set(key, n);
    return n;
  };
  const place = (id, col, child, branch) => {
    const repeat = col > 0 && home[id] !== child;
    if (col === branchDepth && !repeat) branch = id;
    const n = put(repeat ? child + ">" + id : id, id, col, repeat, branch);
    const block = {all: [n], top: [], bottom: [], n};
    if (!repeat && open.has(id)) {
      const parts = people[id].p.map(([p]) => place(p, col + 1, id, branch));
      parts.forEach((part, i) => {
        let shift = 0;
        if (i) part.top.forEach((y, c) => {
          if (block.bottom[c] !== undefined) shift = Math.max(shift, block.bottom[c] + (c === col + 1 ? PAIR : APART) - y);
        });
        for (const m of part.all) { m.goal += shift; block.all.push(m); }
        part.top.forEach((y, c) => {
          block.top[c] = Math.min(block.top[c] ?? Infinity, y + shift);
          block.bottom[c] = Math.max(block.bottom[c] ?? -Infinity, part.bottom[c] + shift);
        });
        joins.push([n, part.n, people[id].p[i][1]]);
      });
      n.goal = parts.length ? parts.reduce((s, p) => s + p.n.goal, 0) / parts.length : 0;
    } else n.goal = 0;
    block.top[col] = block.bottom[col] = n.goal;
    return block;
  };
  if (line) {
    /* Only the people on the route, one to a generation, in a single row. */
    const steps = route(line.id);
    [ME, ...steps.map(s => s.parent)].forEach((id, col) => { put(id, id, col, false).goal = 0; });
    for (const s of steps) joins.push([seen.get(s.child), seen.get(s.parent), s.raw]);
  } else {
    const me = place(ME, 0).n, sister = put(SISTER, SISTER, 0, false);
    sister.goal = me.goal + (open.has(ME) ? PAIR / 2 : PAIR);
    if (open.has(ME)) {
      me.goal -= PAIR / 2;
      for (const [p, g] of people[SISTER].p) joins.push([sister, seen.get(p), g]);
    }
  }
  for (const [key, n] of nodes) if (!seen.has(key)) drop(n);
  const from = new Map(joins.map(([c, p]) => [p, c]));
  for (const n of seen.values()) if (n.y === undefined) n.y = from.get(n)?.y ?? n.goal;
  nodes = seen;
  const kept = new Map();
  for (const [c, p, g] of joins) {
    const key = c.id + ">" + p.id;
    kept.set(key, links.get(key) || drawLink(key, grade(g)));
    Object.assign(kept.get(key), {c, p});
  }
  for (const [key, l] of links) if (!kept.has(key)) unlink(l);
  links = kept;
  for (const n of nodes.values()) if (!n.g) drawNode(n);
  for (const n of nodes.values()) if (n.toggle && !n.repeat) {
    const isOpen = open.has(n.id), year = reachYear(n.id);
    label(n.toggle.lastChild, [isOpen ? "−" : "+" + n.behind, reachGen(n.id), year && (/^\d/.test(year) ? "from " + year : year)]);
    const tip = `${plural(n.behind, "ancestor")}. Goes back ${reachGen(n.id)}${year ? `; earliest year ${year}` : ""}.${year ? " The oldest generation and the oldest year may be different people." : ""}${reach(n.id).genWeak || reach(n.id).old?.weak ? " ? means it is reached by an uncertain link." : ""}`;
    n.toggle.firstChild.textContent = tip;
    n.toggle.setAttribute("aria-expanded", isOpen);
    n.toggle.setAttribute("aria-label", `${isOpen ? "Hide" : "Show"} the ancestors of ${people[n.id].n}. ${tip}`);
  }
  bounds = {x0: 0, x1: 0, y0: Infinity, y1: -Infinity};
  for (const n of nodes.values()) {
    bounds.x1 = Math.max(bounds.x1, n.x + BOX + (!n.repeat && noParents(n.id) ? 112 : 0)); bounds.y0 = Math.min(bounds.y0, n.goal - TALL / 2); bounds.y1 = Math.max(bounds.y1, n.goal + TALL / 2);
  }
  mark();
}
const act = (e, run) => {
  e.addEventListener("click", ev => { ev.stopPropagation(); run(false); });
  e.addEventListener("keydown", ev => { if (ev.key === "Enter" || ev.key === " ") { ev.preventDefault(); ev.stopPropagation(); run(true); } });
};
function fitText(e, text, room) {
  e.textContent = text;
  for (let n = text.length; n > 3 && e.getComputedTextLength() > room; n--) e.textContent = text.slice(0, n).trimEnd() + "…";
}
/* Up to three centred lines inside an expander; the first is the big one. */
function label(text, parts) {
  const rows = parts.filter(Boolean), at = rows.length > 2 ? [-8, 5, 17] : [-2, 13];
  text.textContent = "";
  rows.forEach((row, i) => make("tspan", {x: BOX + 45, y: at[i], ...(i ? {} : {class: "big"})}, text, row));
}
function expander(n) {
  const g = make("g", {class: "toggle", tabindex: 0, role: "button"}, layers[2]);
  make("title", {}, g);
  /* As tall as the closest two boxes are apart, so the touch area never reaches a neighbour. */
  make("rect", {class: "hit", x: BOX, y: -PAIR / 2, width: 92, height: PAIR}, g);
  make("rect", {x: BOX + 3, y: -23, width: 84, height: 46, rx: 7}, g);
  make("text", {}, g);
  return g;
}
function drawNode(n) {
  const p = people[n.id];
  const cost = best[n.id] || best[ME];
  n.g = make("g", {class: `node w${cost[0] ? 2 : cost[1] ? 1 : 0}${n.repeat ? " repeat" : ""}`, tabindex: 0, role: "button"}, layers[2]);
  const gen = n.col ? `Gen ${n.col}` : "", end = !n.repeat && noParents(n.id);
  n.g.setAttribute("aria-label", [p.n, gen, dateLine(p), sideNote(p), n.repeat ? "repeat" : "", end ? "no parents found" : "", !n.repeat && STORIES[n.id] ? "has a family story" : ""].filter(Boolean).join(", "));
  n.g.dataset.id = n.id;
  make("title", {}, n.g, [p.n, gen, dateLine(p), sideNote(p), end ? "No parents found" : ""].filter(Boolean).join(" · "));
  make("rect", {x: 0, y: -TALL / 2, width: BOX, height: TALL, rx: 7}, n.g);
  const tag = [n.repeat ? "repeat" : "", gen].filter(Boolean).join(" · ");
  fitText(make("text", {x: 18, y: -3}, n.g), card(n.id), BOX - 28 - (n.repeat ? 92 : gen ? 50 : 0));
  if (tag) make("text", {x: BOX - 8, y: -4, class: "gen"}, n.g, tag);
  const when = make("text", {x: 18, y: 16, class: "when"}, n.g), own = ownDates(p);
  const write = words => {
    when.textContent = "";
    cardDates(p).forEach(([name, year], i) => {
      make("tspan", {class: "lab"}, when, `${i ? " · " : ""}${words ? WORDS[name] : name} `);
      make("tspan", {}, when, year);
    });
  };
  if (!own.length) { when.setAttribute("class", "when none"); when.textContent = noDate(p); }
  else { write(true); if (when.getComputedTextLength() > BOX - 24) write(false); }
  if (end) {
    make("path", {class: "end", d: `M${BOX} 0h9m0 -7v14`}, n.g);
    make("text", {x: BOX + 14, y: 4, class: "none"}, n.g, "no parents found");
  }
  act(n.g, keyboard => { choose(n.id, n); if (keyboard) toPanel(); });
  n.g.addEventListener("focus", () => { if (n.g.matches(":focus-visible") && !visible(n)) run(centred(n, k)); });
  if (!n.repeat && STORIES[n.id]) {
    n.tale = make("g", {class: "tale"}, layers[3]);
    make("circle", {r: 10}, n.tale);
    make("path", {d: BOOK}, n.tale);
  }
  if (line || n.id === SISTER) return;
  if (n.repeat) {
    /* A repeat stands for a box elsewhere, so it always offers the way there. */
    n.toggle = expander(n);
    const on = p.p.length ? `continues ${reachGen(n.id)}` : "go to main box";
    n.toggle.firstChild.textContent = `Go to the main box for ${p.n}; ${on}`;
    n.toggle.setAttribute("aria-label", n.toggle.firstChild.textContent);
    label(n.toggle.lastChild, p.p.length ? ["→", "continues", reachGen(n.id)] : ["→", "main box"]);
    act(n.toggle, () => goMain(n));
  } else if (p.p.length) {
    n.behind = ancestors(n.id).size;
    n.toggle = expander(n);
    n.toggle.dataset.toggle = n.id;
    act(n.toggle, () => toggle(n));
  }
}
function drawLink(key, g) {
  const l = {g, stub: make("path", {class: "stub"}, layers[0]), path: make("path", {class: "link " + g.css}, layers[1])};
  l.path.dataset.link = key;
  if (g.css === "confirmed") l.ring = make("circle", {class: "ring", r: 4}, layers[1]);
  if (g.css === "archive") l.ring = make("rect", {class: "square", x: -4, y: -4, width: 8, height: 8}, layers[1]);
  return l;
}
function toggle(n) {
  if (open.has(n.id)) {
    const shut = id => { if (open.delete(id)) for (const [p] of people[id].p) if (home[p] === id) shut(p); };
    shut(n.id);
  } else for (const [p] of [[n.id], ...people[n.id].p]) if (p === n.id || home[p] === n.id) open.add(p);
  layout();
  run(open.has(n.id) ? showParents(n) : still(n));
}
/* The same zoom, moved only as far as needed to bring the new parents on screen. */
function showParents(n) {
  const v = still(n), a = area(), found = [...links.values()].filter(l => l.c === n).map(l => l.p);
  if (!found.length) return v;
  const x = v.sx + (found[0].x - n.x) * k, ys = found.map(p => v.sy + (p.goal - n.goal) * k);
  const right = x + (BOX + 92) * k, top = Math.min(...ys) - TALL / 2 * k, bottom = Math.max(...ys) + TALL / 2 * k;
  if (right > a.r - 8) v.sx -= Math.max(0, Math.min(right - a.r + 8, x - a.l - 8));
  if (top < a.t + 8) v.sy += a.t + 8 - top;
  else if (bottom > a.b - 8) v.sy -= Math.min(bottom - a.b + 8, top - a.t - 8);
  return v;
}
function goMain(n) {
  stop();
  const state = snapshot(), at = still(n);
  history.replaceState({...state, view: {id: n.key, sx: at.sx, sy: at.sy, k}}, "");
  history.pushState({n: state.n + 1}, "", address(picked));
  $("back").disabled = false;
  reveal(n.id);
  for (const [p] of [[n.id], ...people[n.id].p]) if (p === n.id ? people[p].p.length : home[p] === n.id) open.add(p);
  layout();
  const main = nodes.get(n.id);
  run(centred(main, Math.max(k, 0.9)));
  main.g.focus({preventScroll: true});
}
function reveal(id) { for (let c = home[id]; c; c = home[c]) open.add(c); }

/* ---- view: k is the scale, tx and ty the offset ---- */
let k = 1, tx = 0, ty = 0, bounds, anim = null, queued = false;
const calm = matchMedia("(prefers-reduced-motion: reduce)");
function area() {
  const a = {l: 0, t: $("heads").getBoundingClientRect().bottom, r: innerWidth, b: innerHeight};
  const p = panel.getBoundingClientRect(), whole = $("whole").getBoundingClientRect();
  if (whole.height) a.t = whole.bottom;
  if (p.width) { if (p.left > 0) a.r = p.left; else a.b = p.top; }
  const key = $("key").getBoundingClientRect();
  if (!$("key").open && key.height) a.b = Math.min(a.b, key.top - 4);
  return a;
}
const fitScale = (b = bounds, a = area()) => Math.min((a.r - a.l - 50) / (b.x1 - b.x0), (a.b - a.t - 50) / (b.y1 - b.y0));
/* In line view names stay at least 12px: 14px type at this scale. */
const limit = s => Math.min(MAX, Math.max(line ? 0.86 : Math.min(0.8 * fitScale(), 0.6), s));
function clampPan() {
  /* A short phone leaves less than 240px of tree; a fixed margin would push the chosen box under a button. */
  const a = area(), m = Math.min(120, (a.b - a.t) / 2, (a.r - a.l) / 2);
  tx = Math.min(a.r - m - bounds.x0 * k, Math.max(a.l + m - bounds.x1 * k, tx));
  ty = Math.min(a.b - m - bounds.y0 * k, Math.max(a.t + m - bounds.y1 * k, ty));
}
const visible = (n, a = area()) => {
  const x = tx + n.x * k, y = ty + n.y * k;
  return x + BOX * k > a.l && x < a.r && y + TALL / 2 * k > a.t && y - TALL / 2 * k < a.b;
};
const heads = [];
for (let c = 0; c <= Math.max(...Object.values(best).map(b => b[3])); c++) {
  /* The earliest own year of each person who has any date. */
  const ids = depthIds(c), known = ids.filter(id => ownDates(people[id]).length), years = ids.map(id => ownYear(people[id])).filter(Boolean);
  const all = years.map(y => +y.year), hedged = years.some(y => y.weak || /[a-z]/.test(y.text));
  const range = all.length ? `${hedged ? "c. " : ""}${Math.min(...all)}${new Set(all).size > 1 ? "–" + Math.max(...all) : ""}` : "";
  const dated = known.length ? ` · ${known.length} of ${ids.length} dated` : "";
  const band = $("bands").appendChild(document.createElement("div")), head = $("heads").appendChild(document.createElement("div"));
  band.className = c % 2 ? "odd" : "";
  head.innerHTML = "<em></em><b></b><span></span>";
  heads.push({c, band, head, num: head.firstChild, title: head.children[1], sub: head.lastChild, range, dated});
}
function paint() {
  queued = false;
  world.setAttribute("transform", `translate(${tx} ${ty}) scale(${k})`);
  const far = k < FAR;
  svg.classList.toggle("far", far);
  $("key").classList.toggle("far", far);
  const w = COL * k, last = Math.floor(bounds.x1 / COL), every = Math.ceil(26 / w);
  for (const h of heads) {
    const shown = h.c <= last, x = tx + (h.c * COL - GUTTER) * k;
    h.band.hidden = h.head.hidden = !shown;
    if (!shown) continue;
    h.band.style.transform = h.head.style.transform = `translateX(${x}px)`;
    h.band.style.width = h.head.style.width = w + "px";
    const tiny = w < 75;
    h.head.className = tiny ? "tiny" : "";
    const long = line && h.c === 0 ? "You" : heading(h.c);
    h.num.textContent = tiny ? (h.c % every ? "" : h.c) : h.c ? `Gen ${h.c}` : "";
    h.title.textContent = tiny ? "" : w < 205 ? shortHeading(h.c) : long;
    h.sub.textContent = tiny || line || w < 100 ? "" : h.range + (w < 250 ? "" : h.dated);
    h.num.style.marginLeft = h.title.style.marginLeft = h.sub.style.marginLeft = Math.max(0, Math.min(-x, w - (w < 250 ? 100 : 245))) + "px";
  }
  $("genback").hidden = w >= 75;
  /* Zoomed out, the book keeps its size on screen so it can still be found. */
  for (const n of nodes.values()) n.tale?.setAttribute("transform", far ? `translate(${n.x + BOX / 2} ${n.y}) scale(${0.8 / k})` : `translate(${n.x + BOX - 8} ${n.y - TALL / 2})`);
  const a = area();
  labelBranches(far && !line, a);
  $("lost").hidden = !!anim || [...nodes.values()].some(n => visible(n, a));
}
function labelBranches(shown, a) {
  const spots = [];
  for (const b of branches) {
    b.button.hidden = true;
    const root = shown && nodes.get(b.id);
    if (!root) continue;
    let low = Infinity, high = -Infinity;
    for (const n of nodes.values()) if (n.branch === b.id) { low = Math.min(low, n.y); high = Math.max(high, n.y); }
    const x = tx + (root.x + BOX / 2) * k, y = ty + (low + high) / 2 * k;
    if (ty + high * k < a.t || ty + low * k > a.b) continue;
    b.button.hidden = false;
    spots.push({b, x, y});
  }
  /* Pushed down past the label above, then back up if the last one ran off the bottom. */
  spots.sort((p, q) => p.y - q.y);
  let floor = a.t + 4;
  for (const s of spots) {
    s.h = s.b.button.offsetHeight;
    s.top = Math.max(floor, s.y - s.h / 2);
    floor = s.top + s.h + 4;
  }
  let ceiling = a.b - 4;
  for (const s of [...spots].reverse()) {
    s.top = Math.min(s.top, ceiling - s.h);
    ceiling = s.top - 4;
  }
  for (const s of spots) {
    s.b.button.style.left = Math.max(a.l + 4, Math.min(a.r - s.b.button.offsetWidth - 4, s.x)) + "px";
    s.b.button.style.top = s.top + "px";
  }
}
function draw() { if (!queued) { queued = true; requestAnimationFrame(paint); } }
function settle() {
  for (const n of nodes.values()) {
    n.g.setAttribute("transform", `translate(${n.x} ${n.y})`);
    n.toggle?.setAttribute("transform", `translate(${n.x} ${n.y})`);
  }
  for (const l of links.values()) {
    const x = l.c.x + ELBOW;
    l.stub.setAttribute("d", `M${l.c.x + BOX} ${l.c.y}H${x}`);
    const start = onRoute.has(l.c.id + ">" + l.p.id) ? `M${l.c.x + BOX} ${l.c.y}H${x}` : `M${x} ${l.c.y}`;
    l.path.setAttribute("d", `${start}V${l.p.y}H${l.p.x}`);
    l.ring?.setAttribute("transform", `translate(${l.p.x - 9} ${l.p.y})`);
    l.badge?.setAttribute("transform", `translate(${l.p.x - 17} ${l.p.y})`);
  }
}
/* Moves the point `at` to the screen place (sx, sy) at scale `to`, while boxes slide to their new rows. */
function run({at, sx, sy, to}, ms = 350) {
  stop();
  const k0 = k, k1 = limit(to), x0 = tx + at.x * k, y0 = ty + at.y * k, began = performance.now();
  for (const n of nodes.values()) n.from = n.y;
  const step = e => {
    for (const n of nodes.values()) n.y = n.from + (n.goal - n.from) * e;
    k = k0 * (k1 / k0) ** e;
    tx = x0 + (sx - x0) * e - at.x * k; ty = y0 + (sy - y0) * e - at.y * k;
    settle();
  };
  const finish = () => { anim = null; step(1); clampPan(); paint(); };
  if (!ms || calm.matches) return finish();
  const tick = now => {
    const t = Math.min(1, Math.max(0, (now - began) / ms));
    if (t === 1) return finish();
    step(1 - (1 - t) ** 3); paint();
    anim.frame = requestAnimationFrame(tick);
  };
  anim = {k1, at, frame: requestAnimationFrame(tick)};
}
function stop() {
  if (!anim) return;
  cancelAnimationFrame(anim.frame);
  const {at} = anim, sy = ty + at.y * k;
  anim = null;
  for (const n of nodes.values()) n.y = n.goal;
  ty = sy - at.y * k;
  settle(); draw();
}
const still = n => ({at: n, sx: tx + n.x * k, sy: ty + n.y * k, to: k});
function centred(n, to) {
  const a = area();
  return {at: n, sx: Math.max(a.l + 16, (a.l + a.r - BOX * to) / 2), sy: (a.t + a.b) / 2, to};
}
function inView(n) {
  if (k < 0.5) return centred(n, 0.9);
  const a = area(), v = still(n);
  v.sx = Math.max(a.l + 16, Math.min(a.r - (BOX + 50) * k, v.sx));
  v.sy = Math.max(a.t + 40, Math.min(a.b - 40, v.sy));
  return v;
}
function fitTo(list, most) {
  const b = {x0: Infinity, x1: -Infinity, y0: Infinity, y1: -Infinity}, a = area();
  for (const n of list) {
    b.x0 = Math.min(b.x0, n.x); b.x1 = Math.max(b.x1, n.x + BOX); b.y0 = Math.min(b.y0, n.goal - 22); b.y1 = Math.max(b.y1, n.goal + 22);
  }
  const mid = {x: (b.x0 + b.x1) / 2, y: (b.y0 + b.y1) / 2};
  return {at: mid, sx: (a.l + a.r) / 2, sy: (a.t + a.b) / 2, to: Math.min(most, fitScale(b, a))};
}
function toMe(ms) {
  const a = area();
  run({at: nodes.get(ME), sx: 20, sy: a.t + (a.b - a.t) * 0.5, to: small() ? 0.95 : 1}, ms);
}
/* The first view. A narrow screen starts at the parents, with both of their buttons in sight. */
function opening(ms) {
  if (!small() || line) return toMe(ms);
  const a = area();
  run({at: {x: COL, y: nodes.get(ME).goal}, sx: 10, sy: a.t + (a.b - a.t) * 0.5, to: 0.95}, ms);
}
function lineView(atEnd, ms) {
  const a = area(), to = Math.max(0.9, Math.min(small() ? 0.95 : 1, fitScale(bounds, a)));
  const fits = (bounds.x1 - bounds.x0) * to <= a.r - a.l - 40;
  const x = fits ? (bounds.x0 + bounds.x1) / 2 : atEnd ? bounds.x1 : bounds.x0;
  const sx = fits ? (a.l + a.r) / 2 : atEnd ? a.r - 20 : a.l + 20;
  run({at: {x, y: 0}, sx, sy: (a.t + a.b) / 2, to}, ms);
}
function zoomTo(next, x, y) {
  next = limit(next);
  tx = x - (x - tx) * next / k; ty = y - (y - ty) * next / k; k = next;
  clampPan(); draw();
}
function zoomBy(f) {
  const a = area(), x = (a.l + a.r) / 2, y = (a.t + a.b) / 2, goal = (anim ? anim.k1 : k) * f;
  stop();
  run({at: {x: (x - tx) / k, y: (y - ty) / k}, sx: x, sy: y, to: goal}, 180);
}
function middle() {
  const a = area(), x = (a.l + a.r) / 2, y = (a.t + a.b) / 2;
  let near = null, least = Infinity;
  for (const n of nodes.values()) if (!n.repeat) {
    const d = Math.hypot(tx + (n.x + BOX / 2) * k - x, ty + n.y * k - y);
    if (d < least) { least = d; near = n; }
  }
  return near;
}

/* ---- choosing a person, the line view and Back ---- */
function mark() {
  const end = line ? line.id : picked;
  const steps = end && end !== SISTER ? route(end) : [];
  onRoute = new Map(steps.map(s => [s.child + ">" + s.parent, s]));
  const on = new Set(end ? [end, ...steps.map(s => s.child)] : []);
  svg.classList.toggle("sel", !!end);
  for (const n of nodes.values()) {
    const lit = on.has(n.id) && (!n.repeat || onRoute.has(n.key) || n.id === picked);
    n.g.classList.toggle("route", lit);
    n.toggle?.classList.toggle("route", lit);
    n.g.classList.toggle("picked", n.id === picked);
  }
  for (const [key, l] of links) {
    const lit = onRoute.has(key);
    l.path.classList.toggle("route", lit);
    l.ring?.classList.toggle("route", lit);
    if (lit) l.path.parentNode.append(l.path);
    if (lit && l.ring) l.ring.parentNode.append(l.ring);
    if (!lit || !l.g.weak) { l.badge?.remove(); l.badge = null; }
    else if (!l.badge) {
      l.badge = make("g", {class: "badge " + l.g.css}, layers[3]);
      make("title", {}, l.badge, `${l.g.word}: ${l.g.why}`);
      make("circle", {r: 11}, l.badge);
      make("text", {y: 4.5}, l.badge, l.g.weak === 2 ? "??" : "?");
    }
  }
}
function show(id) {
  picked = id;
  if (id && !line) { reveal(id); for (const s of route(id)) reveal(s.child), open.add(s.child); }
  fillPanel();
  chrome();
  layout();
}
function snapshot() {
  const n = (picked && nodes.get(picked)) || middle(), v = still(n);
  return {n: history.state?.n || 0, view: {id: n.id, sx: v.sx, sy: v.sy, k}, ...(line ? {line: line.id, open: line.open} : {})};
}
const address = id => id ? "#" + id : location.pathname + location.search;
function hashId() {
  try { const id = decodeURIComponent(location.hash.slice(1)); return has(id) ? id : null; }
  catch { return null; }
}
function setLine(next) {
  if (!line && !next) return;
  wipe();
  line = next;
  $("whole").hidden = !line;
  $("all").disabled = !!line;
}
function choose(id, from, ms = 350) {
  stop();
  /* The chosen person's branch may have been closed with its toggle since. */
  if (id && id === picked && !nodes.has(id)) show(id);
  if (id === picked) { if (from) run(inView(from), ms); else if (id) run(centred(nodes.get(id), Math.max(k, 0.9)), ms); return; }
  const state = snapshot();
  if (line && (!id || nodes.has(id))) {
    /* Someone on the line, or closing the panel: stay in line view, which is one step of history. */
    history.replaceState(history.state, "", address(id));
    const anchor = still(from || middle());
    show(id);
    run(id ? inView(nodes.get(id)) : {...anchor, at: nodes.get(anchor.at.id)}, ms);
    return;
  }
  history.replaceState(state, "");
  history.pushState({n: state.n + 1}, "", address(id));
  $("back").disabled = false;
  $("key").open = false;
  let anchor = from || (id ? null : middle());
  if (line) { open = new Set(line.open); setLine(null); anchor = null; }
  show(id);
  if (anchor) run(id ? inView(nodes.get(anchor.key) || nodes.get(id)) : still(anchor), ms);
  else run(centred(nodes.get(id), Math.max(k, 0.9)), ms);
}
function enterLine(id, atEnd) {
  stop();
  if (line) {
    history.replaceState({...history.state, line: id}, "", address(id));
    setLine({id, open: line.open});
  } else {
    const state = snapshot(), was = [...open];
    history.replaceState({...state, open: was}, "");
    history.pushState({n: state.n + 1, line: id, open: was}, "", address(id));
    setLine({id, open: was});
  }
  $("back").disabled = false;
  show(id);
  lineView(atEnd, 0);
}
addEventListener("popstate", () => {
  stop();
  const id = hashId(), state = history.state || {}, view = state.view;
  setLine(state.line && has(state.line) ? {id: state.line, open: state.open || [...open]} : null);
  show(id);
  if (!line && state.open) { open = new Set(state.open); layout(); }
  $("back").disabled = !(state.n > 0);
  if (view && !line && !nodes.has(view.id)) { reveal(view.id); layout(); }
  if (view && nodes.has(view.id)) run({at: nodes.get(view.id), sx: view.sx, sy: view.sy, to: view.k}, line || state.open ? 0 : 350);
  else if (line) lineView(false, 0);
  else if (picked) run(centred(nodes.get(picked), Math.max(k, 0.9)));
  else toMe();
});

/* ---- the panel ---- */
const who = (id, text = called(id)) => `<button class="name" data-go="${esc(id)}">${esc(text)}</button>`;
/* A record is only called a marriage record when it comes from the marriage_record field. */
function record(n, kind) {
  const label = kind === "marriage" ? "Marriage record (Madeira archive, in Portuguese)" : "Archive entry (in Portuguese)";
  const link = linked.has(n) ? `<a href="https://arquivo-abm.madeira.gov.pt/descriptions/${n}" target="_blank" rel="noopener noreferrer">${label}</a>` : label;
  return `<span class="source">${link} <small>no. ${n}</small></span>`;
}
const childs = id => id === ME ? "your" : sex[id] === "father" ? "his" : sex[id] === "mother" ? "her" : "their";
function verdict(id, steps) {
  const weak = steps.filter(s => s.g.weak), possible = weak.filter(s => s.g.weak === 2), first = possible[0] || weak[0];
  const step = first && `the link from ${esc(called(first.child))} to ${childs(first.child)} ${first.role}, ${esc(people[first.parent].n)}`;
  const name = esc(people[id].n), archive = steps.filter(s => s.g.css === "archive").length;
  if (possible.length) return ["possible", "Do not rely on this yet",
    `Possible match: ${step}.` + (weak.length > possible.length ? ` ${plural(weak.length - possible.length, "other link")} on this line ${weak.length - possible.length === 1 ? "is" : "are"} probable.` : "")];
  if (weak.length === 1) return ["probable", "One link is only probable",
    `Probable: ${step}.`];
  if (weak.length) return ["probable", `${weak.length} links are only probable`,
    `First: ${step}.`];
  return ["proven", "No weak links", archive ? `${plural(archive, "link")} from archive entries, scan not read.` : ""];
}
const LINK_WORD = ["No weak links", "Probable", "Possible: do not rely on it"];
function storyPart(id) {
  const s = STORIES[id];
  if (!s) return "";
  return `<section class="story"><h3>${esc(s.title)}</h3><p>${s.text.map(esc).join(" ")}</p>
    <dl><dt>The event</dt><dd>${esc(s.event)}</dd><dt>Link to you</dt><dd>${LINK_WORD[worst(id)]}</dd><dt>Unknown</dt><dd>${esc(s.unknown)}</dd></dl>
    ${s.records.map(n => record(n)).join("")}</section>`;
}
function relationPart(id, steps) {
  const all = lines(id), depth = steps.length;
  const mine = `${HEDGE[worst(id)]}your ${relation(id, depth)}`;
  const others = [...all.depths].filter(([d]) => d !== depth).sort((a, b) => a[0] - b[0]).map(([d, w]) => `${HEDGE[w]}your ${relation(id, d)}`);
  const also = others.length > 1 ? `${others.slice(0, -1).join(", ")} and ${others.at(-1)}` : others[0];
  return `<p class="kin">${esc(capital(mine))}${also ? `, and also ${esc(also)}` : ""}</p>`;
}
function proofPart(id, steps) {
  const [css, title, text] = verdict(id, steps), all = lines(id);
  const count = [0, 1, 2].map(w => steps.filter(s => s.g.weak === w).length);
  const caption = [count[0] && `${count[0]} solid ${count[0] === 1 ? "link" : "links"}`, count[1] && `${count[1]} probable`, count[2] && `${count[2]} possible`].filter(Boolean).join(", ");
  const width = (panel.clientWidth || Math.min(370, innerWidth)) - 36, tap = (width - 3 * (steps.length - 1)) / steps.length >= 24;
  const square = (s, i) => {
    const tip = esc(`${people[s.child].n} to ${people[s.parent].n}: ${s.g.word}`), mark = ["", "?", "??"][s.g.weak];
    return tap ? `<button class="${s.g.css}" data-step="${i}" title="${tip}" aria-label="${esc(`Link ${i + 1}, ${s.g.word}, show on the tree`)}">${mark}</button>` : `<span class="${s.g.css}" title="${tip}">${mark}</span>`;
  };
  const weak = steps.map((s, i) => [s, i]).filter(([s]) => s.g.weak);
  return `<div class="verdict ${css}"><b>${title}</b>${text}</div>
    <div class="strip"${tap ? "" : ' aria-hidden="true"'}>${steps.map(square).join("")}</div>
    <div class="ends"><span>You</span><span>${esc(people[id].n)}</span></div>
    <p class="muted">${caption}</p>
    <div class="actions">${line ? '<button data-do="whole">Show full tree</button>' : '<button data-do="line">Show line only</button>'}<button data-do="box">Find in tree</button></div>
    <details><summary>Evidence (${plural(steps.length, "step")})</summary>
    ${all.n > 1 ? `<p class="muted">Strongest of ${all.n} lines</p>` : ""}
    ${weak.length ? `<h3>The weak steps</h3><ul class="weak">${weak.map(([s, i]) => `<li class="${s.g.css}"><b>${s.g.word}:</b> ${esc(called(s.child))} to ${childs(s.child)} ${s.role}, ${esc(called(s.parent))}. ${capital(s.g.why)}. <button class="name" data-step="${i}">show on the tree</button></li>`).join("")}</ul>` : ""}
    <h3>The line, link by link</h3>
    <ol class="chain"><li>You</li>${steps.map(s => `<li><div class="step ${s.g.css}"><b>${["", "? ", "?? "][s.g.weak]}${s.g.word}</b>${s.role}: ${s.g.why}${s.records.length ? s.records.map(n => record(n)).join("") : s.g === GRADES.Family ? "" : "<br>no record listed"}</div>${s.parent === id ? `<b>${esc(called(id))}</b>` : who(s.parent)}</li>`).join("")}</ol></details>`;
}
function fillPanel() {
  const id = picked;
  panel.hidden = !id;
  if (!id) { panel.innerHTML = ""; return; }
  const p = people[id], steps = id === ME || id === SISTER ? null : route(id);
  let html = `<button id="close" aria-label="Close">✕</button><h2 tabindex="-1">${esc(p.n)}</h2>`;
  if (id === ME) html += "<p>You</p>";
  else if (id === SISTER) html += "<p>Your sister</p>";
  else html += relationPart(id, steps);
  html += storyPart(id);
  const facts = [];
  if (near[id]) facts.push(["Generation", `Gen ${near[id]}${best[id][3] !== near[id] ? ` (${best[id][3]} along the line shown below)` : ""}`]);
  if (p.sd) facts.push(["Side", esc(p.sd === "both" ? "Augusta and Alfredo" : p.sd)]);
  if (p.b) facts.push(["Born", esc(p.b)]);
  if (p.c) facts.push(["Baptised", esc(p.c)]);
  if (p.m) facts.push(["Married", `${esc(p.m)}${p.mp ? ", " + esc(p.mp) : ""}${p.mg && grade(p.mg).weak ? ` (${p.mg.toLowerCase()} match)` : ""}${p.mr ? p.mr.map(n => record(n, "marriage")).join("") : ""}`]);
  if (p.d) facts.push(["Died", esc(p.d)]);
  if (!p.b && !p.c && !p.m && !p.d && p.h) facts.push(["Dates", `A ${p.h[0]} of theirs married in ${p.h[1]}. Own dates not found.`]);
  if (has(p.s)) facts.push(["Spouse", who(p.s)]);
  if (id !== MUM) for (const role of ["father", "mother"]) {
    const found = p.p.find(x => x[2] === role), label = capital(role);
    if (found) facts.push([label, `${who(found[0])}<br><span class="muted">${grade(found[1]).word}: ${grade(found[1]).why}</span>`]);
    else facts.push([label, "Not known"]);
  }
  if (kids[id]) facts.push(["Child you descend from", kids[id].map(([c, g]) => who(c) + (grade(g).weak ? `<br><span class="muted">${grade(g).word} link</span>` : "")).join("<br>")]);
  html += `<dl class="facts">${facts.map(([a, b]) => `<dt>${a}</dt><dd>${b}</dd>`).join("")}</dl>`;
  panel.innerHTML = html;
  /* The strip needs the panel's width, so the proof is added once the panel is on the page. */
  if (steps) panel.insertAdjacentHTML("beforeend", proofPart(id, steps));
  panel.scrollTop = 0;
}
const toPanel = () => panel.querySelector("h2")?.focus({preventScroll: true});
function closePanel() {
  const was = picked;
  choose(null);
  nodes.get(was)?.g.focus({preventScroll: true});
}
panel.addEventListener("click", e => {
  const b = e.target.closest("button");
  if (!b) return;
  if (b.id === "close") return closePanel();
  if (b.dataset.go) { choose(b.dataset.go); toPanel(); return; }
  if (b.dataset.do === "line") { enterLine(picked); toPanel(); return; }
  if (b.dataset.do === "whole") return history.back();
  const steps = route(picked);
  if (!line) {
    steps.forEach(s => { reveal(s.child); open.add(s.child); }); reveal(picked);
    layout();
  }
  if (b.dataset.step) {
    const {c, p: parent} = links.get(steps[b.dataset.step].child + ">" + steps[b.dataset.step].parent);
    run(fitTo([c, parent], 1));
  } else run(centred(nodes.get(picked), Math.max(k, 0.9)));
});

/* ---- family stories ---- */
const book = $("book");
$("booklist").innerHTML = Object.entries(STORIES).map(([id, s]) => `<li><button data-tale="${esc(id)}"><b>${esc(s.title)}</b><small>${esc(people[id].n)}</small></button></li>`).join("");
$("tales").onclick = () => book.showModal();
if (!Object.keys(STORIES).length) $("tales").hidden = true;
$("bookclose").onclick = () => book.close();
book.addEventListener("click", e => {
  const id = e.target.closest("[data-tale]")?.dataset.tale;
  if (!id) return;
  book.close();
  choose(id, null, 0);
  enterLine(id, true);
  toPanel();
});

/* ---- the ends of the lines, oldest first ---- */
const deep = $("deep");
let ends = null, deepTop = 0;
function lineEnds() {
  const last = id => id !== ME && id !== SISTER && id in near && noParents(id), taken = new Set(), rows = [];
  /* Two parents of one child who both end a line share a row. */
  for (const id in people) {
    const pair = people[id].p.map(x => x[0]);
    if (pair.length === 2 && pair.every(p => last(p) && !taken.has(p))) { rows.push(pair); pair.forEach(p => taken.add(p)); }
  }
  for (const id in people) if (last(id) && !taken.has(id)) rows.push([id]);
  return rows.map(ids => {
    const dated = ids.filter(id => ownYear(people[id])).sort((a, b) => ownYear(people[a]).year - ownYear(people[b]).year);
    const id = [...ids].sort((a, b) => near[b] - near[a] || worst(a) - worst(b))[0];
    const own = dated.length ? people[dated[0]] : people[id];
    /* With no date of their own, a descendant's marriage less 30 years a generation places them. */
    const h = own.h, back = h ? h[2] : 0;
    const year = dated.length ? +ownYear(own).year : h ? h[1] - 30 * back : Infinity;
    return {ids, id, gen: near[id], year, when: ownDates(own).length ? dateLine(own) : noDate(own)};
  });
}
function listDeep() {
  ends ||= lineEnds();
  const first = reach(ME).old;
  $("deepsum").textContent = first ? `Earliest year: ${first.text}${first.weak ? "?" : ""}.` : "";
  const rows = [...ends]
    .sort((a, b) => a.year - b.year || b.gen - a.gen || people[a.id].n.localeCompare(people[b.id].n)).slice(0, 20);
  $("deeplist").innerHTML = rows.map(r => {
    const steps = route(r.id), grandparent = steps.length > 2 ? ` · via ${card(steps[1].parent)}` : "", weak = worst(r.id);
    const here = steps.length !== r.gen ? ` (${steps.length} on this line)` : "";
    return `<li><button data-end="${esc(r.id)}"><b>${esc(r.ids.map(id => people[id].n).join(" & "))}</b><small>Gen ${r.gen}${here} · ${esc(r.when)}${esc(grandparent)}${weak ? ` · includes a ${weak === 2 ? "possible" : "probable"} link` : ""}</small></button></li>`;
  }).join("");
}
$("deepest").onclick = () => { if (!ends) listDeep(); deep.showModal(); deep.scrollTop = deepTop; };
$("deepclose").onclick = () => deep.close();
deep.addEventListener("scroll", () => { if (deep.open) deepTop = deep.scrollTop; });
deep.addEventListener("click", e => {
  const id = e.target.closest("[data-end]")?.dataset.end;
  if (id) {
    deepTop = deep.scrollTop;
    deep.close();
    $("key").open = false;
    enterLine(id, true);
    toPanel();
  }
});

/* ---- search ---- */
const plain = s => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
const words = s => plain(s).split(/[^a-z0-9]+/).filter(Boolean);
const index = Object.keys(people).map(id => {
  const p = people[id];
  return {id, name: words(p.n), rest: words([p.b, p.c, p.m, p.d, p.mp, p.h?.[1], people[p.s]?.n, STORIES[id]?.words].filter(Boolean).join(" "))};
});
let found = [], active = 0;
function describe(id) {
  const p = people[id], child = kids[id]?.map(([c, g]) => `${HEDGE[grade(g).weak]}${sex[id]} of ${called(c)}`).join(" and ");
  const depth = id === ME || id === SISTER ? 0 : best[id][3];
  return [STORIES[id]?.title, p.sd === "both" ? sideOf(p) : "", dates(p) + (p.m && p.mp && dates(p).includes("married") ? ", " + p.mp : ""),
    id === ME ? "you" : id === SISTER ? "your sister" : child,
    depth > 1 ? `${HEDGE[worst(id)]}your ${relation(id, depth)}` : ""].filter(Boolean).join(" · ");
}
function lookFor(text) {
  const want = plain(text).split(/[\s,]+/).filter(Boolean), out = [];
  for (const row of index) {
    let score = 0;
    const ok = want.every(w => {
      const decade = /^\d{3}0s$/.test(w) && w.slice(0, 3);
      if (row.name.includes(w)) return true;
      if (row.name.some(x => x.startsWith(w))) { score += 1; return true; }
      if (row.rest.some(x => x.startsWith(decade || w))) { score += 3; return true; }
      if (w.length > 2 && row.name.some(x => x.includes(w))) { score += 5; return true; }
      return false;
    });
    if (ok) out.push([score, near[row.id] ?? 0, row.id]);
  }
  return out.sort((a, b) => a[0] - b[0] || a[1] - b[1] || people[a[2]].n.localeCompare(people[b[2]].n)).map(r => r[2]);
}
function distance(a, b) {
  let row = [...Array(b.length + 1).keys()];
  for (let i = 1; i <= a.length; i++) {
    const next = [i];
    for (let j = 1; j <= b.length; j++) next[j] = Math.min(row[j] + 1, next[j - 1] + 1, row[j - 1] + (a[i - 1] !== b[j - 1]));
    row = next;
  }
  return row[b.length];
}
function guess(text) {
  const names = [...new Set(index.flatMap(r => r.name))];
  const fixed = words(text).map(w => /\d/.test(w) || names.some(n => n.startsWith(w)) ? w : names.map(n => [distance(w, n), n]).sort((a, b) => a[0] - b[0])[0]).map(x => Array.isArray(x) ? (x[0] < 3 ? x[1] : "") : x);
  return fixed.every(Boolean) && lookFor(fixed.join(" ")).length ? fixed.join(" ") : "";
}
function closeHits() { hits.hidden = true; q.setAttribute("aria-expanded", "false"); q.removeAttribute("aria-activedescendant"); }
function listHits() {
  const text = q.value.trim();
  if (text.length < 2) { found = []; return closeHits(); }
  found = lookFor(text); active = 0;
  hits.hidden = false; q.setAttribute("aria-expanded", "true");
  if (found.length) hits.innerHTML = found.map((id, i) => `<div role="option" id="hit${i}" data-i="${i}" aria-selected="false"><b>${esc(people[id].n)}</b><small>${esc(describe(id))}</small></div>`).join("");
  else {
    const close = guess(text);
    hits.innerHTML = `<p>Nobody matches “${esc(text)}”.${close ? ` Did you mean <button class="name" data-try="${esc(close)}">${esc(close)}</button>?` : ""}</p>`;
  }
  hits.scrollTop = 0;
  highlight();
}
function highlight() {
  hits.querySelector("[aria-selected=true]")?.setAttribute("aria-selected", "false");
  const row = $("hit" + active);
  if (!row) return q.removeAttribute("aria-activedescendant");
  row.setAttribute("aria-selected", "true"); row.scrollIntoView({block: "nearest"});
  q.setAttribute("aria-activedescendant", row.id);
}
function take(i) { const id = found[i]; if (!id) return; q.value = ""; closeHits(); q.blur(); choose(id); toPanel(); }
/* The bottom sheet steps aside while searching, so it never covers the results. */
$("search").addEventListener("focusin", () => document.body.classList.add("searching"));
$("search").addEventListener("focusout", e => { if (!$("search").contains(e.relatedTarget)) document.body.classList.remove("searching"); });
hits.addEventListener("mousedown", e => e.preventDefault());
q.addEventListener("input", listHits);
q.addEventListener("focus", listHits);
q.addEventListener("keydown", e => {
  if (e.key === "Escape") { e.preventDefault(); closeHits(); q.blur(); }
  else if (e.key === "Enter") { if (!hits.hidden) take(active); }
  else if ((e.key === "ArrowDown" || e.key === "ArrowUp") && found.length) {
    e.preventDefault(); active = (active + (e.key === "ArrowDown" ? 1 : found.length - 1)) % found.length; highlight();
  }
  e.stopPropagation();
});
hits.addEventListener("click", e => {
  const again = e.target.closest("[data-try]"), row = e.target.closest("[data-i]");
  if (again) { q.value = again.dataset.try; q.focus(); listHits(); } else if (row) take(+row.dataset.i);
});
const menu = (on = false) => { $("menu").classList.toggle("open", on); $("more").setAttribute("aria-expanded", on); };
$("more").onclick = () => menu(!$("menu").classList.contains("open"));
$("menu").addEventListener("click", () => menu());
addEventListener("pointerdown", e => {
  if (!$("search").contains(e.target)) { closeHits(); if (document.activeElement === q) q.blur(); }
  if (!$("menu").contains(e.target) && e.target !== $("more")) menu();
}, true);

/* ---- trackpad, mouse, touch, keyboard ---- */
svg.addEventListener("wheel", e => {
  e.preventDefault(); stop();
  const unit = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? innerHeight : 1;
  let dx = e.deltaX * unit, dy = e.deltaY * unit;
  if (e.ctrlKey || e.metaKey) {
    /* Browsers send a trackpad pinch as ctrl+wheel in small steps. A mouse notch is one big step, so it is slowed. */
    const big = Math.abs(dy) >= 60;
    return zoomTo(k * Math.exp(-Math.max(-60, Math.min(60, dy)) * (big ? 0.004 : 0.01)), e.clientX, e.clientY);
  }
  if (e.shiftKey && !dx) { dx = dy; dy = 0; }
  tx -= dx; ty -= dy; clampPan(); draw();
}, {passive: false});
addEventListener("wheel", e => { if (e.ctrlKey) e.preventDefault(); }, {passive: false});
const fingers = new Map();
let travelled = 0, startScale = 1;
for (const type of ["gesturestart", "gesturechange", "gestureend"]) svg.addEventListener(type, e => {
  e.preventDefault();
  if (fingers.size) return;
  if (type === "gesturestart") { stop(); startScale = k; }
  else if (type === "gesturechange") zoomTo(startScale * e.scale, e.clientX, e.clientY);
}, {passive: false});
const grip = () => {
  const [a, b = a] = [...fingers.values()];
  return {x: (a.x + b.x) / 2, y: (a.y + b.y) / 2, gap: Math.hypot(a.x - b.x, a.y - b.y)};
};
svg.addEventListener("pointerdown", e => {
  if (e.pointerType === "mouse" && e.button) return;
  stop();
  if (!fingers.size) travelled = 0;
  fingers.set(e.pointerId, {x: e.clientX, y: e.clientY});
  svg.classList.add("drag");
});
addEventListener("pointermove", e => {
  if (!fingers.has(e.pointerId)) return;
  if (!e.buttons) return lift(e);
  const before = grip();
  fingers.set(e.pointerId, {x: e.clientX, y: e.clientY});
  const now = grip();
  travelled += Math.hypot(now.x - before.x, now.y - before.y) + Math.abs(now.gap - before.gap);
  tx += now.x - before.x; ty += now.y - before.y;
  if (before.gap && now.gap) zoomTo(k * now.gap / before.gap, now.x, now.y);
  else { clampPan(); draw(); }
});
function lift(e) { fingers.delete(e.pointerId); if (!fingers.size) svg.classList.remove("drag"); }
addEventListener("pointerup", lift);
addEventListener("pointercancel", lift);
svg.addEventListener("click", e => { if (e.detail && travelled > (e.pointerType === "touch" ? 12 : 5)) e.stopPropagation(); }, true);
svg.addEventListener("click", e => {
  /* Zoomed out, a tap on a region goes there at a readable size. */
  if (k < FAR) run({at: {x: (e.clientX - tx) / k, y: (e.clientY - ty) / k}, sx: e.clientX, sy: e.clientY, to: small() ? 0.95 : 1});
  else if (picked) choose(null);
});
svg.addEventListener("dblclick", e => { if (!e.target.closest(".node,.toggle")) run({at: {x: (e.clientX - tx) / k, y: (e.clientY - ty) / k}, sx: e.clientX, sy: e.clientY, to: k * (e.shiftKey ? 0.5 : 2)}, 180); });
addEventListener("keydown", e => {
  if (e.metaKey || e.ctrlKey || e.altKey || e.target === q || book.open || deep.open) return;
  if (e.key === "Escape") {
    if ($("menu").classList.contains("open")) menu();
    else if (line) history.back();
    else if (picked) closePanel();
    return;
  }
  if (e.key === "/") { e.preventDefault(); q.focus(); q.select(); return; }
  if (panel.contains(e.target)) return;
  const far = e.shiftKey ? 400 : 100, pan = {ArrowLeft: [far, 0], ArrowRight: [-far, 0], ArrowUp: [0, far], ArrowDown: [0, -far]}[e.key];
  if (pan) { e.preventDefault(); stop(); tx += pan[0]; ty += pan[1]; clampPan(); draw(); }
  else if (e.key === "+" || e.key === "=") zoomBy(1.5);
  else if (e.key === "-") zoomBy(1 / 1.5);
  else if (e.key === "0") $("fit").click();
  else if (e.key === "Home") toMe();
});
/* Tells the styles how tall the toolbar and the bottom sheet really are. */
function chrome() {
  const sheet = panel.getBoundingClientRect();
  document.documentElement.style.setProperty("--bar", $("bar").offsetHeight + "px");
  document.documentElement.style.setProperty("--sheet", (sheet.width && sheet.left <= 0 ? sheet.height : 0) + "px");
}
new ResizeObserver(chrome).observe($("bar"));
addEventListener("resize", () => { stop(); menu(); chrome(); k = limit(k); clampPan(); draw(); });
$("whole").onclick = () => history.back();

/* ---- buttons ---- */
$("in").onclick = () => zoomBy(1.5);
$("out").onclick = () => zoomBy(1 / 1.5);
$("fit").onclick = () => run(fitTo(nodes.values(), 1));
$("me").onclick = () => { stop(); reveal(ME); toMe(); };
$("back").onclick = () => history.back();
$("lost").onclick = () => run(centred(middle(), Math.max(k, 0.6)));
let full = false;
$("all").onclick = () => {
  stop();
  full = !full;
  const keep = middle();
  open = new Set(full ? Object.keys(near).filter(id => people[id].p.length) : START_OPEN);
  if (picked && !full) { reveal(picked); route(picked).forEach(s => { reveal(s.child); open.add(s.child); }); }
  $("all").textContent = full ? "Collapse" : "Expand all";
  layout();
  if (nodes.has(keep.key)) run(still(keep)); else toMe();
};

/* A reload while in line view starts again on the whole tree. */
if (history.state?.line) history.replaceState({n: history.state.n}, "");
$("back").disabled = !(history.state?.n > 0);
chrome();
show(hashId());
if (picked) run(centred(nodes.get(picked), small() ? 0.95 : 1), 0); else opening(0);
document.title = "__FIRST__’s line";
</script>
</html>
"""


def line_data(head):
    """Carlos, his parents, his sister and the ancestors of one of Lino's parents, at every grade."""
    keep, queue = {root, *(p[0] for p in people[root]["p"]), head}, [head]
    for pid in queue:
        for parent, _, _ in people[pid]["p"]:
            if parent in people and parent not in keep:
                keep.add(parent)
                queue.append(parent)
    shown_people = {pid: dict(p) for pid, p in people.items() if pid in keep}
    for p in shown_people.values():
        p["p"] = [parent for parent in p["p"] if parent[0] in keep]
        if p.get("s") not in keep:
            p.pop("s", None)
    stories = {pid: s for pid, s in STORIES.items() if pid in keep}
    shown = {r for p in shown_people.values() for r in p["r"] + p.get("mr", [])} | {r for s in stories.values() for r in s["records"]}
    return {"people": {**close_family, **shown_people}, "linked": sorted(linked & shown), "stories": stories}


LEO = "fernandes-spinola-family"
# Wording and layout that differ when the tree starts at the family. Each old text must occur exactly once.
LEO_PAGE = [
    ('ME = "carlos-vieira", SISTER = "claudia", MUM = "margarita-salazar-jimenez"', f'ME = "{LEO}", SISTER = "", MUM = ""'),
    ('<title>__FIRST__\u2019s line</title>', '<title>the family\u2019s tree</title>'),
    ('document.title = "__FIRST__\u2019s line";', 'document.title = "the family\u2019s tree";'),
    ('>Back to me</button>', '>Back to the family</button>'),
    ('why: "your family knows this first-hand"', 'why: "the family knows this first-hand"'),
    ('["You and Claudia", "Parents"]', '["The family", "Parents"]'),
    ('["You", "Parents", "Grandpar.",', '["The family", "Parents", "Grandpar.",'),
    ('line && h.c === 0 ? "You" :', 'line && h.c === 0 ? "The family" :'),
    ('id === ME ? "your" :', 'id === ME ? "the family\u2019s" :'),
    ('<dt>Link to you</dt>', '<dt>Link to the family</dt>'),
    ('const mine = `${HEDGE[worst(id)]}your ', 'const mine = `${HEDGE[worst(id)]}the family\u2019s '),
    ('`${HEDGE[w]}your ', '`${HEDGE[w]}the family\u2019s '),
    ('`${HEDGE[worst(id)]}your ${relation(id, depth)}` : ""', '`${HEDGE[worst(id)]}the family\u2019s ${relation(id, depth)}` : ""'),
    ('<div class="ends"><span>You</span>', '<div class="ends"><span>The family</span>'),
    ('<ol class="chain"><li>You</li>', '<ol class="chain"><li>The family</li>'),
    ('html += "<p>You</p>";', 'html += "<p>The tree starts here</p>";'),
    ('id === ME ? "you" :', 'id === ME ? "the tree starts here" :'),
    ('"Child you descend from"', '"Child the family descends from"'),
    ('const sideNote = p => p.sd === "both" ? "both sides" : "";', 'const sideNote = p => p.ns > 1 ? p.ns + " sides" : "";'),
    ('p.sd === "both" ? sideOf(p) : "", dates(p)', 'p.ns > 1 ? p.ns + " sides" : "", dates(p)'),
    ('esc(p.sd === "both" ? "Augusta and Alfredo" : p.sd)', 'esc(p.sd)'),
    ('`${capital(greats(near[top]) + "grand" + sex[top])}\\u2019s side: ${surname}', '`${capital("grand" + sex[id])}\\u2019s side: ${card(id)}'),
]


def fernandes_spinola_data():
    """the family and every ancestor, at every grade. Pages are found by following parent links, so no other page is opened."""
    found, queue = {}, [LEO]
    for pid in queue:
        if pid not in found and (person := read_person(ROOT / "people" / (pid + ".md"))):
            found[pid] = person
            queue += [parent for parent, _, _ in person["p"]]
    for p in found.values():
        p["p"] = [parent for parent in p["p"] if parent[0] in found]
        if p.get("s") not in found:
            p.pop("s", None)
    # The four grandparents are the sides, all named the same way.
    for parent, _, _ in found[LEO]["p"]:
        for head, _, _ in found[parent]["p"]:
            above = [head]
            for pid in above:
                above += [x[0] for x in found[pid]["p"] if x[0] not in above]
            for pid in above:
                found[pid].setdefault("heads", []).append(found[head]["n"])
    for p in found.values():
        if heads := p.pop("heads", []):
            p["ns"], p["sd"] = len(heads), ", ".join(heads)
    below = {}
    for pid, p in found.items():
        for parent, _, _ in p["p"]:
            below.setdefault(parent, []).append(pid)
    for pid, p in found.items():
        if any(key in p for key in "bcmd"):
            continue
        p.pop("h", None)
        level, depth = below.get(pid, []), 1
        while level and "h" not in p:
            if wed := [re.search(r"\d{4}", found[x]["m"]).group() for x in level if "m" in found[x]]:
                p["h"] = [["child", "grandchild"][depth - 1] if depth < 3 else "descendant", min(wed), depth]
            level, depth = [c for x in level for c in below.get(x, [])], depth + 1
    stories = {pid: s for pid, s in STORIES.items() if pid in found}
    shown = {r for p in found.values() for r in p["r"] + p.get("mr", [])} | {r for s in stories.values() for r in s["records"]}
    return {"people": found, "linked": sorted(linked & shown), "stories": stories}


def write(file, template, data):
    page = template.replace("__DATA__", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c"))
    (ROOT / "visuals" / file).write_text(page)
    print(file, len(data["people"]), "people,", len(data["stories"]), "stories")


if JOINT:
    template = PAGE
    # The sister's place beside the root has no counterpart here.
    first = template.index("    const me = place(ME, 0).n, sister")
    last = template.index("  for (const [key, n] of nodes) if (!seen.has(key)) drop(n);")
    template = template[:first] + "    place(ME, 0);\n  }\n" + template[last:]
    for old, new in LEO_PAGE:
        assert template.count(old) == 1, old
        template = template.replace(old, new)
    write("tree-fernandes-spinola.html", template, fernandes_spinola_data())
    sys.exit()


for file, first, head in (("tree.html", "Augusta", "augusta-vieira-cha-cha"),
                          ("tree-alfredo.html", "Alfredo", "alfredo-vieira-alves")):
    data = line_data(head)
    write(file, PAGE.replace("__FIRST__", first), data)
