import re
h=open('/Users/carlossalazar/Code/familia-vieira/visuals/tree.html').read()
def r(a,b):
    global h
    assert h.count(a)==1,(a,h.count(a)); h=h.replace(a,b)
r('COL = 280','COL = 320')
r('</style>','''#bands,#heads{position:fixed;left:0;right:0;top:0;overflow:hidden;pointer-events:none}
#bands{bottom:0;z-index:-1}#heads{height:44px;background:#fff;border-bottom:1px solid #cbd2dc}
#bands div,#heads div{position:absolute;top:0;bottom:0;box-sizing:border-box;border-left:1.5px dashed #9aa5b5}
#bands .odd{background:#eaeef4}
#heads div{padding:6px 8px;white-space:nowrap;overflow:hidden;line-height:16px;font-size:12px}
#heads b,#heads span{display:block}#heads span{color:#4a5568;font-size:11px}
#bar{top:56px!important}
</style><div id="bands"></div><div id="heads"></div>''')
a=h.index('for (let col = 0; col <= deepest'); b=h.index('let k = 1, tx'); 
h=h[:a]+'''const greats = c => c - 2;
const full = c => c === 0 ? "Me and my sister" : c === 1 ? "Parents" : c === 2 ? "Grandparents"
  : c <= 5 ? (s => s[0].toUpperCase() + s.slice(1))("great-".repeat(c - 2)) + "grandparents (" + greats(c) + ")" : greats(c) + "\\u00d7 great-grandparents";
const mid = c => c < 3 ? ["Us", "Parents", "Grandp."][c] : greats(c) + "\\u00d7 great";
const tiny = c => c < 3 ? ["Us", "P", "GP"][c] : String(greats(c));
const gens = Array.from({length: deepest + 1}, (_, c) => {
  const ys = [...new Map(nodes.filter(n => n.col === c && n.year).map(n => [n.id, +n.year.match(/\\d{4}/)[0] - (n.year.startsWith("m.") ? 25 : 0)])).values()].sort((a, b) => a - b);
  const q = p => Math.round(ys[Math.round((ys.length - 1) * p)] / 10) * 10;
  const years = !ys.length ? "" : q(.1) === q(.9) ? `born c. ${q(.1)}` : `born c. ${q(.1)}\\u2013${q(.9)}`;
  const band = bands.appendChild(document.createElement("div")), head = heads.appendChild(document.createElement("div"));
  if (c % 2) band.className = "odd";
  const b = head.appendChild(document.createElement("b")), s = head.appendChild(document.createElement("span"));
  head.title = full(c) + " " + years;
  return {c, ys, years, band, head, b, s};
});
function drawGens() {
  const w = COL * k, step = w >= 26 ? 1 : Math.ceil(26 / w);
  for (const g of gens) {
    const x = tx + g.c * w - 20 * k;
    for (const e of [g.band, g.head]) { e.style.transform = `translateX(${x}px)`; e.style.width = w + "px"; }
    g.b.textContent = w >= 220 ? full(g.c) : w >= 75 ? mid(g.c) : g.c % step ? "" : tiny(g.c);
    g.s.textContent = w >= 120 ? g.years : w >= 75 ? g.years.replace("born ", "") : "";
    g.head.style.padding = w < 75 ? "6px 2px" : ""; g.head.style.overflow = w < 26 ? "visible" : "";
    const pad = Math.max(0, Math.min(-x, w - 170)); g.b.style.marginLeft = g.s.style.marginLeft = pad + "px";
  }
}
'''+h[b:]
r('scale(${k})`);\nfunction zoom','scale(${k})`) || drawGens();\nfunction zoom')
r('let rows = 0,','''const near = new Map([[START, 2]]);
for (const [id, d] of near) for (const [p] of people[id].p) if (p in people && !near.has(p)) near.set(p, d + 1);
let rows = 0,''')
r('repeat = shown.has(id);','repeat = shown.has(id) || col > near.get(id);')
r('  shown.add(id);','  if (!repeat) shown.add(id);')
r('ty = 60 - b.y * k','ty = 110 - b.y * k'); r('innerHeight - 90','innerHeight - 170')
r('document.title = `All','''const mm={};nodes.forEach(n=>(mm[n.id]??=[]).push(n));const multi=Object.values(mm).filter(a=>new Set(a.map(n=>n.col)).size>1);
const spans=multi.map(a=>Math.max(...a.map(n=>n.col))-Math.min(...a.map(n=>n.col)));
const deeper=multi.filter(a=>a.find(n=>!n.repeat).col>Math.min(...a.map(n=>n.col))).length;
const rep=document.body.appendChild(document.createElement("pre"));rep.id="rep";rep.hidden=true;
const z=+(location.hash.slice(1)||0); if(z){if(z<0)fit();else centre(nodes.find(n=>n.col===6),z)}
rep.textContent=JSON.stringify({deepest,rows,nodes:nodes.length,firsts:firsts.length,k,multi:multi.length,maxSpan:Math.max(0,...spans),deeper,gens:gens.map(g=>[g.c,nodes.filter(n=>n.col===g.c).length,g.ys.length,g.ys[0],g.ys.at(-1),g.years,g.b.textContent])});
document.title = `All''')
open('t.html','w').write(h)
