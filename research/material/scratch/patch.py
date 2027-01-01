import pathlib
def sub(path, old, new):
    p = pathlib.Path(path); t = p.read_text()
    assert t.count(old) == 1, old
    p.write_text(t.replace(old, new))
g = "scripts/globe_data.py"
sub(g, '''EVENTS = {"born"''', '''# Churches are the parish pins above. SITES are the other locations. "at" is OpenStreetMap ("osm" is the object).
# Every event here was read on a scan or comes from an archive entry. Never guess a burial place.
OSM = "https://www.openstreetmap.org/"
SITES = [
    {"name": "Canhas parish cemetery", "kind": "Parish cemetery, burial not recorded", "at": [-17.11045, 32.69450],
     "osm": OSM + "way/134743123", "note": "The cemetery beside Canhas church. No record read says that anyone below was buried here.",
     "events": [{"type": "died", "year": 1973, "text": "Francisco Vieira Chá-Chá died in Canhas. Burial place not recorded.",
                 "record": "729670"}]},
    {"name": "Lombo da Piedade", "kind": "Hamlet in Canhas", "at": [-17.11209, 32.69624], "osm": OSM + "node/3995321026",
     "note": "The marker is the hamlet, not a house.",
     "events": [{"type": "died", "year": 1870, "text": "Francisca de Jesus died here on 30 June 1870, aged 71, with no will.",
                 "record": "5992"}]},
    {"name": "Sé, Funchal cathedral", "kind": "Church", "at": [-16.90830, 32.64780], "osm": "", "note": "",
     "events": [{"type": "slavery", "year": 1692, "text": "Manuel de Amil, held in slavery by João Barreto de Amil, married Felícia dos Santos here on 5 December 1692.",
                 "record": "491124"}]},
    {"name": "Canhas church registers", "kind": "Church", "at": [-17.11068, 32.69433], "osm": "",
     "note": "What the Canhas books say about the household that held Maria and her son Manuel in slavery.",
     "events": [
         {"type": "slavery", "year": 1693, "text": "Canhas entered Manuel de Amil's marriage, calling him a servant (servo) and his late mother Maria a slave of João Barreto de Amil.", "record": "169509"},
         {"type": "slavery", "year": 1693, "text": "The will of D. Maria da Candelária, João Barreto's wife, promised freedom to a young woman, Maria (not Manuel's mother), and to a 'Manoel the elder'. That he is our Manuel is only possible.", "record": "5094"},
         {"type": "burial", "year": 1708, "text": "João Barreto de Amil, who held Manuel in slavery, died. His will asked for burial in Nossa Senhora da Piedade; which chapel that is has not been identified.", "record": "5094"}]},
    {"name": "Rio de Janeiro", "kind": "Planned destination", "at": [-43.46384, -22.93815], "osm": OSM + "relation/2697338",
     "note": "A passport file shows a plan to travel. It does not prove arrival. The marker is the city, not an address.",
     "events": [{"type": "emigration", "year": 1885, "text": "Paulino Vieira Chá-Chá, brother of João Vieira Chá-chá (born 1829), asked for a passport to Rio de Janeiro with his wife and three children.",
                 "record": "827556"}]},
]

EVENTS = {"born"''')
sub(g, '''    "const PEOPLE = " + json.dumps(people, ensure_ascii=False) + ";\\n")''', '''    "const PEOPLE = " + json.dumps(people, ensure_ascii=False) + ";\\n"
    "const SITES = " + json.dumps(SITES, ensure_ascii=False) + ";\\n")''')

h = "visuals/globe.html"
sub(h, '''  #problem { position: absolute; z-index: 3; top: 62px;''', '''  .site { width: 14px; height: 14px; padding: 0; background: #a4501c; border: 2px solid #fff; box-shadow: 0 0 0 1px #a4501c; transform-origin: center; border-radius: 0; rotate: 45deg }
  .site.current { background: #1c2730 }
  #problem { position: absolute; z-index: 3; top: 110px;''')
sub(h, '''    </div>
  </div>
  <div id="problem"''', '''    </div>
    <div class="group" id="types" role="group" aria-label="Events shown">
      <button data-type="born" aria-pressed="true">Births</button><button data-type="baptised" aria-pressed="true">Baptisms</button><button data-type="married" aria-pressed="true">Marriages</button><button data-type="died" aria-pressed="true">Deaths</button><button data-type="burial" aria-pressed="true">Burial wishes</button><button data-type="emigration" aria-pressed="true">Emigration</button><button data-type="slavery" aria-pressed="true">Slavery</button>
    </div>
  </div>
  <div id="problem"''')
sub(h, '''    people.get(id).what.push(what && `${what} ${year}`);
    people.get(id).year = Math.min(people.get(id).year, year);''', '''    if (what) people.get(id).what.push([what, year]);''')
sub(h, '''const presentAt = (place) => [...(presence[place]?.values() || [])].filter((p) => p.year <= year).sort((a, b) => a.year - b.year);''', '''const TYPE_NAMES = { born: "Born", baptised: "Baptised", married: "Married", died: "Died", burial: "Burial wish", emigration: "Emigration", slavery: "Slavery" };
const types = new Set(Object.keys(TYPE_NAMES));
const presentAt = (place) => [...(presence[place]?.values() || [])].flatMap(({ id, year: since, what }) => {
  if (place === NO_PLACE) return since <= year ? [{ id, year: since, what: [] }] : [];
  const seen = what.filter(([type, when]) => types.has(type.toLowerCase()) && when <= year);
  return seen.length ? [{ id, year: Math.min(...seen.map(([, when]) => when)), what: seen.map((e) => e.join(" ")) }] : [];
}).sort((a, b) => a.year - b.year);
const eventsAt = (site) => site.events.filter((e) => types.has(e.type) && e.year <= year);
const liveSites = () => SITES.filter((s) => eventsAt(s).length);
const siteRow = (site) => el("button", { className: "row", onclick: () => openSite(site.name) },
  el("span", {}, site.name, el("small", { textContent: site.kind })), el("span", { className: "num", textContent: eventsAt(site).length }));
function renderSite(name) {
  const site = SITES.find((s) => s.name === name), events = eventsAt(site);
  return [el("h2", { textContent: site.name }), el("p", { className: "sub", textContent: site.kind }),
    site.note ? el("p", { className: "sub", textContent: site.note }) : null,
    ...events.flatMap((e) => [el("h3", { textContent: `${e.year} · ${TYPE_NAMES[e.type]}` }), el("p", {}, `${e.text} `,
      el("a", { href: ARCHIVE + e.record, target: "_blank", rel: "noopener", textContent: "Archive source" }))]),
    events.length ? null : el("p", { className: "sub", textContent: "Nothing to show with these filters and this year." }),
    site.osm ? el("p", { className: "note" }, el("a", { href: site.osm, target: "_blank", rel: "noopener", textContent: "Location from OpenStreetMap" })) : null].filter(Boolean);
}
function openSite(name) {
  stop();
  go({ kind: "site", id: name });
  map.flyTo({ center: SITES.find((s) => s.name === name).at, zoom: Math.max(map.getZoom(), 14.5), duration: 900 });
}''')
sub(h, '''  return [...rows, el("h3", { textContent: "Not on the map" })''', '''  const sites = liveSites();
  if (sites.length) rows.push(el("h3", { textContent: "Chapels, cemeteries and other sites" }), ...sites.map(siteRow));
  return [...rows, el("h3", { textContent: "Not on the map" })''')
sub(h, '''Each marker is a parish church or town centre, not a home address.''', '''Each round marker is a parish church or town centre, not a home address. Diamonds are other sites.''')
sub(h, '''`None by ${year}`''', '''"Nothing with these filters and year"''')
sub(h, '''const RENDER = { home: renderHome,''', '''const RENDER = { site: () => renderSite(view.id), home: renderHome,''')
sub(h, '''const TITLE = { home:''', '''const TITLE = { site: (v) => v.id, home:''')
sub(h, '''let markers = [];''', '''let markers = [];
let siteMarkers = [];
function drawSites() {
  for (const marker of siteMarkers) marker.remove();
  siteMarkers = liveSites().map((site) => {
    const pin = el("button", { className: "site", title: `${site.name}: ${site.kind}` });
    pin.setAttribute("aria-label", pin.title);
    pin.classList.toggle("current", view.kind === "site" && view.id === site.name);
    pin.onclick = (event) => { event.stopPropagation(); openSite(site.name); };
    // Offset so a site on a church or next to it is not hidden under the parish pin.
    const offset = [site.name.endsWith("registers") ? -16 : 16, site.kind === "Planned destination" ? 0 : 14];
    return new maplibregl.Marker({ element: pin, offset }).setLngLat(site.at).addTo(map);
  });
}''')
sub(h, '''  for (const marker of markers) marker.remove();
  const current''', '''  for (const marker of markers) marker.remove();
  drawSites();
  const current''')
sub(h, '''  if (view.kind === "home" || view.kind === "place") render();''', '''  if (["home", "place", "site"].includes(view.kind)) render();''')
sub(h, '''byId("views").onclick''', '''byId("types").onclick = (event) => {
  const type = event.target.dataset.type;
  if (!type) return;
  types.has(type) ? types.delete(type) : types.add(type);
  event.target.setAttribute("aria-pressed", types.has(type));
  render();
  drawMap();
};
byId("views").onclick''')
sub(h, '''  atlantic: mapped
};''', '''  atlantic: [...mapped, "Rio de Janeiro"]
};''')
sub(h, '''bounds.extend(PLACES[place].at)''', '''bounds.extend((PLACES[place] || SITES.find((s) => s.name === place)).at)''')
