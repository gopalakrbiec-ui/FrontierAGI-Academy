import re, json
R = '/home/user/Claude_Project_3_LLM/'
src = open(R + 'pages/computer-use-loop.html').read()
head = src[:src.index('<style>')].replace('Computer Use, Step by Step', 'Who Makes Money From Agents')
head = re.sub(r'<!-- SEO:START.*?SEO:END -->\n?', '', head, flags=re.S)
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
D = json.load(open(R + 'data/agent-companies.json'))['items']
CSS = '''<style>
.ac{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.ac-hero{background:linear-gradient(135deg,#0f172a,#b45309 45%,#be123c);color:#fff;border-radius:16px;padding:22px}.ac-hero h1{margin:0 0 6px;font-size:1.7rem}.ac-hero p{margin:0;color:#fff7ed;line-height:1.55}
.ac-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}.ac-bar button{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 12px;font-weight:700;cursor:pointer;font-size:.85rem}.ac-bar button.on{background:#0f172a;color:#fff}
.ac-grid{display:grid;grid-template-columns:2fr 1fr;gap:12px}
.ac-card{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:12px}
#acSvg{display:block;width:100%;height:auto;font-family:Arial,Helvetica,sans-serif}
#acSvg .b{cursor:pointer;transition:opacity .3s}#acSvg .b:hover circle{stroke:#0f172a;stroke-width:3}
.ac-p h3{margin:0 0 6px}.ac-p p{margin:6px 0;color:#334155;font-size:.9rem;line-height:1.55}.ac-p .tag{display:inline-block;background:#f1f5f9;border-radius:999px;padding:2px 9px;font-size:.78rem;font-weight:700;margin:0 4px 4px 0}
.ac-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
@keyframes acp{0%,100%{opacity:.25}50%{opacity:.6}}.pulse{animation:acp 2.6s ease-in-out infinite}
@media (prefers-reduced-motion:reduce){.pulse{animation:none}}
body.ac-embed .navbar,body.ac-embed .nav-panel-wrap,body.ac-embed .nav-backdrop,body.ac-embed .ac-hero,body.ac-embed .ac-more,body.ac-embed .to-top{display:none!important}body.ac-embed main{padding-top:0!important}
@media (max-width:760px){.ac-grid{grid-template-columns:1fr}}
</style>'''
BODY = '''<main style="padding-top: 94px;">
<div class="ac">
  <div class="ac-hero"><h1>Who Makes Money From Agents</h1><p class="intro">Nine vertical agent companies in support, legal, code and healthcare, placed by how much of the work their product does on its own. Size the bubbles by reported annualised revenue or valuation, filter by how they charge, and tap a company for its figures and sources. Every figure is as reported by press or trackers, not audited.</p></div>
  <div class="ac-bar"><b style="font-size:.85rem">Size by:</b><button data-s="arr" class="on">Reported revenue (ARR)</button><button data-s="val">Reported valuation</button>
  <b style="font-size:.85rem">Pricing:</b><button data-p="all" class="on">All</button><button data-p="seat">Per seat</button><button data-p="usage">Per use</button><button data-p="outcome">Per outcome</button><button data-p="free">Free</button></div>
  <div class="ac-grid"><div class="ac-card"><svg id="acSvg" viewBox="0 0 760 520" role="img" aria-label="Bubble chart of vertical agent companies"></svg></div>
  <div class="ac-card ac-p" id="acP"><h3>Tap a company</h3><p>Bubbles are placed by vertical (columns) and autonomy (rows, our reading). Dashed rings mean no figure was found for the chosen measure.</p></div></div>
  <div class="ac-more"><p>Data: <code>data/agent-companies.json</code>, figures found by search on 29 Nov 2026, Cognition updated 14 Dec 2026; ⚠️ = press or tracker estimate. Autonomy levels and the pricing label for Legora are our reading. Read the series: <a href="../blog/vertical-agents-map.html">Part 1</a> · <a href="../blog/vertical-agents-support.html">support agents</a> · <a href="../blog/vertical-agents-legal-code.html">legal and code</a> · <a href="../blog/vertical-agents-business.html">the business</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site. Several of these companies buy models from Anthropic, OpenAI and Google (an Anthropic investor); Claude Code competes with Cursor and Cognition.</p></div>
</div>
</main>
<script src="../app.js"></script>
<script>
(function(){
var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('ac-embed');
var D=''' + json.dumps(D, ensure_ascii=False) + ''';
var V=['Support','Legal','Code','Healthcare'],VC={Support:'#be123c',Legal:'#1d4ed8',Code:'#7c3aed',Healthcare:'#0d9488'},AL={1:'Answers / copilot',2:'Agent + human review',3:'Sold on outcomes'},PL={seat:'Per seat',usage:'Per use',outcome:'Per outcome',free:'Free'};
var S='arr',P='all',sel=null,g=function(i){return document.getElementById(i)};
function draw(){var s='';V.forEach(function(v,i){var x=70+i*170;s+='<rect x="'+(x+5)+'" y="40" width="160" height="440" rx="12" fill="'+VC[v]+'" opacity=".06"/><text x="'+(x+85)+'" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="'+VC[v]+'">'+v+'</text>';});
 [3,2,1].forEach(function(a,j){var y=110+j*150;s+='<text x="66" y="'+(y+4)+'" text-anchor="end" font-size="11" fill="#64748b" transform="rotate(-90 52 '+y+')">'+AL[a]+'</text><line x1="72" y1="'+(y+75)+'" x2="750" y2="'+(y+75)+'" stroke="#e2e8f0" stroke-dasharray="4 4"/>';});
 var mx=S==='arr'?4:60,cnt={};
 D.forEach(function(c,k){var col=V.indexOf(c[1]),key=c[1]+c[2];cnt[key]=(cnt[key]||0)+1;var n=cnt[key],same=D.filter(function(d){return d[1]===c[1]&&d[2]===c[2]}).length;
  var x=70+col*170+85+(same>1?(n-1.5)*70:0),y=110+(3-c[2])*150,v=S==='arr'?c[5]:c[3],r=v?Math.max(10,Math.sqrt(v/mx)*60):18,on=P==='all'||c[7]===P;
  s+='<g class="b" data-k="'+k+'" style="opacity:'+(on?1:.15)+'">'+(v&&on?'<circle class="pulse" cx="'+x+'" cy="'+y+'" r="'+(r+6)+'" fill="'+VC[c[1]]+'"/>':'')+'<circle cx="'+x+'" cy="'+y+'" r="'+r+'" fill="'+(v?VC[c[1]]:'#fff')+'" stroke="'+VC[c[1]]+'" stroke-width="2"'+(v?'':' stroke-dasharray="4 3"')+(sel===k?' style="stroke:#0f172a;stroke-width:4"':'')+'/>'+
  '<text x="'+x+'" y="'+(y+r+16)+'" text-anchor="middle" font-size="12" font-weight="700" fill="#0f172a">'+c[0].replace(/ \\(.*\\)/,'')+'</text><text x="'+x+'" y="'+(y+r+30)+'" text-anchor="middle" font-size="11" fill="#475569">'+(v?'$'+v+'B'+(S==='arr'?' ARR':''):'no figure')+'</text></g>';});
 g('acSvg').innerHTML=s;
 g('acSvg').querySelectorAll('.b').forEach(function(b){b.onclick=function(){sel=+b.dataset.k;draw();card(D[sel]);};});}
function card(c){g('acP').innerHTML='<h3>'+c[0]+'</h3><span class="tag" style="color:'+VC[c[1]]+'">'+c[1]+'</span><span class="tag">'+AL[c[2]]+'</span><span class="tag">'+PL[c[7]]+'</span>'+
 '<p><b>Valuation:</b> '+(c[3]?'$'+c[3]+'B ('+c[4]+') ⚠️':'not found')+'<br><b>Annualised revenue:</b> '+(c[5]?'$'+c[5]+'B ('+c[6]+') ⚠️':'not found')+'</p><p>'+c[9]+'</p><p><a target="_blank" rel="noopener" hr'+'ef="'+c[8]+'">Main source →</a></p>';tell();}
document.querySelectorAll('[data-s]').forEach(function(b){b.onclick=function(){S=b.dataset.s;document.querySelectorAll('[data-s]').forEach(function(x){x.classList.toggle('on',x===b)});draw();};});
document.querySelectorAll('[data-p]').forEach(function(b){b.onclick=function(){P=b.dataset.p;document.querySelectorAll('[data-p]').forEach(function(x){x.classList.toggle('on',x===b)});draw();};});
draw();
function tell(){if(embed&&parent!==window)parent.postMessage({acHeight:Math.ceil(document.querySelector('.ac').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);document.addEventListener('click',function(){setTimeout(tell,60);});
})();
</script>
</body>
</html>
'''
open(R + 'pages/agent-companies.html', 'w').write(head + CSS + nav + BODY)
