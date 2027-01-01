#!/usr/bin/env python3
"""Writes visuals/tree.html: every ancestor on one zoomable page, read from people/*.md."""
import json, pathlib, re

ROOT = pathlib.Path(__file__).resolve().parent.parent
people = {}
for path in (ROOT / "people").glob("*.md"):
    text = path.read_text()
    if text.startswith("---"):
        meta = dict(re.findall(r"^(\w+): *(.*)$", text.split("---")[1], re.M))
        year = ""
        for key, mark in (("born", "b."), ("baptised", "bapt."), ("married", "m.")):
            found = re.search(r"\b1[4-9]\d\d\b", meta.get(key, ""))
            if found:
                year = f"{mark} {found.group()}"
                break
        people[path.stem] = {"n": meta.get("name", path.stem).strip('"'), "y": year,
                             "p": [[meta[k], meta.get(k + "_grade", "")] for k in ("father", "mother") if meta.get(k)]}

PAGE = r"""<!doctype html>
<meta charset="utf-8"><title>All our ancestors</title>
<style>
body{margin:0;overflow:hidden;background:#f7f8fa;font:13px Helvetica,Arial,sans-serif;color:#16202e}
svg{width:100vw;height:100vh;cursor:grab;touch-action:none}
#bar{position:fixed;top:12px;left:12px;display:flex;gap:6px;align-items:center}
button,input{font:inherit;padding:7px 11px;border:1px solid #cbd2dc;border-radius:6px;background:#fff}
#info{position:fixed;left:12px;bottom:12px;background:#fff;border:1px solid #cbd2dc;border-radius:8px;padding:10px 14px;max-width:70vw}
rect{fill:#fff;stroke:#cbd2dc}
.repeat rect{fill:#eef0f4;stroke-dasharray:4 3}
.on rect{stroke:#2563eb;stroke-width:3}
.node{cursor:pointer}
path{fill:none;stroke:#8a94a6;stroke-width:1.5}
path.weak{stroke-dasharray:5 4}
.head{font-weight:700;font-size:11px;fill:#5b6678}
</style>
<svg><g id="world"></g></svg>
<div id="bar">
<button id="out">&minus;</button><button id="in">+</button><button id="fit">See all</button><button id="me">Back to me</button>
<input id="q" list="names" placeholder="Find a name, then Enter" size="28"><datalist id="names"></datalist>
</div>
<div id="info">Scroll to zoom, drag to move, click a person. Solid line: proven or confirmed by family. Dashed: probable or possible. Grey box: already shown elsewhere, click to jump there.</div>
<script>
const people = __DATA__, START = "augusta-vieira-cha-cha", COL = 280, ROW = 44, BOX = 248;
const NS = "http://www.w3.org/2000/svg", svg = document.querySelector("svg"), world = document.getElementById("world");
const linkLayer = world.appendChild(document.createElementNS(NS, "g"));
const make = (tag, attrs, parent = world, text) => {
  const e = parent.appendChild(document.createElementNS(NS, tag));
  for (const k in attrs) e.setAttribute(k, attrs[k]);
  if (text !== undefined) e.textContent = text;
  return e;
};
const relation = col => col === 0 ? "Me and my sister" : col === 1 ? "Mum and dad" : col === 2 ? "Grandmother or grandfather"
  : "Great-".repeat(col - 2) + "grandparent (" + (col - 2) + ")";
const shown = new Set(), main = new Map(), nodes = [];
let rows = 0, deepest = 2, picked;

function node(x, y, name, year, col, id, repeat) {
  const g = make("g", {class: repeat ? "node repeat" : "node"});
  make("rect", {x, y: y - 19, width: BOX, height: 38, rx: 6}, g);
  make("text", {x: x + 10, y: y - 3, "font-weight": 600}, g, name.slice(0, 34));
  make("text", {x: x + 10, y: y + 13, "font-size": 11, fill: "#5b6678"}, g, repeat ? "shown elsewhere, click to jump" : year);
  const n = {g, x, y, name, year, col, id, repeat};
  g.onclick = () => repeat ? go(main.get(id)) : pick(n);
  nodes.push(n);
  if (!repeat) main.set(id, n);
  return n;
}
const line = (d, weak) => make("path", weak ? {d, class: "weak"} : {d}, linkLayer);
const solid = ["Proven", "Confirmed"];

function place(id, col) {
  const person = people[id], x = col * COL, repeat = shown.has(id);
  deepest = Math.max(deepest, col);
  shown.add(id);
  const known = repeat ? [] : person.p.filter(p => p[0] in people);
  const kids = known.map(([pid, grade]) => [place(pid, col + 1), grade]);
  const y = kids.length ? kids.reduce((s, k) => s + k[0].y, 0) / kids.length : rows++ * ROW;
  for (const [k, grade] of kids) line(`M${x + BOX} ${y}H${x + BOX + 16}V${k.y}H${k.x}`, !solid.includes(grade));
  return node(x, y, person.n, person.y, col, id, repeat);
}
const ay = place(START, 2).y;
const me = node(0, ay - 30, "Carlos Vieira", "", 0, "carlos");
node(0, ay + 30, "Claudia Patricia Vieira", "", 0, "claudia");
node(COL, ay - 30, "Lino Mateo Vieira Vieira", "b. 1970", 1, "lino");
node(COL, ay + 30, "Margarita Salazar Jimenez", "", 1, "margarita");
line(`M${BOX} ${ay - 30}H${COL}M${BOX} ${ay + 30}H${COL}M${BOX + 16} ${ay - 30}V${ay + 30}`);
line(`M${COL + BOX} ${ay - 30}H${COL + BOX + 16}V${ay}H${2 * COL}`);

for (let col = 0; col <= deepest; col++) {
  const label = col === 2 ? "Grandmother" : col < 2 ? relation(col) : relation(col).replace("grandparent", "grandparents");
  const parts = label.match(/(Great-){1,4}|[^]+?(?= \(|$)| \(\d+\)/g);
  parts.forEach((t, i) => make("text", {x: col * COL, y: -34 - (parts.length - i) * 14, class: "head"}, world, t.trim().toUpperCase()));
}

let k = 1, tx = 0, ty = 0;
const draw = () => world.setAttribute("transform", `translate(${tx} ${ty}) scale(${k})`);
function zoom(f, cx = innerWidth / 2, cy = innerHeight / 2) {
  const next = Math.min(3, Math.max(0.01, k * f));
  tx = cx - (cx - tx) * next / k; ty = cy - (cy - ty) * next / k; k = next; draw();
}
function centre(n, scale) { k = scale; tx = innerWidth / 2 - (n.x + BOX / 2) * k; ty = innerHeight / 2 - n.y * k; draw(); }
function pick(n) {
  picked?.g.classList.remove("on");
  picked = n; n.g.classList.add("on");
  document.getElementById("info").textContent = [n.name, n.year, relation(n.col)].filter(Boolean).join(" · ");
}
function go(n) { pick(n); centre(n, 1); }
function fit() {
  const b = world.getBBox();
  k = Math.min((innerWidth - 40) / b.width, (innerHeight - 90) / b.height);
  tx = (innerWidth - b.width * k) / 2 - b.x * k; ty = 60 - b.y * k; draw();
}
svg.addEventListener("wheel", e => { e.preventDefault(); zoom(Math.exp(-e.deltaY * (e.ctrlKey ? 0.01 : 0.002)), e.clientX, e.clientY); }, {passive: false});
let last, moved = 0;
svg.onpointerdown = e => { last = e; moved = 0; };
addEventListener("pointermove", e => {
  if (!last) return;
  tx += e.clientX - last.clientX; ty += e.clientY - last.clientY;
  moved += Math.abs(e.clientX - last.clientX) + Math.abs(e.clientY - last.clientY); last = e; draw();
});
addEventListener("pointerup", () => last = null);
svg.addEventListener("click", e => { if (moved > 5) e.stopPropagation(); }, true);
document.getElementById("in").onclick = () => zoom(1.6);
document.getElementById("out").onclick = () => zoom(1 / 1.6);
document.getElementById("fit").onclick = fit;
document.getElementById("me").onclick = () => centre(me, 1);
const firsts = nodes.filter(n => !n.repeat);
const names = document.getElementById("names");
for (const n of firsts) names.appendChild(new Option(n.year, n.name));
const q = document.getElementById("q");
const plain = s => s.normalize("NFD").replace(/\p{M}/gu, "").toLowerCase();
let hit = 0, term = "";
q.onkeydown = e => {
  if (e.key !== "Enter") return;
  const found = firsts.filter(n => plain(n.name).includes(plain(q.value)));
  hit = q.value === term ? hit + 1 : 0; term = q.value;
  if (found.length) go(found[hit % found.length]);
};
centre(me, 0.8); tx = 60; draw();
console.log("tree", firsts.length, "people", nodes.length, "boxes", rows, "rows", deepest + 1, "columns");
document.title = `All our ancestors (${firsts.length} people)`;
</script>
"""
(ROOT / "visuals" / "tree.html").write_text(PAGE.replace("__DATA__", json.dumps(people, ensure_ascii=False).replace("<", "\\u003c")))
print(len(people), "people pages")
