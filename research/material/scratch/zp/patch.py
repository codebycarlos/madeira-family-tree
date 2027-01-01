import re
s=open('/Users/carlossalazar/Code/familia-vieira/visuals/tree.html').read()
a=s.index('let k = 1, tx = 0'); b=s.index('const firsts = nodes')
new=r'''
let k = 1, tx = 0, ty = 0, frame = 0, anim = 0, minK = 0.02;
const MAX = 2.5, calm = matchMedia("(prefers-reduced-motion: reduce)");
const bounds = world.getBBox();
const paint = () => { frame = 0; world.setAttribute("transform", `translate(${tx} ${ty}) scale(${k})`); };
const draw = () => { frame ||= requestAnimationFrame(paint); };
const stop = () => { cancelAnimationFrame(anim); anim = 0; };
function clampPan() {
  const keep = 120, r = bounds;
  tx = Math.min(innerWidth - keep - r.x * k, Math.max(keep - (r.x + r.width) * k, tx));
  ty = Math.min(innerHeight - keep - r.y * k, Math.max(keep - (r.y + r.height) * k, ty));
}
function zoomTo(next, cx, cy) {
  next = Math.min(MAX, Math.max(minK, next));
  tx = cx - (cx - tx) * next / k; ty = cy - (cy - ty) * next / k; k = next; clampPan(); draw();
}
function fly(k1, wx, wy, sx = innerWidth / 2, sy = innerHeight / 2, ms = 350) {
  stop();
  k1 = Math.min(MAX, Math.max(minK, k1));
  const k0 = k, x0 = tx + wx * k, y0 = ty + wy * k, t0 = performance.now();
  if (calm.matches) ms = 0;
  const step = now => {
    const t = ms ? Math.min(1, Math.max(0, (now - t0) / ms)) : 1, e = 1 - (1 - t) ** 3;
    k = k0 * (k1 / k0) ** e;
    tx = x0 + (sx - x0) * e - wx * k; ty = y0 + (sy - y0) * e - wy * k;
    if (t === 1) clampPan();
    paint(); anim = t < 1 ? requestAnimationFrame(step) : 0;
  };
  step(t0);
}
let goalK = 1;
function zoomStep(f, cx = innerWidth / 2, cy = innerHeight / 2) {
  goalK = Math.min(MAX, Math.max(minK, (anim ? goalK : k) * f));
  fly(goalK, (cx - tx) / k, (cy - ty) / k, cx, cy, 180);
}
const centre = (n, scale) => fly(scale, n.x + BOX / 2, n.y);
function pick(n) {
  picked?.g.classList.remove("on");
  picked = n; n.g.classList.add("on");
  document.getElementById("info").textContent = [n.name, n.year, relation(n.col)].filter(Boolean).join(" · ");
}
function go(n) { pick(n); centre(n, Math.max(k, 0.9)); }
function fit() {
  const b = bounds;
  const f = Math.min((innerWidth - 40) / b.width, (innerHeight - 90) / b.height);
  minK = Math.min(minK, f * 0.8);
  fly(f, b.x + b.width / 2, b.y + b.height / 2, innerWidth / 2, innerHeight / 2 + 15);
}
svg.addEventListener("wheel", e => {
  e.preventDefault(); stop();
  const unit = e.deltaMode === 1 ? 16 : e.deltaMode === 2 ? innerHeight : 1;
  let dx = e.deltaX * unit, dy = e.deltaY * unit;
  if (e.ctrlKey || e.metaKey) {
    const d = Math.max(-60, Math.min(60, dy));
    zoomTo(k * Math.exp(-d * (Math.abs(dy) >= 60 ? 0.004 : 0.01)), e.clientX, e.clientY);
  } else {
    if (e.shiftKey && !dx) { dx = dy; dy = 0; }
    tx -= dx; ty -= dy; clampPan(); draw();
  }
}, {passive: false});
let last, moved = 0;
svg.addEventListener("pointerdown", e => { if (e.button) return; stop(); last = e; moved = 0; });
svg.addEventListener("pointermove", e => {
  if (!last) return;
  const dx = e.clientX - last.clientX, dy = e.clientY - last.clientY;
  moved += Math.abs(dx) + Math.abs(dy);
  if (moved > 5 && !svg.hasPointerCapture(e.pointerId)) svg.setPointerCapture(e.pointerId);
  tx += dx; ty += dy; last = e; clampPan(); draw();
});
for (const t of ["pointerup", "pointercancel"]) svg.addEventListener(t, () => last = null);
svg.addEventListener("click", e => { if (moved > 5) e.stopPropagation(); }, true);
svg.addEventListener("dblclick", e => zoomStep(e.shiftKey ? 0.5 : 2, e.clientX, e.clientY));
addEventListener("keydown", e => {
  if (e.target.matches("input,textarea") || e.metaKey || e.ctrlKey || e.altKey) return;
  const s = e.shiftKey ? 400 : 100;
  const pan = {ArrowLeft: [s, 0], ArrowRight: [-s, 0], ArrowUp: [0, s], ArrowDown: [0, -s]}[e.key];
  if (pan) { stop(); tx += pan[0]; ty += pan[1]; clampPan(); draw(); }
  else if (e.key === "+" || e.key === "=") zoomStep(1.5);
  else if (e.key === "-") zoomStep(1 / 1.5);
  else if (e.key === "0") fit();
  else if (e.key === "Home") centre(me, 1);
  else return;
  e.preventDefault();
});
document.getElementById("in").onclick = () => zoomStep(1.5);
document.getElementById("out").onclick = () => zoomStep(1 / 1.5);
document.getElementById("fit").onclick = fit;
document.getElementById("me").onclick = () => centre(me, 1);
'''
open('new.html','w').write(s[:a]+new+s[b:])
