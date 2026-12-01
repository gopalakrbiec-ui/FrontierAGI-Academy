import re, json
R = '/home/user/Claude_Project_3_LLM/'
SYS = [['MACRS', 'design-macrs', '#2563eb', 'Conversational recommender (2024)'], ['Eureka', 'design-eureka', '#7c3aed', 'Reward-writing agent (2023)'],
       ['ChainBuddy', 'design-chainbuddy', '#0d9488', 'Pipeline builder (2024)'], ['WebVoyager', 'design-webvoyager', '#0891b2', 'Web agent (2024)'],
       ['MuLan', 'design-mulan', '#be123c', 'Multi-object image agent (2024)'], ['OpenClaw', 'design-openclaw', '#b45309', 'Personal assistant (open source)']]
PAT = ['Planning', 'Reflection & self-check', 'Search over candidates', 'Multiple agents / roles', 'Perception', 'People in the loop', 'Safety & limits']
# strength 0 none, 1 some, 2 central; text = how (from each paper or README, summarised by us)
C = {
 'MACRS': [(2, 'A planner agent chooses the next dialogue act (ask, recommend or chat) each turn.'), (2, 'Information-level reflection builds a user profile; strategy-level reflection explains failed recommendations and advises the agents.'),
           (1, 'Three candidate replies per turn; the planner picks one.'), (2, 'Asking, recommending and chit-chat responders plus a planner.'), (0, 'Text only.'),
           (1, 'The user’s replies are the feedback; tested with a simulated user.'), (0, 'Not a focus of the paper.')],
 'Eureka': [(1, 'Plans little; it rewrites the reward each iteration.'), (2, 'Reward reflection: a text summary of how each reward component behaved in training.'),
            (2, 'Evolutionary search: 16 rewards per iteration, keep the best, 5 iterations.'), (0, 'One coding model plus a simulator.'), (1, 'Reads environment source code, not pixels.'),
            (1, 'Optional feedback in words, no retraining.'), (1, 'A separate fitness function the generator cannot edit.')],
 'ChainBuddy': [(2, 'A planner turns the clarified goal into tasks that map to pipeline nodes.'), (1, 'Output is validated before the user sees it (our summary).'), (0, 'One plan, built once.'),
                (2, 'Requirements chat, planner, task-specific agents and connection agents.'), (0, 'Text only.'), (2, 'Clarifying questions first; the result is an editable starter, not a final answer.'),
                (1, 'The study warns about over-reliance on generated pipelines.')],
 'WebVoyager': [(1, 'Thought before each action (ReAct style), no long-range plan.'), (1, 'A model judge evaluates finished tasks; no in-task self-check.'), (0, 'One action at a time.'),
                (0, 'A single multimodal model.'), (2, 'Screenshots with numbered marks on interactive elements, plus element text.'), (0, 'Fully autonomous in the paper’s tests.'),
                (1, 'Step limit; prompted not to solve CAPTCHAs.')],
 'MuLan': [(2, 'An LLM orders the objects once; details are decided at each step.'), (2, 'A vision-language model checks every step and triggers regeneration.'), (1, 'Regenerates a failed step.'),
           (1, 'Planner, generator and checker models, each with one job.'), (2, 'The checker looks at the image after each step.'), (2, 'People can edit at any intermediate step.'), (0, 'Not a focus of the paper.')],
 'OpenClaw': [(1, 'A primary agent that can spawn sub-agents (forensic study).'), (0, 'Not described in the README.'), (0, 'Not described.'), (1, 'Sub-agents under a primary agent; swappable model and harness.'),
              (1, 'Messages from many chat apps; device nodes add voice, camera and screen.'), (1, 'The owner approves pairings; approvals depend on configuration ⚠️.'),
              (2, 'Inbound messages are untrusted; unknown senders must be paired; sandboxing is optional.')],
}
src = open(R + 'pages/agent-eval-lab.html').read()
head = src[:src.index('<style>')].replace('The Eval Dashboard', 'Design Patterns Across Papers')
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
CSS = '''<style>
.dp{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.dp-hero{background:linear-gradient(135deg,#0f172a,#4338ca 45%,#0d9488);color:#fff;border-radius:16px;padding:22px}.dp-hero h1{margin:0 0 6px;font-size:1.7rem}.dp-hero p{margin:0;color:#e0e7ff;line-height:1.55}
.dp-wrap{overflow-x:auto;margin-top:12px}.dp-t{border-collapse:separate;border-spacing:4px;width:100%;min-width:760px}
.dp-t th{font-size:.78rem;color:#334155;text-align:left;padding:4px}.dp-t th a{color:inherit}
.dp-c{border-radius:8px;height:44px;cursor:pointer;text-align:center;font-size:1.1rem;transition:transform .15s}.dp-c:hover{transform:scale(1.05)}.dp-c.sel{outline:3px solid #0f172a}
.dp-p{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:14px;margin-top:10px;min-height:90px}.dp-p h3{margin:0 0 6px}.dp-p p{margin:4px 0;color:#334155;line-height:1.5}
.dp-key{font-size:.8rem;color:#475569;margin-top:6px}.dp-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
body.dp-embed .navbar,body.dp-embed .nav-panel-wrap,body.dp-embed .nav-backdrop,body.dp-embed .dp-hero,body.dp-embed .dp-more,body.dp-embed .to-top{display:none!important}body.dp-embed main{padding-top:0!important}
</style>'''
BODY = '''<main style="padding-top: 94px;"><div class="dp">
<div class="dp-hero"><h1>Design Patterns Across Papers</h1><p class="intro">Six agent systems against seven design patterns. Darker cells mean the pattern is central to that design; tap any cell to see how the system uses it, and open the full teardown.</p></div>
<div class="dp-wrap"><table class="dp-t" id="dpT"></table></div>
<div class="dp-key">■ dark = central to the design · ■ light = present · ○ = not used or not described. Placements are our reading of each paper or README.</div>
<div class="dp-p" id="dpP"><h3>Tap a cell</h3><p>Each cell explains how one system uses one pattern.</p></div>
<div class="dp-more"><p>Read the series: <a href="../blog/design-macrs.html">MACRS</a> · <a href="../blog/design-eureka.html">Eureka</a> · <a href="../blog/design-chainbuddy.html">ChainBuddy</a> · <a href="../blog/design-webvoyager.html">WebVoyager</a> · <a href="../blog/design-mulan.html">MuLan</a> · <a href="../blog/design-openclaw.html">OpenClaw</a> · <a href="../blog/design-exercises.html">design exercises</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site.</p></div>
</div></main>
<script src="../app.js"></script>
<script>
(function(){var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('dp-embed');
var S=''' + json.dumps(SYS) + ''',P=''' + json.dumps(PAT) + ''',C=''' + json.dumps(C, ensure_ascii=False) + ''';
var g=function(i){return document.getElementById(i)},sel=null;
function draw(){var h='<tr><th></th>'+P.map(function(p){return '<th>'+p+'</th>'}).join('')+'</tr>';
 S.forEach(function(s,i){h+='<tr><th><a hr'+'ef="../blog/'+s[1]+'.html" target="_top" style="color:'+s[2]+'">'+s[0]+'</a><br><span style="font-weight:400">'+s[3]+'</span></th>';
  C[s[0]].forEach(function(c,j){var bg=c[0]==2?s[2]:c[0]==1?s[2]+'55':'#f1f5f9';h+='<td class="dp-c'+(sel&&sel[0]==i&&sel[1]==j?' sel':'')+'" data-i="'+i+'" data-j="'+j+'" style="background:'+bg+';color:'+(c[0]==2?'#fff':'#0f172a')+'">'+(c[0]?'':'○')+'</td>';});h+='</tr>';});
 g('dpT').innerHTML=h;g('dpT').querySelectorAll('.dp-c').forEach(function(e){e.onclick=function(){sel=[+e.dataset.i,+e.dataset.j];draw();card();};});tell();}
function card(){var s=S[sel[0]],c=C[s[0]][sel[1]];g('dpP').innerHTML='<h3 style="color:'+s[2]+'">'+s[0]+' · '+P[sel[1]]+'</h3><p>'+c[1]+'</p><p><a hr'+'ef="../blog/'+s[1]+'.html" target="_top">Read the '+s[0]+' teardown →</a></p>';tell();}
draw();function tell(){if(embed&&parent!==window)parent.postMessage({dpHeight:Math.ceil(document.querySelector('.dp').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);})();
</script></body></html>'''
open(R + 'pages/agent-design-patterns.html', 'w').write(head + CSS + nav + BODY)
print('ok')
