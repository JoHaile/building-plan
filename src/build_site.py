"""Build the self-contained index.html presentation viewer."""
import os, re, json

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SVG = os.path.join(ROOT, "svg")

SHEETS = [
    ("ground", "ground-floor.svg", "Ground Floor", "A-101",
     "Two bedrooms, shared toilet, U-stair, corridor, living &amp; dining, kitchen."),
    ("first", "first-floor.svg", "First Floor", "A-102",
     "Five bedrooms, shared toilet, corridor and the central U-stair."),
    ("second", "second-floor.svg", "Second Floor", "A-103",
     "Five bedrooms, shared toilet and the stair landing."),
    ("elev", "front-elevation.svg", "Front Elevation", "A-104",
     "Quartz painted walls, rubble stone piers, turned balustrades and tiled roofs."),
]


def load(name):
    with open(os.path.join(SVG, name), "r", encoding="utf-8") as fh:
        s = fh.read()
    s = re.sub(r"<\?xml[^>]*\?>", "", s)
    s = re.sub(r"<!DOCTYPE[^>]*>", "", s)
    s = s.replace('width="1740" height="1400"', 'width="100%" height="100%"')
    s = s.replace('preserveAspectRatio', 'data-par')  # ensure we control it
    s = s.replace('<svg ', '<svg preserveAspectRatio="xMidYMid meet" ', 1)
    return s.strip()


def main():
    panels, tabs, meta = [], [], []
    for i, (key, fname, title, no, desc) in enumerate(SHEETS):
        svg = load(fname)
        active = " active" if i == 0 else ""
        panels.append(f'<div class="panel{active}" id="panel-{key}" data-key="{key}">{svg}</div>')
        tabs.append(f'<button class="tab{active}" data-target="{key}" role="tab">'
                    f'<span class="tab-no">{no}</span><span class="tab-name">{title}</span></button>')
        meta.append(f'<div class="meta{active}" id="meta-{key}">{desc}</div>')

    html = TEMPLATE.replace("__TABS__", "\n".join(tabs)) \
                   .replace("__PANELS__", "\n".join(panels)) \
                   .replace("__META__", "\n".join(meta))

    out = os.path.join(ROOT, "index.html")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(html)
    print("wrote", out, len(html))


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Proposed Three-Storey Residence — Presentation Set</title>
<style>
  :root{
    --bg:#11161c; --bg2:#161d25; --line:#26313d; --ink:#e8edf2; --dim:#8fa0b1;
    --accent:#c9a15f; --accent2:#7fb2c9; --paper:#f6f1e6;
    --shadow:0 24px 60px rgba(0,0,0,.55), 0 2px 0 rgba(255,255,255,.04) inset;
  }
  *{box-sizing:border-box}
  html,body{height:100%}
  body{
    margin:0; background:radial-gradient(1200px 700px at 60% -10%, #1d2732 0%, var(--bg) 55%, #0b0f14 100%);
    color:var(--ink); font-family:"Segoe UI",system-ui,-apple-system,"Trebuchet MS",sans-serif;
    display:flex; flex-direction:column; overflow:hidden;
  }
  header{
    display:flex; align-items:center; gap:18px; padding:14px 22px 12px;
    border-bottom:1px solid var(--line); background:rgba(13,18,24,.72); backdrop-filter:blur(8px);
  }
  .brand{display:flex; flex-direction:column; gap:2px; min-width:0}
  .brand h1{margin:0; font-family:Georgia,"Times New Roman",serif; font-size:17px; letter-spacing:.6px; font-weight:700}
  .brand span{font-size:11px; color:var(--dim); letter-spacing:1.8px; text-transform:uppercase}
  .badge{
    margin-left:auto; font-size:10.5px; letter-spacing:1.6px; text-transform:uppercase;
    color:var(--accent); border:1px solid rgba(201,161,95,.35); padding:6px 11px; border-radius:999px;
    background:rgba(201,161,95,.08); white-space:nowrap
  }
  nav{display:flex; gap:6px; padding:10px 22px 0; flex-wrap:wrap; border-bottom:1px solid var(--line); background:rgba(13,18,24,.5)}
  .tab{
    appearance:none; border:1px solid transparent; border-bottom:none; cursor:pointer;
    background:transparent; color:var(--dim); padding:9px 15px 11px; border-radius:9px 9px 0 0;
    font:inherit; font-size:13px; font-weight:600; display:flex; align-items:center; gap:9px;
    transition:color .16s, background .16s, border-color .16s;
  }
  .tab:hover{color:#cbd7e2; background:rgba(255,255,255,.035)}
  .tab.active{color:#fff; background:var(--bg2); border-color:var(--line); position:relative}
  .tab.active:after{content:""; position:absolute; left:0; right:0; bottom:-1px; height:2px; background:linear-gradient(90deg,var(--accent),transparent)}
  .tab-no{font-size:9.5px; letter-spacing:1px; color:var(--accent); opacity:.85; font-weight:700}
  .tab.active .tab-no{opacity:1}

  .bar{
    display:flex; align-items:center; gap:14px; padding:9px 22px; border-bottom:1px solid var(--line);
    background:rgba(20,27,35,.75); flex-wrap:wrap;
  }
  .group{display:flex; align-items:center; gap:7px}
  .group + .group{padding-left:14px; border-left:1px solid var(--line)}
  .btn{
    appearance:none; cursor:pointer; font:inherit; font-size:12px; font-weight:600;
    color:#c7d3de; background:#1c2530; border:1px solid #2c3945; border-radius:7px;
    min-width:32px; height:30px; padding:0 10px; display:inline-flex; align-items:center; justify-content:center;
    transition:background .15s, border-color .15s, color .15s, transform .1s;
  }
  .btn:hover{background:#24303d; border-color:#3a4a59; color:#fff}
  .btn:active{transform:translateY(1px)}
  .btn.on{background:rgba(127,178,201,.16); border-color:rgba(127,178,201,.5); color:#dceef7}
  .zoomval{font-size:12px; font-variant-numeric:tabular-nums; color:var(--dim); min-width:46px; text-align:center}
  .hint{font-size:11px; color:#6d7d8c; margin-left:auto; white-space:nowrap}
  .meta{padding:8px 22px; font-size:12px; color:var(--dim); border-bottom:1px solid var(--line); display:none; background:rgba(17,22,28,.55)}
  .meta.active{display:block}
  .meta b{color:#cfdbe6; font-weight:600}

  main{position:relative; flex:1; min-height:0; display:flex; padding:18px 22px 20px; gap:18px}
  .stage{
    position:relative; flex:1; min-width:0; border-radius:12px; overflow:hidden;
    background:
      linear-gradient(rgba(255,255,255,.02) 1px, transparent 1px) 0 0/28px 28px,
      linear-gradient(90deg, rgba(255,255,255,.02) 1px, transparent 1px) 0 0/28px 28px,
      radial-gradient(900px 500px at 50% 40%, #1a222c 0%, #0e1319 100%);
    border:1px solid #1f2831; cursor:grab; touch-action:none;
  }
  .stage.grabbing{cursor:grabbing}
  .panel{position:absolute; inset:0; opacity:0; pointer-events:none; transition:opacity .18s}
  .panel.active{opacity:1; pointer-events:auto}
  .panel svg{
    width:100%; height:100%; display:block;
    filter:drop-shadow(0 18px 40px rgba(0,0,0,.5));
    transform-origin:50% 50%;
  }
  .panel.hide-dims .tog-dims{display:none}
  .panel.hide-furn .tog-furniture{display:none}
  .panel.hide-labels .tog-labels{display:none}

  .side{
    width:210px; flex:0 0 210px; display:flex; flex-direction:column; gap:12px;
    overflow-y:auto; overflow-x:hidden; padding-right:2px;
  }
  .side::-webkit-scrollbar{width:6px}
  .side::-webkit-scrollbar-thumb{background:#2b3742; border-radius:3px}
  .card{background:#151c24; border:1px solid var(--line); border-radius:10px; padding:13px 14px}
  .card h2{margin:0 0 9px; font-size:10px; letter-spacing:1.7px; text-transform:uppercase; color:#7d8e9e; font-weight:700}
  .card p{margin:0; font-size:11.5px; line-height:1.55; color:#93a4b4}
  .row{display:flex; justify-content:space-between; font-size:12px; padding:4px 0; color:#9aabb9; border-bottom:1px dashed #222c36}
  .row:last-child{border-bottom:none}
  .row b{color:#dbe6ef; font-weight:600; font-variant-numeric:tabular-nums}
  .legend{display:flex; flex-direction:column; gap:7px}
  .lg{display:flex; align-items:center; gap:8px; font-size:11.5px; color:#9aabb9}
  .sw{width:16px; height:16px; border-radius:3px; border:1px solid rgba(255,255,255,.16); flex:0 0 16px}
  .dl{display:block; text-align:center; text-decoration:none; margin-top:2px}
  a.lg{color:#9db4c6; text-decoration:none; transition:color .15s}
  a.lg:hover{color:#fff; text-decoration:underline}
  footer{padding:8px 22px; font-size:10.5px; color:#5c6b79; border-top:1px solid var(--line); letter-spacing:.4px}
  @media (max-width:900px){ .side{display:none} }
  @media (max-width:760px){ .hint{display:none} main{padding:10px} }
</style>
</head>
<body>
<header>
  <div class="brand">
    <h1>Proposed Three-Storey Residence</h1>
    <span>Presentation Drawings &middot; Scan 1:100</span>
  </div>
  <div class="badge">G+2 &middot; 11.00 &times; 8.20 m</div>
</header>

<nav role="tablist">__TABS__</nav>

<div class="bar">
  <div class="group">
    <button class="btn" id="zout" title="Zoom out (&minus;)">&minus;</button>
    <span class="zoomval" id="zval">100%</span>
    <button class="btn" id="zin" title="Zoom in (+)">+</button>
    <button class="btn" id="zfit" title="Fit to screen (0)">Fit</button>
  </div>
  <div class="group">
    <button class="btn on" data-layer="dims" title="Toggle dimension lines">Dimensions</button>
    <button class="btn on" data-layer="furn" title="Toggle furniture">Furniture</button>
    <button class="btn on" data-layer="labels" title="Toggle room labels">Labels</button>
  </div>
  <div class="group">
    <a class="btn" id="dl" download>Download SVG</a>
  </div>
  <div class="hint">Drag to pan &middot; Wheel to zoom &middot; Double-click to zoom in</div>
</div>

__META__

<main>
  <div class="stage" id="stage">__PANELS__</div>
  <aside class="side">
    <div class="card">
      <h2>Sheet data</h2>
      <div class="row"><span>Scale</span><b>1 : 100</b></div>
      <div class="row"><span>Grid</span><b>3 bays</b></div>
      <div class="row"><span>Storeys</span><b>G + 2</b></div>
      <div class="row"><span>Footprint</span><b>90.2 m&sup2;</b></div>
      <div class="row"><span>Wall</span><b>H.C.B 200</b></div>
    </div>
    <div class="card">
      <h2>Floor finishes</h2>
      <div class="legend">
        <div class="lg"><span class="sw" style="background:linear-gradient(135deg,#e3c69b,#c39a6b)"></span>Timber plank</div>
        <div class="lg"><span class="sw" style="background:linear-gradient(135deg,#f6f1e7,#d9d0be)"></span>Porcelain tile</div>
        <div class="lg"><span class="sw" style="background:linear-gradient(135deg,#e9dcc4,#cdb995)"></span>Ceramic (kitchen)</div>
        <div class="lg"><span class="sw" style="background:linear-gradient(135deg,#dff0f4,#b3d1d9)"></span>Ceramic (wet area)</div>
        <div class="lg"><span class="sw" style="background:radial-gradient(circle at 30% 30%,#cfc6b4 0 1.5px,transparent 1.6px) 0 0/6px 6px,#ebe5d8"></span>Terrazzo / stone</div>
      </div>
    </div>
    <div class="card">
      <h2>Notes</h2>
      <p>Dimensions in centimetres. Walls 20 cm H.C.B unless noted. Roof: G-32 C.I.S. sheeting on 5&times;7.5 cm purlins over &Oslash;10 cm eucalyptus rafters.</p>
    </div>
    <div class="card">
      <h2>Source scans</h2>
      <div class="legend">
        <a class="lg" href="reference/scan-ground-floor.jpg" target="_blank">&#8599; Ground floor</a>
        <a class="lg" href="reference/scan-first-floor.jpg" target="_blank">&#8599; First floor</a>
        <a class="lg" href="reference/scan-second-floor.jpg" target="_blank">&#8599; Second floor</a>
        <a class="lg" href="reference/scan-front-elevation.jpg" target="_blank">&#8599; Front elevation</a>
      </div>
    </div>
  </aside>
</main>

<footer>Reconstructed from the photographed drawing set &middot; sheets A-101 to A-104 &middot; for presentation, not for construction</footer>

<script>
(function(){
  const stage = document.getElementById('stage');
  let scale = 1, tx = 0, ty = 0, active = 'ground';
  let key = null;

  function panel(){ return document.getElementById('panel-' + active); }
  function svgEl(){ const p = panel(); return p ? p.querySelector('svg') : null; }

  function apply(){
    const s = svgEl(); if(!s) return;
    s.style.transform = 'translate(' + tx + 'px,' + ty + 'px) scale(' + scale + ')';
    document.getElementById('zval').textContent = Math.round(scale * 100) + '%';
  }
  function fit(){ scale = 1; tx = 0; ty = 0; apply(); }

  function setTab(target){
    active = target;
    document.querySelectorAll('.tab').forEach(function(t){
      t.classList.toggle('active', t.dataset.target === target);
    });
    document.querySelectorAll('.panel').forEach(function(p){
      p.classList.toggle('active', p.dataset.key === target);
    });
    document.querySelectorAll('.meta').forEach(function(m){
      m.classList.toggle('active', m.id === 'meta-' + target);
    });
    const map = {ground:'ground-floor.svg', first:'first-floor.svg', second:'second-floor.svg', elev:'front-elevation.svg'};
    const dl = document.getElementById('dl');
    dl.href = 'svg/' + map[target];
    dl.setAttribute('download', map[target]);
    fit();
  }

  document.querySelectorAll('.tab').forEach(function(t){
    t.addEventListener('click', function(){ setTab(t.dataset.target); });
  });

  document.getElementById('zin').addEventListener('click', function(){
    scale = Math.min(6, scale * 1.25); apply();
  });
  document.getElementById('zout').addEventListener('click', function(){
    scale = Math.max(0.4, scale / 1.25); apply();
  });
  document.getElementById('zfit').addEventListener('click', fit);

  document.querySelectorAll('.btn[data-layer]').forEach(function(b){
    b.addEventListener('click', function(){
      const map = {dims:'hide-dims', furn:'hide-furn', labels:'hide-labels'};
      const cls = map[b.dataset.layer];
      const hidden = panel().classList.toggle(cls);
      b.classList.toggle('on', !hidden);
    });
  });

  // pan
  let down = false, sx = 0, sy = 0, ox = 0, oy = 0;
  stage.addEventListener('pointerdown', function(e){
    if(e.button !== 0) return;
    down = true; sx = e.clientX; sy = e.clientY; ox = tx; oy = ty;
    stage.classList.add('grabbing'); stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener('pointermove', function(e){
    if(!down) return;
    tx = ox + (e.clientX - sx); ty = oy + (e.clientY - sy);
    apply();
  });
  stage.addEventListener('pointerup', function(e){
    down = false; stage.classList.remove('grabbing');
    try{ stage.releasePointerCapture(e.pointerId); }catch(_){}
  });
  stage.addEventListener('pointercancel', function(){ down = false; stage.classList.remove('grabbing'); });

  // wheel zoom about the cursor
  stage.addEventListener('wheel', function(e){
    e.preventDefault();
    const r = stage.getBoundingClientRect();
    const cx = e.clientX - r.left - r.width / 2;
    const cy = e.clientY - r.top - r.height / 2;
    const factor = e.deltaY < 0 ? 1.12 : 1/1.12;
    const ns = Math.max(0.4, Math.min(6, scale * factor));
    const k = ns / scale;
    tx = cx - (cx - tx) * k;
    ty = cy - (cy - ty) * k;
    scale = ns; apply();
  }, {passive:false});

  stage.addEventListener('dblclick', function(){ scale = Math.min(6, scale * 1.6); apply(); });

  document.addEventListener('keydown', function(e){
    if(e.key === '+' || e.key === '='){ scale = Math.min(6, scale*1.2); apply(); }
    if(e.key === '-' || e.key === '_'){ scale = Math.max(0.4, scale/1.2); apply(); }
    if(e.key === '0'){ fit(); }
  });

  document.querySelectorAll('.panel svg').forEach(function(s){ s.style.transition = 'none'; });
  setTab('ground');
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    main()
