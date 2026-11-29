import re, json
R = '/home/user/Claude_Project_3_LLM/'
D = json.load(open(R + 'data/enterprise-agents.json'))
src = open(R + 'pages/computer-use-loop.html').read()
head = src[:src.index('<style>')].replace('Computer Use, Step by Step', 'The Agent Opportunity Map')
head = re.sub(r'<!-- SEO:START.*?SEO:END -->\n?', '', head, flags=re.S)
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
WFD = {"cs": ["Understand request", "Look up records", "Answer or act within limits", "Escalate", "Quality review"],
       "bo": ["Read document", "Match to records", "Resolve exceptions", "Approve (person above limits)", "Post with audit trail"],
       "it": ["Triage ticket", "Fix common requests", "Diagnose with engineer", "Change systems (approval)", "Update knowledge"],
       "sm": ["Research accounts", "Draft content and outreach", "Qualify leads", "Person handles deals", "Report"],
       "hr": ["Answer policy questions", "Draft job posts", "Screen and rank (person checks)", "Schedule", "Decisions stay human"],
       "lc": ["Collect documents", "Screen and check", "Draft memo", "Accountable person decides", "Monitor"],
       "ops": ["Read supplier/customer messages", "Find order or shipment", "Propose fix for exception", "Person approves", "Update systems"],
       "ra": ["Find sources", "Extract and compare", "Draft analysis", "Expert reviews", "Publish"]}
CSS = '''<style>
.om{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.om-hero{background:linear-gradient(135deg,#0f172a,#1d4ed8 45%,#b45309);color:#fff;border-radius:16px;padding:22px}.om-hero h1{margin:0 0 6px;font-size:1.7rem}.om-hero p{margin:0;color:#eff6ff;line-height:1.55}
.om-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}.om-bar button{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 12px;font-weight:700;cursor:pointer;font-size:.85rem}.om-bar button.on{background:#0f172a;color:#fff}
.om-grid{display:grid;grid-template-columns:1.6fr 1fr;gap:12px}
.om-card{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:12px;overflow-x:auto}
.om-t{border-collapse:separate;border-spacing:3px;width:100%;min-width:520px;table-layout:fixed}.om-t th.r{width:150px}.om-t th{font-size:.74rem;color:#334155;font-weight:700;text-align:center;padding:2px}.om-t th.r{text-align:left;font-size:.8rem;white-space:normal;line-height:1.2}
.om-t td{height:34px;border-radius:7px;text-align:center;font-weight:800;font-size:.85rem;cursor:pointer;transition:background .4s,transform .2s}.om-t td:hover{transform:scale(1.07)}.om-t td.sel{outline:3px solid #0f172a}
.om-p h3{margin:0 0 6px}.om-p p{margin:6px 0;color:#334155;font-size:.88rem;line-height:1.55}.om-steps{display:flex;flex-direction:column;gap:4px;margin:8px 0}.om-steps span{background:#f1f5f9;border-radius:8px;padding:4px 8px;font-size:.82rem}
.om-leg{display:flex;gap:10px;flex-wrap:wrap;font-size:.78rem;color:#475569;margin-top:8px}.om-leg i{display:inline-block;width:14px;height:14px;border-radius:4px;vertical-align:-2px;margin-right:4px}
.om-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
body.om-embed .navbar,body.om-embed .nav-panel-wrap,body.om-embed .nav-backdrop,body.om-embed .om-hero,body.om-embed .om-more,body.om-embed .to-top{display:none!important}body.om-embed main{padding-top:0!important}
@media (max-width:760px){.om-grid{grid-template-columns:1fr}#omP{order:-1}}
</style>'''
BODY = '''<main style="padding-top: 94px;">
<div class="om">
  <div class="om-hero"><h1>The Agent Opportunity Map</h1><p class="intro">Ten industries by eight workflows. Colour the grid by how much of the work agents can do today, by how crowded the vendor market is, or by where the next products could be (ready but not yet crowded). Tap a cell for the workflow’s steps and notes with sources. Scores are our reading, built from four tests: repetitive, digital, checkable, bounded error.</p></div>
  <div class="om-bar"><b style="font-size:.85rem">Colour by:</b><button data-v="ready" class="on">Agents can do it today</button><button data-v="crowd">Vendor crowding</button><button data-v="opp">Next-product opportunity</button></div>
  <div class="om-grid"><div class="om-card"><table class="om-t" id="omT"></table><div class="om-leg" id="omL"></div></div>
  <div class="om-card om-p" id="omP"><h3>Tap a cell</h3><p>Rows are industries, columns are workflows. Opportunity = readiness × (3 − crowding): work agents can do that few vendors serve well yet.</p></div></div>
  <div class="om-more"><p>Data: <code>data/enterprise-agents.json</code> (our reading, 29 Nov 2026). Notes cite sources where marked; company figures are their own claims. Read the series: <a href="../blog/ent-agents-map.html">which work</a> · <a href="../blog/ent-agents-workflows.html">workflows</a> · <a href="../blog/ent-agents-industries.html">industries</a> · <a href="../blog/ent-agents-jobs.html">jobs</a> · <a href="../blog/ent-agents-bets.html">bets</a> · <a href="../blog/ent-agents-consulting.html">consulting</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site; Anthropic sells to enterprises.</p></div>
</div>
</main>
<script src="../app.js"></script>
<script>
(function(){
var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('om-embed');
var D=''' + json.dumps(D, ensure_ascii=False) + ''',WFD=''' + json.dumps(WFD, ensure_ascii=False) + ''';
var V='ready',sel=null,g=function(i){return document.getElementById(i)},C={};D.cells.forEach(function(c){C[c.ind+'|'+c.wf]=c});
var RL=['little','some','much','most'],CL=['open','some vendors','busy','crowded'];
function val(c){return V==='ready'?c.ready:V==='crowd'?c.crowd:c.ready*(3-c.crowd)}
function col(v){if(V==='opp'){return ['#f1f5f9','#e9d5ff','#c084fc','#a855f7','#9333ea','#7e22ce','#6b21a8','#581c87','#3b0764','#2e1065'][Math.min(9,v)]}
 if(V==='crowd')return ['#f0fdf4','#fef3c7','#fdba74','#ef4444'][v];return ['#f1f5f9','#fde68a','#86efac','#15803d'][v]}
function draw(){var SH=['Service','Finance','IT','Sales','HR','Legal','Ops','Research'];var h='<tr><th></th>'+D.workflows.map(function(w,i){return '<th title="'+w[1]+'">'+SH[i]+'</th>'}).join('')+'</tr>';
 D.industries.forEach(function(r){h+='<tr><th class="r">'+r[1]+'</th>'+D.workflows.map(function(w){var c=C[r[0]+'|'+w[0]],v=val(c),k=r[0]+'|'+w[0];
  return '<td data-k="'+k+'" class="'+(sel===k?'sel':'')+'" style="background:'+col(v)+';color:'+((V==='ready'&&v===3)||(V==='crowd'&&v===3)||(V==='opp'&&v>=4)?'#fff':'#0f172a')+'">'+v+(c.note?' •':'')+'</td>'}).join('')+'</tr>'});
 g('omT').innerHTML=h;g('omT').querySelectorAll('td').forEach(function(t){t.onclick=function(){sel=t.dataset.k;draw();card()}});
 g('omL').innerHTML=(V==='ready'?RL.map(function(x,i){return '<span><i style="background:'+col(i)+'"></i>'+i+' '+x+'</span>'}):V==='crowd'?CL.map(function(x,i){return '<span><i style="background:'+col(i)+'"></i>'+i+' '+x+'</span>'}):['<span><i style="background:'+col(0)+'"></i>0 none</span>','<span><i style="background:'+col(3)+'"></i>3</span>','<span><i style="background:'+col(6)+'"></i>6</span>','<span><i style="background:'+col(9)+'"></i>9 best</span>']).join('')+'<span>• = note with source</span>';tell();}
function card(){var p=sel.split('|'),c=C[sel],ind=D.industries.find(function(x){return x[0]===p[0]})[1],wf=D.workflows.find(function(x){return x[0]===p[1]})[1];
 g('omP').innerHTML='<h3>'+ind+' · '+wf+'</h3><p><b>Agents can do today:</b> '+c.ready+'/3 ('+RL[c.ready]+') · <b>Vendor crowding:</b> '+c.crowd+'/3 ('+CL[c.crowd]+') · <b>Opportunity:</b> '+(c.ready*(3-c.crowd))+'/9</p>'+
 '<div class="om-steps">'+WFD[p[1]].map(function(s,i){return '<span>'+(i+1)+'. '+s+'</span>'}).join('')+'</div>'+(c.note?'<p>'+c.note+'</p>':'<p style="color:#64748b">No specific note for this cell; scores follow the workflow and industry patterns in Parts 1–3.</p>');tell();}
document.querySelectorAll('[data-v]').forEach(function(b){b.onclick=function(){V=b.dataset.v;document.querySelectorAll('[data-v]').forEach(function(x){x.classList.toggle('on',x===b)});draw();};});
draw();
function tell(){if(embed&&parent!==window)parent.postMessage({omHeight:Math.ceil(document.querySelector('.om').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);
})();
</script>
</body>
</html>
'''
open(R + 'pages/agent-opportunity-map.html', 'w').write(head + CSS + nav + BODY)
