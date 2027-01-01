import sys
h=open('/Users/carlossalazar/Code/familia-vieira/visuals/tree.html').read()
h=h.replace('<script>','<script>const T0=performance.now();',1)
extra='''
const T1=performance.now();
addEventListener("load",async()=>{
const raf=()=>new Promise(r=>requestAnimationFrame(r));
const st=(a)=>{a.sort((x,y)=>x-y);return "median "+a[a.length>>1].toFixed(1)+" p95 "+a[Math.floor(a.length*.95)].toFixed(1)+" max "+a.at(-1).toFixed(1)};
const run=async f=>{const a=[];let p=await raf();for(let i=0;i<120;i++){f(i);const t=await raf();a.push(t-p);p=t}return st(a)};
const o={script:(T1-T0).toFixed(1),els:document.querySelectorAll("*").length,svg:svg.querySelectorAll("*").length,boxes:nodes.length,people:firsts.length,rows,cols:deepest+1};
o.pan1=await run(i=>{tx-=6;draw()});
fit();o.fitScale=k.toFixed(4);o.bbox=JSON.stringify([world.getBBox().width,world.getBBox().height]);
o.panFit=await run(i=>{tx+=i%2?3:-3;draw()});
o.zoom=await run(i=>zoom(i<60?1.06:1/1.06));
document.title=JSON.stringify(o);document.body.innerHTML="";document.body.dataset.done=1;
});
</script>'''
i=h.rindex('</script>');h=h[:i]+extra+h[i+9:]
open('bench.html','w').write(h)
