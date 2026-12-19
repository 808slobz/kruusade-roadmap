"""Build research/reference/ui-mockup.html: a clickable concept of the reworked UI.
roadmap.sh = how it works (side menu, visible map, topic drawer, statuses); kruusade.com/network = how it looks
(smoky ocean background, rounded-square glass nodes, thin curved lines, halo on the focused node, small caps captions).
Real data: Web Design layout + vault notes. Run: python build_ui_mockup.py
"""
import json, os, re, html

ROOT = r"C:\Users\FaZeF\kruusade-roadmap"
layout = json.load(open(os.path.join(ROOT, r"research\library\web-design-layout\web-design.json"), encoding="utf8"))
idx = json.load(open(os.path.join(ROOT, r"data\index.json"), encoding="utf8"))
lib = json.load(open(os.path.join(ROOT, r"research\library\library.json"), encoding="utf8"))

notes = {}
for n in idx["nodes"]:
    if n["track"] != "web-design": continue
    t = open(os.path.join(ROOT, "vault", n["note"]), encoding="utf8").read()
    summ = re.search(r"## Summary\s+(.*?)\n## ", t, re.S)
    res = re.findall(r"- \[ \] \[([^\]]+)\]\((https?://[^)]+)\)", t.split("## Resources", 1)[-1].split("## Related", 1)[0])
    sect = None; typed = []
    for line in t.split("## Resources", 1)[-1].split("## Related", 1)[0].splitlines():
        if line.startswith("### "): sect = line[4:].strip().rstrip("s").lower()
        m = re.match(r"- \[ \] \[([^\]]+)\]\((https?://[^)]+)\)", line)
        if m: typed.append({"t": m.group(1), "u": m.group(2), "k": sect or "article"})
    notes[n["id"]] = {"summary": (summ.group(1).strip() if summ else ""), "res": typed, "week": n["week"], "est": n["est"]}

videos = [i for i in lib["items"] if i["track"] == "web-design" and i["category"] == "video"]
tracks = [("Frontend", 120, "frontend"), ("Backend", 155, "backend"), ("AI Engineer", 191, "ai-engineer"), ("Web Design", 50, "web-design")]

bg = "file:///C:/Users/FaZeF/kruusade-roadmap/assets/background-original.jpg"
DATA = json.dumps({"layout": layout, "notes": notes, "videos": videos}, ensure_ascii=False)

page = r"""<!doctype html><html><head><meta charset="utf-8"><title>Kruusade Roadmap · UI concept</title>
<link href="https://fonts.googleapis.com/css2?family=Outfit:wght@300;400;500;600;700&family=Cormorant+Garamond:ital,wght@1,600&family=UnifrakturCook:wght@700&family=JetBrains+Mono&display=swap" rel="stylesheet">
<style>
:root{--ink:#f4f5f7;--txt:#b9bdc4;--mut:#7d828b;--acc:#7f9cf5;--glass:rgba(20,24,31,.62);--line:rgba(214,220,230,.18);--bd:rgba(214,220,230,.22)}
*{box-sizing:border-box;margin:0}
body{font-family:Outfit,sans-serif;color:var(--txt);background:#0b0e12;height:100vh;overflow:hidden}
.bg{position:fixed;inset:0;background:url('__BG__') center/cover;filter:blur(3px) saturate(.7);transform:scale(1.04)}
.bg:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,11,17,.86),rgba(10,14,22,.78));}
.grid{position:fixed;inset:0;background-image:linear-gradient(rgba(255,255,255,.025) 1px,transparent 1px),linear-gradient(90deg,rgba(255,255,255,.025) 1px,transparent 1px);background-size:56px 56px;pointer-events:none}
/* rail: floating, like the round home button on the network page */
.rail{position:fixed;left:18px;top:18px;bottom:18px;width:58px;display:flex;flex-direction:column;align-items:center;gap:10px;z-index:5}
.rb{width:46px;height:46px;border-radius:50%;background:rgba(10,12,16,.85);border:1.5px solid var(--bd);display:grid;place-items:center;color:var(--ink);cursor:pointer;position:relative;transition:.2s}
.rb:hover,.rb.on{border-color:var(--acc);color:var(--acc)}
.rb svg{width:19px;height:19px;stroke:currentColor;fill:none;stroke-width:1.7}
.rb span{position:absolute;left:58px;white-space:nowrap;background:rgba(10,12,16,.92);border:1px solid var(--bd);padding:5px 10px;border-radius:8px;font-size:12px;opacity:0;pointer-events:none;transition:.15s;color:var(--ink)}
.rb:hover span{opacity:1}
.rail .sp{flex:1}
.wk{width:46px;height:46px;border-radius:50%;background:conic-gradient(var(--acc) 0 43%,rgba(255,255,255,.08) 0);display:grid;place-items:center}
.wk b{width:38px;height:38px;border-radius:50%;background:#0d1016;display:grid;place-items:center;font-size:11px;color:var(--ink);font-weight:600}
/* views */
.view{position:fixed;inset:0 0 0 0;display:none}.view.on{display:block}
.cap{position:fixed;bottom:22px;left:0;right:0;text-align:center;font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:var(--mut);pointer-events:none}
/* HOME: the network web */
#home svg{position:absolute;inset:0;width:100%;height:100%}
.hub{position:absolute;width:240px;height:240px;border-radius:50%;background:radial-gradient(circle,rgba(46,53,66,.75),rgba(30,35,45,.55) 68%,rgba(30,35,45,0) 71%);display:grid;place-items:center;text-align:center;transform:translate(-50%,-50%)}
.hub .wm{font-family:UnifrakturCook;font-size:40px;background:linear-gradient(#fff,#9aa1ab 55%,#e9ebee);-webkit-background-clip:text;color:transparent;filter:drop-shadow(0 2px 2px #000)}
.hub small{display:block;font-family:'Cormorant Garamond';font-style:italic;color:var(--acc);font-size:17px}
.tn{position:absolute;width:118px;height:118px;border-radius:24px;background:rgba(17,20,26,.88);border:1.5px solid var(--bd);transform:translate(-50%,-50%);display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;cursor:pointer;transition:border-color .2s, box-shadow .2s}
.tn:hover{border-color:rgba(127,156,245,.7);box-shadow:0 0 0 8px rgba(127,156,245,.06)}
.tn b{color:var(--ink);font-weight:600;font-size:14px}.tn i{font-style:normal;font-size:11px;color:var(--mut)}
.ring{width:38px;height:38px}
.home-card{position:absolute;right:28px;top:28px;width:300px;background:var(--glass);backdrop-filter:blur(12px);border:1.5px solid var(--bd);border-radius:22px;padding:20px}
.k{font-family:'Cormorant Garamond';font-style:italic;color:var(--acc);font-size:20px}
.home-card h3{color:var(--ink);font-size:18px;margin:2px 0 12px}
.todo{display:flex;gap:10px;align-items:center;padding:8px 0;border-top:1px solid rgba(255,255,255,.06);font-size:13.5px;cursor:pointer}
.chk{width:18px;height:18px;border-radius:50%;border:1.5px solid var(--acc);flex:none}
/* MAP */
#map .top{position:absolute;left:90px;right:18px;top:14px;padding:10px 18px;border-radius:20px;background:rgba(12,15,20,.6);backdrop-filter:blur(12px);border:1px solid var(--line);display:flex;align-items:center;gap:18px;z-index:3}
#map h1{font-family:Outfit;font-weight:700;letter-spacing:-.025em;color:var(--ink);font-size:30px}
.pill{display:flex;background:rgba(70,72,76,.45);backdrop-filter:blur(10px);border-radius:999px;padding:4px;gap:2px}
.pill a{padding:7px 14px;border-radius:999px;font-size:13px;color:var(--txt);cursor:pointer}.pill a.on{background:rgba(10,12,16,.85);color:var(--ink)}
.prog{margin-left:auto;display:flex;align-items:center;gap:10px;font-size:12px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
.bar{width:180px;height:6px;border-radius:9px;background:rgba(255,255,255,.08);overflow:hidden}.bar i{display:block;height:100%;background:var(--acc);width:0;transition:.4s}
#stage{position:absolute;inset:0;cursor:grab}#stage:active{cursor:grabbing}
#world{position:absolute;left:0;top:0;transform-origin:0 0}
.nd{position:absolute;border-radius:14px;display:flex;align-items:center;justify-content:center;text-align:center;font-size:13.5px;color:var(--ink);cursor:pointer;transition:border-color .2s,background .2s,opacity .2s;user-select:none;padding:0 10px}
.nd.topic{background:rgba(24,29,38,.92);border:1.5px solid rgba(214,220,230,.34);font-weight:600;font-size:14.5px}
.nd.subtopic{background:rgba(14,17,22,.82);border:1px solid rgba(214,220,230,.16);color:#d6d9de}
.nd:hover{border-color:rgba(127,156,245,.75)}
.nd.learning{border-color:var(--acc);box-shadow:0 0 0 6px rgba(127,156,245,.10)}
.nd.done{opacity:.45;text-decoration:line-through}.nd.done:after{content:"✓";position:absolute;right:10px;color:var(--acc);text-decoration:none}
.nd.skip{opacity:.25}
.nd.sel{border-color:var(--acc)}
.halo{position:absolute;border-radius:50%;background:radial-gradient(circle,rgba(80,92,116,.7),rgba(55,64,82,.45) 50%,rgba(40,46,58,0) 70%);pointer-events:none;transition:all .35s}
.lbl{position:absolute;display:flex;align-items:center;justify-content:center;font-size:11px;letter-spacing:.18em;color:var(--acc)}
.ttl{position:absolute;font-family:'Cormorant Garamond';font-style:italic;color:var(--acc);font-size:30px;display:flex;justify-content:center}
.lg{position:absolute;border:1px solid var(--line);border-radius:18px;padding:16px;font-size:13px;background:rgba(14,17,22,.5)}
.lg b{display:block;color:var(--mut);font-weight:400;font-size:11px;letter-spacing:.14em;text-transform:uppercase;margin-bottom:8px}
.lg div{padding:4px 0;color:var(--ink)}
.par{position:absolute;font-size:13px;color:var(--mut);border:1px dashed var(--line);border-radius:18px;padding:16px;line-height:1.5}
/* DRAWER */
.dr{position:fixed;right:16px;top:16px;bottom:16px;width:420px;background:rgba(15,18,24,.80);backdrop-filter:blur(16px);border:1.5px solid var(--bd);border-radius:24px;transform:translateX(460px);transition:transform .3s cubic-bezier(.2,.8,.2,1);z-index:6;display:flex;flex-direction:column}
.dr.on{transform:none}
.dh{display:flex;align-items:center;gap:8px;padding:16px 16px 0}
.tabs{display:flex;background:rgba(70,72,76,.4);border-radius:999px;padding:3px}.tabs a{padding:6px 12px;border-radius:999px;font-size:12.5px;cursor:pointer}.tabs a.on{background:#0b0e12;color:var(--ink)}
.st{margin-left:auto;display:flex;border:1px solid var(--bd);border-radius:12px;overflow:hidden}.st a{padding:6px 10px;font-size:12px;cursor:pointer;border-left:1px solid var(--bd)}.st a:first-child{border:0}.st a.on{background:rgba(127,156,245,.18);color:var(--ink)}
.x{width:30px;height:30px;border-radius:50%;border:1px solid var(--bd);display:grid;place-items:center;cursor:pointer;color:var(--ink)}
.db{padding:18px 22px;overflow:auto;flex:1}
.db .num{font-family:'Cormorant Garamond';font-style:italic;color:var(--acc);font-size:18px}
.db h2{color:var(--ink);font-size:25px;font-weight:700;letter-spacing:-.02em;margin:2px 0 10px}
.db p{font-size:14px;line-height:1.65}
.meta{display:flex;gap:8px;margin:12px 0 16px}.meta span{font:12px 'JetBrains Mono';background:rgba(255,255,255,.05);padding:4px 8px;border-radius:7px}
.rec{border:1.5px solid rgba(127,156,245,.45);border-radius:18px;padding:14px;margin-bottom:14px;background:rgba(127,156,245,.05)}
.rec small{color:var(--acc);font-size:11px;letter-spacing:.12em;text-transform:uppercase}
.vid{margin-top:10px;border-radius:12px;overflow:hidden;aspect-ratio:16/9;background:#000 center/cover;position:relative;cursor:pointer}
.vid:after{content:"▶";position:absolute;inset:0;display:grid;place-items:center;font-size:30px;color:#fff;background:rgba(0,0,0,.35)}
.rec b{display:block;color:var(--ink);font-size:14px;margin-top:8px}.rec i{font-style:normal;font-size:12px;color:var(--mut)}
.free{border:1.5px solid var(--bd);border-radius:18px;padding:14px}
.free small{color:var(--mut);font-size:11px;letter-spacing:.14em;text-transform:uppercase}
.r{display:flex;gap:9px;align-items:flex-start;padding:7px 0;font-size:13.5px;color:var(--ink);cursor:pointer}
.bd{font-size:10.5px;padding:2px 7px;border-radius:6px;flex:none;margin-top:2px;text-transform:capitalize}
.bd.article{background:rgba(201,180,88,.18);color:#e5d48c}.bd.video{background:rgba(167,139,250,.2);color:#c4b5fd}.bd.official,.bd.doc,.bd.book{background:rgba(127,156,245,.2);color:#b4c4fb}.bd.tool{background:rgba(110,200,160,.18);color:#9ee2c4}
.note{width:100%;min-height:200px;background:rgba(0,0,0,.25);border:1px solid var(--bd);border-radius:14px;color:var(--ink);font:14px Outfit;padding:12px;resize:vertical}
.keys{font-size:11px;color:var(--mut);letter-spacing:.12em;text-transform:uppercase;padding:0 22px 16px}
</style></head><body>
<div class="bg"></div><div class="grid"></div>

<nav class="rail">
  <div class="rb on" data-v="home"><svg viewBox="0 0 24 24"><path d="M3 11l9-7 9 7v9a1 1 0 0 1-1 1h-5v-6H9v6H4a1 1 0 0 1-1-1z"/></svg><span>Home</span></div>
  <div class="rb" data-v="map"><svg viewBox="0 0 24 24"><circle cx="6" cy="6" r="2.5"/><circle cx="18" cy="12" r="2.5"/><circle cx="6" cy="18" r="2.5"/><path d="M8.3 7l7.4 4M8.3 17l7.4-4"/></svg><span>Roadmaps</span></div>
  <div class="rb"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3"/><path d="M3 10h18M8 3v4M16 3v4"/></svg><span>Program</span></div>
  <div class="rb"><svg viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9l5 3-5 3z"/></svg><span>Videos</span></div>
  <div class="rb"><svg viewBox="0 0 24 24"><path d="M4 5a2 2 0 0 1 2-2h12v18H6a2 2 0 0 1-2-2z"/><path d="M8 7h6"/></svg><span>Library</span></div>
  <div class="rb"><svg viewBox="0 0 24 24"><path d="M8 7l-5 5 5 5M16 7l5 5-5 5"/></svg><span>Projects</span></div>
  <div class="rb"><svg viewBox="0 0 24 24"><path d="M12 3l8 4v10l-8 4-8-4V7z"/></svg><span>Vault (Obsidian)</span></div>
  <div class="sp"></div>
  <div class="wk" title="This week 3/7"><b>3/7</b></div>
  <div class="rb"><svg viewBox="0 0 24 24"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg><span>Lock</span></div>
</nav>

<section class="view on" id="home">
  <svg id="homeSvg"></svg>
  <div class="hub" id="hub"><div><div class="wm">Kruusade</div><small>Learn. Build. Ship.</small></div></div>
  <div class="home-card">
    <div class="k">Week 01</div><h3>Dec 21 – Dec 27 · Foundations</h3>
    <div class="todo"><span class="chk"></span>Internet</div>
    <div class="todo"><span class="chk"></span>How does the internet work?</div>
    <div class="todo"><span class="chk"></span>What is HTTP?</div>
    <div class="todo"><span class="chk"></span>What is Domain Name?</div>
    <div class="todo" onclick="openTrack('custom-visual-hierarchy')"><span class="chk"></span>Visual Hierarchy <span style="margin-left:auto;color:var(--mut);font-size:11px">DESIGN</span></div>
  </div>
  <div class="cap">Drag the web · pick a track</div>
</section>

<section class="view" id="map">
  <div class="top"><h1>Web Design</h1>
    <div class="pill"><a class="on">Roadmap</a><a>Projects</a><a>Resources</a></div>
    <div class="prog"><span id="pc">0 of 50 done</span><div class="bar"><i id="pb"></i></div></div></div>
  <div id="stage"><div id="world"><svg id="edges" style="position:absolute;overflow:visible;left:0;top:0"></svg><div class="halo" id="halo"></div></div></div>
  <div class="cap">Drag to pan · scroll to zoom · click a node · L / D / S</div>
</section>

<aside class="dr" id="dr">
  <div class="dh"><div class="tabs"><a class="on" data-t="res">Resources</a><a data-t="notes">My notes</a></div>
    <div class="st"><a data-s="learning">Learning</a><a data-s="done">Done</a><a data-s="skip">Skip</a></div>
    <div class="x" onclick="closeDr()">✕</div></div>
  <div class="db" id="db"></div>
  <div class="keys">Esc to close · L learning · D done · S skip</div>
</aside>

<script>
const D=__DATA__;
const $=s=>document.querySelector(s);
const status={};
// ---------- rail ----------
document.querySelectorAll('.rb[data-v]').forEach(b=>b.onclick=()=>show(b.dataset.v));
function show(v){document.querySelectorAll('.view').forEach(x=>x.classList.toggle('on',x.id==v));document.querySelectorAll('.rb[data-v]').forEach(x=>x.classList.toggle('on',x.dataset.v==v));if(v!='map')closeDr();if(v=='home')drawHome()}
// ---------- home web ----------
const TR=__TRACKS__;
let off=[[-260,-150],[250,-190],[-230,190],[270,150]];
function drawHome(){
  const W=innerWidth,H=innerHeight,cx=W/2-40,cy=H/2;$('#hub').style.left=cx+'px';$('#hub').style.top=cy+'px';
  document.querySelectorAll('.tn').forEach(e=>e.remove());let s='';
  TR.forEach((t,i)=>{const [dx,dy]=off[i],x=cx+dx,y=cy+dy;
    const el=document.createElement('div');el.className='tn';el.style.left=x+'px';el.style.top=y+'px';
    const p=t[2]=='web-design'?Object.values(status).filter(v=>v=='done').length/50:0;
    el.innerHTML=`<svg class="ring" viewBox="0 0 36 36"><circle cx="18" cy="18" r="15" fill="none" stroke="rgba(255,255,255,.1)" stroke-width="3"/><circle cx="18" cy="18" r="15" fill="none" stroke="#7f9cf5" stroke-width="3" stroke-dasharray="${p*94} 94" transform="rotate(-90 18 18)" stroke-linecap="round"/></svg><b>${t[0]}</b><i>${t[1]} topics</i>`;
    el.onclick=()=>t[2]=='web-design'?show('map'):el.animate([{transform:'translate(-50%,-50%) scale(1)'},{transform:'translate(-50%,-50%) scale(.95)'},{transform:'translate(-50%,-50%) scale(1)'}],250);
    drag(el,i);document.getElementById('home').appendChild(el);
    const mx=(cx+x)/2+dy*.25,my=(cy+y)/2-dx*.25;s+=`<path d="M${cx},${cy} Q${mx},${my} ${x},${y}" stroke="rgba(255,255,255,.45)" stroke-width="1.2" fill="none"/>`;});
  // faint dotted cross links, like the network page
  for(let i=0;i<4;i++){const a=off[i],b=off[(i+1)%4];s+=`<path d="M${cx+a[0]},${cy+a[1]} L${cx+b[0]},${cy+b[1]}" stroke="rgba(255,255,255,.16)" stroke-dasharray="2 6" fill="none"/>`}
  $('#homeSvg').innerHTML=s;}
function drag(el,i){el.onpointerdown=e=>{const sx=e.clientX,sy=e.clientY,o=[...off[i]];let moved=false;
  const mv=ev=>{moved=true;off[i]=[o[0]+ev.clientX-sx,o[1]+ev.clientY-sy];el.style.left=(innerWidth/2-40+off[i][0])+'px';el.style.top=(innerHeight/2+off[i][1])+'px';drawLines()};
  const up=()=>{removeEventListener('pointermove',mv);removeEventListener('pointerup',up);if(moved)drawHome()};addEventListener('pointermove',mv);addEventListener('pointerup',up);}}
function drawLines(){}
// ---------- map ----------
const L=D.layout,minX=Math.min(...L.nodes.map(n=>n.x))-80,minY=Math.min(...L.nodes.map(n=>n.y))-120;
const world=$('#world'),by={};
L.nodes.forEach(n=>{by[n.id]=n;const x=n.x-minX,y=n.y-minY;let el;
  if(n.type=='topic'||n.type=='subtopic'){el=document.createElement('div');el.className='nd '+n.type;el.textContent=n.label;el.onclick=e=>{e.stopPropagation();openNode(n.id)}}
  else if(n.type=='label'){el=document.createElement('div');el.className='lbl';el.textContent=n.label}
  else if(n.type=='title'){el=document.createElement('div');el.className='ttl';el.textContent=n.label}
  else if(n.type=='linksgroup'){el=document.createElement('div');el.className='lg';el.innerHTML='<b>'+n.label+'</b>'+n.links.map(l=>'<div>◌ '+l.label+'</div>').join('')}
  else if(n.type=='paragraph'){el=document.createElement('div');el.className='par';el.textContent=n.label}
  else return;
  Object.assign(el.style,{left:x+'px',top:y+'px',width:n.w+'px',height:(n.type=='linksgroup'||n.type=='paragraph')?'auto':n.h+'px'});el.id='n-'+n.id;world.appendChild(el)});
function hp(n,h){const x=n.x-minX,y=n.y-minY;return {w:[x+n.w/2,y],x:[x+n.w/2,y+n.h],y:[x,y+n.h/2],z:[x+n.w,y+n.h/2]}[h[0]]}
let es='';L.edges.forEach(e=>{const [x1,y1]=hp(by[e.source],e.sourceHandle),[x2,y2]=hp(by[e.target],e.targetHandle);
  if(e.dashed){const dx=(x2-x1)*.55;es+=`<path d="M${x1},${y1} C${x1+dx},${y1} ${x2-dx},${y2} ${x2},${y2}" stroke="rgba(255,255,255,.22)" stroke-width="1.1" stroke-dasharray="2 5" fill="none"/>`}
  else es+=`<path d="M${x1},${y1} L${x2},${y2}" stroke="rgba(255,255,255,.5)" stroke-width="1.3" fill="none"/>`});
$('#edges').innerHTML=es;
let sc=.85,tx=0,ty=150;function apply(){world.style.transform=`translate(${tx}px,${ty}px) scale(${sc})`}
function center(){tx=(innerWidth-(1400*sc))/2+20;apply()}center();addEventListener('resize',center);
const st=$('#stage');st.onpointerdown=e=>{if(e.target.closest('.nd'))return;const sx=e.clientX-tx,sy=e.clientY-ty;const mv=ev=>{tx=ev.clientX-sx;ty=ev.clientY-sy;apply()};const up=()=>{removeEventListener('pointermove',mv);removeEventListener('pointerup',up)};addEventListener('pointermove',mv);addEventListener('pointerup',up)};
st.onwheel=e=>{e.preventDefault();const k=e.deltaY<0?1.1:.9,ns=Math.min(1.6,Math.max(.35,sc*k));tx=e.clientX-(e.clientX-tx)*ns/sc;ty=e.clientY-(e.clientY-ty)*ns/sc;sc=ns;apply()};
let cur=null;
function openTrack(id){show('map');setTimeout(()=>openNode(id,true),50)}
function openNode(id,focus){cur=id;document.querySelectorAll('.nd.sel').forEach(x=>x.classList.remove('sel'));const el=$('#n-'+id);el.classList.add('sel');
  const n=by[id],h=$('#halo'),r=Math.max(n.w,140)+90;Object.assign(h.style,{width:r+'px',height:r+'px',left:(n.x-minX+n.w/2-r/2)+'px',top:(n.y-minY+n.h/2-r/2)+'px'});
  if(focus){ty=innerHeight/2-(n.y-minY)*sc;apply()}
  renderDr('res');$('#dr').classList.add('on');syncSt()}
function closeDr(){$('#dr').classList.remove('on');cur=null;$('#halo').style.width='0px'}
function renderDr(tab){document.querySelectorAll('.tabs a').forEach(a=>a.classList.toggle('on',a.dataset.t==tab));const n=by[cur],d=D.notes[cur]||{res:[]};
  if(tab=='notes'){$('#db').innerHTML=`<div class="num">My notes</div><h2>${n.label}</h2><textarea class="note" placeholder="Saved to the ## My notes section of the vault note…"></textarea>`;return}
  const w=n.label.toLowerCase().split(/\W+/).filter(x=>x.length>3);const v=D.videos.find(x=>w.some(k=>x.title.toLowerCase().includes(k)))||D.videos[0];
  $('#db').innerHTML=`<div class="num">Week ${d.week??'–'}</div><h2>${n.label}</h2><p>${d.summary||''}</p>
   <div class="meta"><span>${d.est??1} h</span><span>${n.type}</span><span>${cur.startsWith('custom-')?'custom node':'roadmap.sh'}</span></div>
   <div class="rec"><small>★ Recommended · free</small><div class="vid" style="background-image:url(${v.thumbnail})"></div><b>${v.title}</b><i>${v.provider} · ${v.length} · plays inside the app</i></div>
   <div class="free"><small>Free resources</small>${d.res.map(r=>`<div class="r"><span class="bd ${r.k}">${r.k}</span>${r.t}</div>`).join('')||'<div class="r" style="color:var(--mut)">No resources yet</div>'}</div>`}
document.querySelectorAll('.tabs a').forEach(a=>a.onclick=()=>renderDr(a.dataset.t));
function setSt(s){if(!cur)return;status[cur]=status[cur]==s?null:s;const el=$('#n-'+cur);el.classList.remove('learning','done','skip');if(status[cur])el.classList.add(status[cur]);syncSt();
  const dn=Object.values(status).filter(v=>v=='done').length;$('#pc').textContent=dn+' of 50 done';$('#pb').style.width=(dn/50*100)+'%'}
function syncSt(){document.querySelectorAll('.st a').forEach(a=>a.classList.toggle('on',status[cur]==a.dataset.s))}
document.querySelectorAll('.st a').forEach(a=>a.onclick=()=>setSt(a.dataset.s));
addEventListener('keydown',e=>{if(e.target.tagName=='TEXTAREA')return;if(e.key=='Escape')closeDr();const m={l:'learning',d:'done',s:'skip'}[e.key.toLowerCase()];if(m)setSt(m)});
drawHome();addEventListener('resize',()=>{if($('#home').classList.contains('on'))drawHome()});
</script></body></html>"""
page = page.replace("__BG__", bg).replace("__DATA__", DATA).replace("__TRACKS__", json.dumps(tracks))
out = os.path.join(ROOT, r"research\reference\ui-mockup.html")
open(out, "w", encoding="utf8").write(page)
print(out, len(page))
