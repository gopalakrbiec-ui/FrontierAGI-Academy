import re, json, subprocess
R = '/home/user/Claude_Project_3_LLM/'
def out(d, f): return subprocess.run(['python3', '-I', R + f'data/code/{d}/{f}'], capture_output=True, text=True).stdout.strip()
O = {k: out(*v) for k, v in {'spec': ('capstone-spec', 'spec_and_cases.py'), 'build': ('capstone-build', 'agent_v1.py'), 'eval': ('capstone-eval', 'eval_capstone.py'),
                               'ship': ('capstone-ship', 'guard_and_rollout.py'), 'ops': ('capstone-operate', 'ops_month.py')}.items()}
pick = lambda k, n: '\n'.join(O[k].splitlines()[:n])
S = [  # name, colour, part, slug, artefact, output excerpt, if skipped, effect on pass/risk, deep dive [href, label]
 ['Problem', '#2563eb', 1, 'capstone-spec', 'Cost model: ticket mix, minutes, agent share, payback', pick('spec', 4), 'No business case: the team builds for the impressive tickets, not the frequent ones, and cannot tell later whether it paid off.', 0, ['ent-agents-workflows', 'Workflows and cost']],
 ['Spec', '#7c3aed', 1, 'capstone-spec', 'Task spec + 40 test cases in five slices', '\n'.join(O['spec'].splitlines()[4:]), 'No must-nots and no tests: nobody notices the agent refunds $150 without approval until a customer does.', 1, ['adlc-requirements-evals', 'Requirements and eval sets']],
 ['Design', '#0d9488', 2, 'capstone-build', 'One agent, three tools, no email tool, step limit 5', 'decision: one agent, tools = lookup_order, refund, request_approval', 'Twenty tools and three agents: more cost, and an email tool that a planted note can use to leak data.', 1, ['multi-agent-map', 'Multi-agent patterns']],
 ['Build', '#15803d', 2, 'capstone-build', 'agent v1: prompt, tool definitions, loop', pick('build', 5), 'Nothing to test. (Not skippable.)', 0, ['agentic-agent-loop', 'The agent loop']],
 ['Evaluate', '#d97706', 3, 'capstone-eval', '40 cases × 5 runs, graders, release gate', O['eval'], 'v2 ships with the 25-day window bug; two valid small refunds a day get declined.', 2, ['eval-agent-gates', 'Run, compare, gate']],
 ['Guard', '#be123c', 4, 'capstone-ship', 'Tool allowlist, amount checks, capped credentials, approvals', '\n'.join(O['ship'].splitlines()[:6]), 'A planted “refund $500” note gets through whenever the model is fooled.', 2, ['adlc-security-guardrails', 'Security and guardrails']],
 ['Ship', '#475569', 4, 'capstone-ship', 'Shadow → 5% canary with a stop rule, kill switch, rollback bundle', '\n'.join(O['ship'].splitlines()[6:]), 'A silent provider model update reaches 100% of customers before anyone sees the complaints.', 2, ['adlc-release-rollout', 'Release and rollout']],
 ['Operate', '#0891b2', 5, 'capstone-operate', 'Traces, online judge on a sample, weekly dashboard, bill', pick('ops', 2), 'Drift from the new product line goes unseen; the bill is a surprise.', 1, ['adlc-operations-observability', 'Operations']],
 ['Improve', '#b45309', 5, 'capstone-operate', 'Flagged tickets → new test cases → gate → canary', '\n'.join(O['ops'].splitlines()[2:]), 'The same failure repeats every month; the test set stops reflecting reality.', 1, ['adlc-maintenance-improvement', 'Maintenance and improvement']],
]
src = open(R + 'pages/agent-eval-lab.html').read()
head = src[:src.index('<style>')].replace('The Eval Dashboard', 'Build an Agent, Stage by Stage')
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
CSS = '''<style>
.bt{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.bt-hero{background:linear-gradient(135deg,#0f172a,#0369a1 45%,#15803d);color:#fff;border-radius:16px;padding:22px}.bt-hero h1{margin:0 0 6px;font-size:1.7rem}.bt-hero p{margin:0;color:#e0f2fe;line-height:1.55}
.bt-bar{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}.bt-bar button{border:1px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 14px;font-weight:700;cursor:pointer;font-size:.85rem}.bt-bar button.pri{background:#0f172a;color:#fff}
.bt-track{display:grid;grid-template-columns:repeat(9,1fr);gap:6px}
.bt-st{position:relative;border:2px solid #e2e8f0;border-radius:12px;padding:8px 6px;text-align:center;cursor:pointer;background:#fff;transition:all .35s;font-size:.8rem;font-weight:700;color:#94a3b8}
.bt-st b{display:block;font-size:1.05rem}.bt-st.done{color:#0f172a}.bt-st.sel{box-shadow:0 0 0 3px #0f172a33}.bt-st.skip{opacity:.45;text-decoration:line-through}
.bt-st .sk{display:block;margin-top:4px;font-weight:500;font-size:.7rem;color:#475569}
.bt-kpi{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px}.bt-kpi div{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:8px 10px;font-size:.78rem;color:#475569}.bt-kpi b{display:block;font-size:1.15rem;color:#0f172a}
.bt-p{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:14px;margin-top:10px}.bt-p h3{margin:0 0 6px}.bt-p p{color:#334155;font-size:.9rem;line-height:1.5;margin:6px 0}
.bt-p pre{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:10px;font-size:.74rem;overflow:auto;max-height:240px;white-space:pre}
.bt-warn{background:#fef2f2;border:1px solid #fecaca;border-radius:10px;padding:8px 10px;color:#991b1b;font-size:.86rem}
.bt-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
body.bt-embed .navbar,body.bt-embed .nav-panel-wrap,body.bt-embed .nav-backdrop,body.bt-embed .bt-hero,body.bt-embed .bt-more,body.bt-embed .to-top{display:none!important}body.bt-embed main{padding-top:0!important}
@media (max-width:760px){.bt-track{grid-template-columns:repeat(3,1fr)}.bt-kpi{grid-template-columns:repeat(2,1fr)}}
@media (prefers-reduced-motion:reduce){.bt-st{transition:none}}
</style>'''
BODY = '''<main style="padding-top: 94px;">
<div class="bt">
  <div class="bt-hero"><h1>Build an Agent, Stage by Stage</h1><p class="intro">One made-up refund agent, from business problem to production, in nine stages. Press ▶ to build it, tap a stage to see what you hold at that point and the real script output behind it, or tick “skip” on a stage to see what goes wrong without it.</p></div>
  <div class="bt-bar"><button class="pri" id="btPlay">▶ Build it</button><button id="btReset">Reset</button><span style="font-size:.8rem;color:#64748b">Tick “skip” under a stage, then build again.</span></div>
  <div class="bt-track" id="btT"></div>
  <div class="bt-kpi"><div>Stages built<b id="b1">0 / 9</b></div><div>Release gate (Part 3)<b id="b2">—</b></div><div>Open risks<b id="b3">—</b></div><div>Ready to ship?<b id="b4">—</b></div></div>
  <div class="bt-p" id="btP"><h3>Tap a stage</h3><p>Each stage shows its artefact, an excerpt of the script output from the capstone article, and what happens if you skip it.</p></div>
  <div class="bt-more"><p>All numbers come from the five capstone scripts in <code>data/code/capstone-*/</code>, which use a fake model and example prices; the shop is made up. Read the capstone: <a href="../blog/capstone-spec.html">1 spec</a> · <a href="../blog/capstone-build.html">2 build</a> · <a href="../blog/capstone-eval.html">3 evaluate</a> · <a href="../blog/capstone-ship.html">4 guard and ship</a> · <a href="../blog/capstone-operate.html">5 operate</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site.</p></div>
</div>
</main>
<script src="../app.js"></script>
<script>
(function(){
var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('bt-embed');
var S=''' + json.dumps(S, ensure_ascii=False) + ''';
var built=0,sel=null,skip={},timer=null,g=function(i){return document.getElementById(i)};
function esc(s){return String(s).replace(/[&<>]/g,function(c){return{'&':'&amp;','<':'&lt;','>':'&gt;'}[c]})}
function draw(){var t='';S.forEach(function(s,i){var d=i<built&&!skip[i];
 t+='<div class="bt-st'+(d?' done':'')+(skip[i]?' skip':'')+(sel===i?' sel':'')+'" data-i="'+i+'" style="'+(d?'border-color:'+s[1]+';background:'+s[1]+'14':'')+'"><b>'+(i+1)+'</b>'+s[0]+(i===3?'':'<label class="sk"><input type="checkbox" data-k="'+i+'"'+(skip[i]?' checked':'')+'> skip</label>')+'</div>';});
 g('btT').innerHTML=t;
 g('btT').querySelectorAll('.bt-st').forEach(function(e){e.onclick=function(ev){if(ev.target.tagName==='INPUT'||ev.target.tagName==='LABEL')return;sel=+e.dataset.i;draw();card();};});
 g('btT').querySelectorAll('input').forEach(function(e){e.onchange=function(){skip[+e.dataset.k]=e.checked;draw();};});
 var n=0,risks=[];S.forEach(function(s,i){if(i<built&&!skip[i])n++;if(skip[i]||i>=built)if(s[7])risks.push(s[0]);});
 g('b1').textContent=n+' / 9';
 var ev=built>4&&!skip[4];g('b2').textContent=built<=4?'not run yet':(skip[4]?'skipped ✗':'v3 PASS ✓');g('b2').style.color=ev?'#15803d':(built>4?'#be123c':'#0f172a');
 g('b3').textContent=risks.length?risks.length+' ('+risks.slice(0,3).join(', ')+(risks.length>3?'…':'')+')':'none';
 var ok=built>=7&&!skip[1]&&!skip[4]&&!skip[5]&&!skip[6];g('b4').textContent=built<7?'not yet':(ok?'yes ✓':'no ✗');g('b4').style.color=built<7?'#0f172a':(ok?'#15803d':'#be123c');tell();}
function card(){var s=S[sel];g('btP').innerHTML='<h3 style="color:'+s[1]+'">'+(sel+1)+'. '+s[0]+' <span style="font-size:.8rem;color:#64748b">· Part '+s[2]+'</span></h3><p><b>You hold:</b> '+esc(s[4])+'</p><pre>'+esc(s[5])+'</pre>'+
 (s[6]&&sel!==3?'<div class="bt-warn"><b>If you skip it:</b> '+esc(s[6])+'</div>':'')+'<p>Read: <a hr'+'ef="../blog/'+s[3]+'.html" target="_top">capstone Part '+s[2]+'</a> · Deep dive: <a hr'+'ef="../blog/'+s[8][0]+'.html" target="_top">'+esc(s[8][1])+'</a></p>';tell();}
var reduce=matchMedia('(prefers-reduced-motion: reduce)').matches;
g('btPlay').onclick=function(){clearInterval(timer);built=0;sel=null;draw();if(reduce){built=9;sel=8;draw();card();return;}timer=setInterval(function(){built++;sel=built-1;draw();card();if(built>=9)clearInterval(timer);},1100);};
g('btReset').onclick=function(){clearInterval(timer);built=0;sel=null;skip={};draw();g('btP').innerHTML='<h3>Tap a stage</h3>';};
draw();
function tell(){if(embed&&parent!==window)parent.postMessage({btHeight:Math.ceil(document.querySelector('.bt').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);
})();
</script>
</body>
</html>
'''
open(R + 'pages/agent-build-tracker.html', 'w').write(head + CSS + nav + BODY)
print('ok')
