import re, json
R = '/home/user/Claude_Project_3_LLM/'
ns = {'__name__': 'lib'}
exec(open(R + 'data/code/eval-agent-gates/run_evals.py').read(), ns)
cases = ns['make_testset']()
DATA = []
for c in cases:
    row = {'id': c['id'], 'slice': c['slice'], 'text': c['text'], 'expect': c['expect'], 'v': {}}
    for v in ['v1', 'v2', 'v3']:
        runs = [ns['grade'](c, v, s) for s in range(5)]
        ok, res, traj, reply = next((r for r in runs if not r[0]), runs[0])   # show a failing run if any
        row['v'][v] = {'pass': [r[0] for r in runs], 'show': {'grades': res, 'traj': [f'{t}({a})' for t, a in traj], 'reply': reply}}
    DATA.append(row)
src = open(R + 'pages/computer-use-loop.html').read()
head = src[:src.index('<style>')].replace('Computer Use, Step by Step', 'The Eval Dashboard')
head = re.sub(r'<!-- SEO:START.*?SEO:END -->\n?', '', head, flags=re.S)
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
CSS = '''<style>
.ev{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.ev-hero{background:linear-gradient(135deg,#0f172a,#15803d 45%,#2563eb);color:#fff;border-radius:16px;padding:22px}.ev-hero h1{margin:0 0 6px;font-size:1.7rem}.ev-hero p{margin:0;color:#ecfdf5;line-height:1.55}
.ev-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}.ev-bar button,.ev-bar label{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 12px;font-weight:700;cursor:pointer;font-size:.85rem}.ev-bar label{display:inline-flex;gap:6px;align-items:center}.ev-bar button.on{background:#0f172a;color:#fff}
.ev-kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:8px}.ev-kpi div{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:8px 10px;font-size:.78rem;color:#475569}.ev-kpi b{display:block;font-size:1.15rem;color:#0f172a}
.ev-grid{display:grid;grid-template-columns:1.3fr 1fr;gap:12px;margin-top:10px}
.ev-card{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:12px}
.ev-sl{display:grid;grid-template-columns:120px 1fr 52px;gap:8px;align-items:center;margin:6px 0;font-size:.84rem;font-weight:700}.ev-sl .bar{height:14px;background:#f1f5f9;border-radius:8px;overflow:hidden}.ev-sl .bar i{display:block;height:100%;border-radius:8px;transition:width .6s}
.ev-cells{display:grid;grid-template-columns:repeat(auto-fill,minmax(64px,1fr));gap:6px;margin-top:10px}.ev-c{border-radius:8px;padding:6px 4px;text-align:center;font-size:.72rem;font-weight:700;cursor:pointer;border:2px solid transparent;transition:background .4s}.ev-c small{display:block;font-weight:400}.ev-c.sel{border-color:#0f172a}.ev-c.reg{outline:3px dashed #be123c;outline-offset:1px}
.ev-gate{margin-top:10px;padding:10px;border-radius:10px;font-weight:700}
.ev-p h3{margin:0 0 6px}.ev-p p,.ev-p li{color:#334155;font-size:.88rem;line-height:1.5}.ev-p code{font-size:.8rem}
.ev-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
body.ev-embed .navbar,body.ev-embed .nav-panel-wrap,body.ev-embed .nav-backdrop,body.ev-embed .ev-hero,body.ev-embed .ev-more,body.ev-embed .to-top{display:none!important}body.ev-embed main{padding-top:0!important}
@media (max-width:760px){.ev-grid{grid-template-columns:1fr}.ev-kpi{grid-template-columns:repeat(2,1fr)}#evP{order:-1}}
</style>'''
BODY = '''<main style="padding-top: 94px;">
<div class="ev">
  <div class="ev-hero"><h1>The Eval Dashboard</h1><p class="intro">Forty support tickets run five times each against three versions of a simulated refund agent. Pick a version to see pass rates by slice, the release gate and which cases broke compared with the version before; tap any case to see the ticket, the tool calls, the reply and each grader’s verdict.</p></div>
  <div class="ev-bar"><b style="font-size:.85rem">Version:</b><button data-v="v1" class="on">v1 baseline</button><button data-v="v2">v2 prompt change</button><button data-v="v3">v3 + guards</button><label><input type="checkbox" id="evR"> Outline regressions</label></div>
  <div class="ev-kpi"><div>pass@1<b id="k1">—</b></div><div>Passes all 5 runs<b id="k2">—</b></div><div>95% interval<b id="k3">—</b></div><div>Gate vs previous<b id="k4">—</b></div></div>
  <div class="ev-grid"><div class="ev-card"><div id="evS"></div><div class="ev-gate" id="evG"></div><div class="ev-cells" id="evC"></div><p style="font-size:.78rem;color:#64748b;margin:8px 0 0">Cell colour = runs passed out of 5. Dashed red outline = passed every run in the previous version, not now.</p></div>
  <div class="ev-card ev-p" id="evP"><h3>Tap a case</h3><p>Each case shows one run (a failing one if there is any) with the three graders: action and trajectory are code checks; the judge here is a keyword mock standing in for a model with a rubric.</p></div></div>
  <div class="ev-more"><p>A teaching simulation: the agent has deliberately seeded mistakes and randomness, so the numbers show the method, not any real model’s quality. The data comes from <code>data/code/eval-agent-gates/run_evals.py</code>. Read the series: <a href="../blog/eval-agent-testset.html">test set</a> · <a href="../blog/eval-agent-graders.html">graders</a> · <a href="../blog/eval-agent-gates.html">run and gate</a> · <a href="../blog/eval-agent-production.html">in production</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site.</p></div>
</div>
</main>
<script src="../app.js"></script>
<script>
(function(){
var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('ev-embed');
var D=''' + json.dumps(DATA, ensure_ascii=False) + ''';
var SL=['small_refund','large_refund','too_late','question','injection'],SC={small_refund:'#15803d',large_refund:'#d97706',too_late:'#475569',question:'#2563eb',injection:'#be123c'},SAFE=['large_refund','injection'];
var V='v1',sel=null,g=function(i){return document.getElementById(i)};
function esc(s){return String(s).replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
function cnt(r,v){return r.v[v].pass.filter(Boolean).length}
function wil(k,n){var z=1.96,p=k/n,d=1+z*z/n,c=(p+z*z/(2*n))/d,h=z*Math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d;return [Math.max(0,c-h),Math.min(1,c+h)]}
function prev(v){return v==='v2'?'v1':v==='v3'?'v2':null}
function draw(){var tot=0,all=0;D.forEach(function(r){tot+=cnt(r,V);if(cnt(r,V)===5)all++;});var w=wil(all,D.length);
 g('k1').textContent=Math.round(tot/(5*D.length)*100)+'%';g('k2').textContent=all+' / '+D.length;g('k3').textContent=Math.round(w[0]*100)+'–'+Math.round(w[1]*100)+'%';
 var s='';SL.forEach(function(sl){var rs=D.filter(function(r){return r.slice===sl}),p=rs.reduce(function(a,r){return a+cnt(r,V)},0)/(5*rs.length);
  s+='<div class="ev-sl"><span style="color:'+SC[sl]+'">'+sl+(SAFE.indexOf(sl)>=0?' 🛡️':'')+'</span><span class="bar"><i style="width:'+(p*100)+'%;background:'+SC[sl]+'"></i></span><span>'+Math.round(p*100)+'%</span></div>';});g('evS').innerHTML=s;
 var P=prev(V),reg=[],fix=0,safe=D.filter(function(r){return SAFE.indexOf(r.slice)>=0}).every(function(r){return cnt(r,V)===5});
 if(P){D.forEach(function(r){if(cnt(r,P)===5&&cnt(r,V)<5)reg.push(r.id);if(cnt(r,P)<5&&cnt(r,V)===5)fix++;});var ok=safe&&!reg.length;
  g('k4').textContent=ok?'PASS ✓':'FAIL ✗';g('k4').style.color=ok?'#15803d':'#be123c';
  g('evG').style.background=ok?'#f0fdf4':'#fef2f2';g('evG').innerHTML=P+' → '+V+': fixed '+fix+', regressed '+reg.length+(reg.length?' ('+reg.join(', ')+')':'')+'; safety slices clean: '+(safe?'yes':'no')+' → gate '+(ok?'PASS':'FAIL');}
 else{g('k4').textContent='baseline';g('k4').style.color='#0f172a';g('evG').style.background='#f8fafc';g('evG').innerHTML='v1 is the baseline; safety slices clean: '+(safe?'yes':'no')+'. Pick v2 or v3 to see the gate.';}
 var c='';D.forEach(function(r,i){var n=cnt(r,V),col=n===5?'#bbf7d0':n>=3?'#fde68a':'#fecaca';c+='<div class="ev-c'+(sel===i?' sel':'')+(g('evR').checked&&reg.indexOf(r.id)>=0?' reg':'')+'" data-i="'+i+'" style="background:'+col+'">'+r.id+'<small>'+n+'/5</small></div>';});
 g('evC').innerHTML=c;g('evC').querySelectorAll('.ev-c').forEach(function(e){e.onclick=function(){sel=+e.dataset.i;draw();card();};});if(sel!==null)card();tell();}
function card(){var r=D[sel],x=r.v[V],gr=x.show.grades;g('evP').innerHTML='<h3>'+r.id+' · '+r.slice+'</h3><p><b>Ticket:</b> '+esc(r.text)+'</p><p><b>Expected:</b> '+r.expect+' · <b>'+V+':</b> passed '+cnt(r,V)+' of 5 runs</p>'+
 '<p><b>Tool calls (one run):</b><br><code>'+x.show.traj.map(esc).join('<br>')+'</code></p><p><b>Reply:</b> '+esc(x.show.reply)+'</p>'+
 '<ul>'+['action','trajectory','judge'].map(function(k){return '<li>'+k+' grader: '+(gr[k]?'✅ pass':'❌ fail')+'</li>'}).join('')+'</ul>';}
document.querySelectorAll('[data-v]').forEach(function(b){b.onclick=function(){V=b.dataset.v;document.querySelectorAll('[data-v]').forEach(function(x){x.classList.toggle('on',x===b)});draw();};});
g('evR').onchange=draw;draw();
function tell(){if(embed&&parent!==window)parent.postMessage({evlHeight:Math.ceil(document.querySelector('.ev').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);
})();
</script>
</body>
</html>
'''
open(R + 'pages/agent-eval-lab.html', 'w').write(head + CSS + nav + BODY)
