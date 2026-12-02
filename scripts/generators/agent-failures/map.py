import re, json
R = '/home/user/Claude_Project_3_LLM/'
src = open(R + 'pages/computer-use-loop.html').read()
head = src[:src.index('<style>')].replace('Computer Use, Step by Step', 'The Agent Incident Timeline')
head = re.sub(r'<!-- SEO:START.*?SEO:END -->\n?', '', head, flags=re.S)
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
D = json.load(open(R + 'data/agent-incidents.json'))['items']
CSS = '''<style>
.ai{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.ai-hero{background:linear-gradient(135deg,#0f172a,#7f1d1d 45%,#d97706);color:#fff;border-radius:16px;padding:22px}.ai-hero h1{margin:0 0 6px;font-size:1.7rem}.ai-hero p{margin:0;color:#fff7ed;line-height:1.55}
.ai-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}.ai-bar button{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 12px;font-weight:700;cursor:pointer;font-size:.85rem}.ai-bar button.on{background:#0f172a;color:#fff}
.ai-grid{display:grid;grid-template-columns:1.4fr 1fr;gap:12px}
.ai-card{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:12px}
.ai-row{display:grid;grid-template-columns:70px 16px 1fr;gap:10px;align-items:center;padding:8px 6px;border-radius:10px;cursor:pointer;border-left:3px solid transparent;opacity:0;animation:aiin .45s ease forwards}
.ai-row:hover,.ai-row.sel{background:#f8fafc;border-left-color:#0f172a}.ai-row .d{font-weight:700;color:#475569;font-size:.82rem}.ai-row .dot{width:14px;height:14px;border-radius:50%}.ai-row .t{font-weight:700;font-size:.9rem;color:#0f172a}.ai-row .s{font-size:.76rem;color:#64748b}
.ai-row.off{display:none}.ai-done .ai-row{animation:none;opacity:1}
@keyframes aiin{from{opacity:0;transform:translateX(-8px)}to{opacity:1;transform:none}}
@media (prefers-reduced-motion:reduce){.ai-row{animation:none;opacity:1}}
.ai-p h3{margin:0 0 6px}.ai-p p{margin:6px 0;color:#334155;font-size:.9rem;line-height:1.55}.ai-p .tag{display:inline-block;background:#f1f5f9;border-radius:999px;padding:2px 9px;font-size:.78rem;font-weight:700;margin:0 4px 4px 0}
.ai-kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-bottom:10px}.ai-kpi div{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:8px 10px;font-size:.78rem;color:#475569}.ai-kpi b{display:block;font-size:1.2rem;color:#0f172a}
.ai-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
body.ai-embed .navbar,body.ai-embed .nav-panel-wrap,body.ai-embed .nav-backdrop,body.ai-embed .ai-hero,body.ai-embed .ai-more,body.ai-embed .to-top{display:none!important}body.ai-embed main{padding-top:0!important}
@media (max-width:760px){.ai-grid{grid-template-columns:1fr}.ai-kpi{grid-template-columns:repeat(2,1fr)}#aiP{order:-1}#aiList{max-height:520px;overflow:auto}.ai-row{grid-template-columns:54px 12px 1fr;gap:8px}.ai-row .dot{width:11px;height:11px}}
</style>'''
BODY = '''<main style="padding-top: 94px;">
<div class="ai">
  <div class="ai-hero"><h1>The Agent Incident Timeline</h1><p class="intro">Seventeen public incidents where AI chatbots and agents gave costly wrong answers, were hijacked by hidden instructions, deleted things they should not have, or reached and leaked data beyond their task, 2023 to 2026. Filter by type or by the stack layer where the fix belongs, and tap an incident for what happened, the root cause, the fix and the source.</p></div>
  <div class="ai-bar"><b style="font-size:.85rem">Type:</b><button data-t="all" class="on">All</button><button data-t="answer">🗣️ Wrong answer</button><button data-t="inject">🪤 Injection</button><button data-t="destroy">🧨 Destructive</button><button data-t="supply">📦 Supply chain</button><button data-t="overreach">🔓 Overreach / leak</button></div>
  <div class="ai-bar"><b style="font-size:.85rem">Fix at layer:</b><button data-l="all" class="on">All</button><button data-l="L4 context">L4 context</button><button data-l="L5 tools">L5 tools</button><button data-l="L6 policy">L6 policy</button><button data-l="L7 execution">L7 execution</button><button data-l="L8 model">L8 model</button><label style="font-size:.85rem;font-weight:700;display:inline-flex;gap:6px;align-items:center"><input type="checkbox" id="aiV"> Hide user reports ⚠️</label></div>
  <div class="ai-kpi"><div>Incidents shown<b id="kN">—</b></div><div>High severity<b id="kH">—</b></div><div>Proofs of concept<b id="kP">—</b></div><div>Primary source<b id="kS">—</b></div></div>
  <div class="ai-grid"><div class="ai-card" id="aiList"></div><div class="ai-card ai-p" id="aiP"><h3>Tap an incident</h3><p>Severity (1–3) and the layer where the fix belongs are our reading. ⚠️ marks user reports that were not independently verified.</p></div></div>
  <div class="ai-more"><p>Data: <code>data/agent-incidents.json</code>, collected 29 Nov 2026 and updated 2 Dec 2026 from court reports, company bulletins, researchers’ posts and press. Not a complete list; see the AI Incident Database for more. Read the series: <a href="../blog/agent-failures-wrong-answers.html">wrong answers</a> · <a href="../blog/agent-failures-injection.html">prompt injection</a> · <a href="../blog/agent-failures-destructive.html">destructive actions</a> · <a href="../blog/agent-failures-playbook.html">playbook</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site; several incidents involve Claude Code and are included on the same terms. Others involve products from OpenAI, Microsoft, Amazon, Google, Meta and others (Amazon and Google are Anthropic investors).</p></div>
</div>
</main>
<script src="../app.js"></script>
<script>
(function(){
var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('ai-embed');
var D=''' + json.dumps(D, ensure_ascii=False) + ''';
var TC={answer:'#d97706',inject:'#7c3aed',destroy:'#be123c',supply:'#0f172a',overreach:'#0369a1'},TN={answer:'Wrong answer',inject:'Prompt injection',destroy:'Destructive action',supply:'Supply chain',overreach:'Overreach or data leak'};
var drawn=0,T='all',L='all',g=function(i){return document.getElementById(i)},sel=-1;
function esc(s){return String(s).replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
function draw(){var h='',n=0,hi=0,poc=0,pri=0;D.forEach(function(d,i){var on=(T==='all'||d.type===T)&&(L==='all'||d.layer===L)&&!(g('aiV').checked&&d.who.indexOf('⚠️')>=0);
 if(on){n++;if(d.severity===3)hi++;if(/proof of concept/i.test(d.cost+d.who))poc++;if(!d.sec)pri++;}
 h+='<div class="ai-row'+(on?'':' off')+(i===sel?' sel':'')+'" data-i="'+i+'" style="animation-delay:'+(i*.05)+'s"><span class="d">'+d.date+'</span><span class="dot" style="background:'+TC[d.type]+'"></span><span><span class="t">'+esc(d.title)+'</span><br><span class="s">'+esc(d.who)+' · '+d.layer+' · severity '+d.severity+'</span></span></div>';});
 g('aiList').innerHTML=h;if(drawn)g('aiList').classList.add('ai-done');drawn=1;g('kN').textContent=n+' of '+D.length;g('kH').textContent=hi;g('kP').textContent=poc;g('kS').textContent=pri;
 g('aiList').querySelectorAll('.ai-row').forEach(function(r){r.onclick=function(){sel=+r.dataset.i;draw();card(D[sel]);};});tell();}
function card(d){g('aiP').innerHTML='<h3>'+esc(d.title)+'</h3><span class="tag" style="color:'+TC[d.type]+'">'+TN[d.type]+'</span><span class="tag">'+d.date+'</span><span class="tag">fix at '+d.layer+'</span><span class="tag">severity '+d.severity+'</span>'+
 '<p><b>Who:</b> '+esc(d.who)+'</p><p><b>What happened:</b> '+esc(d.what)+'</p><p><b>Root cause:</b> '+esc(d.cause)+'</p><p><b>Fix:</b> '+esc(d.fix)+'</p><p><b>Cost:</b> '+esc(d.cost)+'</p>'+
 '<p><a target="_blank" rel="noopener" hr'+'ef="'+d.src+'">Main source'+(d.sec?' (press or secondary ⚠️)':' (primary)')+' →</a> · <a hr'+'ef="../blog/'+['','agent-failures-wrong-answers','agent-failures-injection','agent-failures-destructive','agent-failures-playbook'][d.part]+'.html">Read the case →</a></p>';tell();}
document.querySelectorAll('[data-t]').forEach(function(b){b.onclick=function(){T=b.dataset.t;document.querySelectorAll('[data-t]').forEach(function(x){x.classList.toggle('on',x===b)});draw();};});
document.querySelectorAll('[data-l]').forEach(function(b){b.onclick=function(){L=b.dataset.l;document.querySelectorAll('[data-l]').forEach(function(x){x.classList.toggle('on',x===b)});draw();};});
g('aiV').onchange=draw;draw();
function tell(){if(embed&&parent!==window)parent.postMessage({inHeight:Math.ceil(document.querySelector('.ai').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);
})();
</script>
</body>
</html>
'''
open(R + 'pages/agent-incidents.html', 'w').write(head + CSS + nav + BODY)
