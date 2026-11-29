import re
R = '/home/user/Claude_Project_3_LLM/'
src = open(R + 'pages/computer-use-loop.html').read()
head = src[:src.index('<style>')].replace('Computer Use, Step by Step', 'Where Should Your Agent Run?')
head = re.sub(r'<!-- SEO:START.*?SEO:END -->\n?', '', head, flags=re.S)
nav = src[src.index('</style>') + len('</style>'):src.index('<main')]
CSS = '''<style>
.lc{max-width:1180px;margin:0 auto;padding:18px 16px 30px}
.lc-hero{background:linear-gradient(135deg,#0f172a,#7c3aed 45%,#0d9488);color:#fff;border-radius:16px;padding:22px}.lc-hero h1{margin:0 0 6px;font-size:1.7rem}.lc-hero p{margin:0;color:#f5f3ff;line-height:1.55}
.lc-ctl{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:12px 0}.lc-ctl label{background:#fff;border:1px solid #e2e8f0;border-radius:12px;padding:10px;font-size:.84rem;font-weight:700;color:#0f172a}.lc-ctl input[type=range]{width:100%}.lc-ctl select{width:100%;margin-top:4px}.lc-ctl small{display:block;font-weight:400;color:#475569;margin-top:2px}
.lc-cols{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.lc-col{background:#fff;border:2px solid #e2e8f0;border-radius:14px;padding:12px;transition:border-color .3s,transform .3s}.lc-col.best{border-color:#15803d;transform:translateY(-3px);box-shadow:0 8px 20px rgba(21,128,61,.15)}
.lc-col h3{margin:0 0 6px;font-size:1rem}.lc-col .big{font-size:1.5rem;font-weight:800}.lc-col ul{margin:6px 0 0;padding-left:18px;font-size:.84rem;color:#334155;line-height:1.5}.lc-col .no{color:#be123c}.lc-col .yes{color:#15803d}
.lc-rec{margin:12px 0;padding:12px;border-radius:12px;background:#f0fdf4;border:1px solid #bbf7d0;font-size:.92rem;line-height:1.55}
.lc-fit{background:#fff;border:1px solid #e2e8f0;border-radius:14px;padding:12px;margin-top:10px}.lc-fit table{width:100%;border-collapse:collapse;font-size:.84rem}.lc-fit td,.lc-fit th{padding:6px;border-bottom:1px solid #f1f5f9;text-align:left}
.lc-more{margin-top:14px;color:#334155;font-size:.88rem;line-height:1.6}
body.lc-embed .navbar,body.lc-embed .nav-panel-wrap,body.lc-embed .nav-backdrop,body.lc-embed .lc-hero,body.lc-embed .lc-more,body.lc-embed .to-top{display:none!important}body.lc-embed main{padding-top:0!important}
@media (max-width:760px){.lc-ctl,.lc-cols{grid-template-columns:1fr}}
</style>'''
BODY = '''<main style="padding-top: 94px;">
<div class="lc">
  <div class="lc-hero"><h1>Where Should Your Agent Run?</h1><p class="intro">Set your volume, how sensitive the data is, how hard the tasks are and whether the agent must work offline. The three columns compare a frontier API, a self-hosted open model and an on-device model, using the same cost model as the series’ script (example prices), and the chooser explains its pick. Below, check which model sizes fit your hardware.</p></div>
  <div class="lc-ctl">
    <label>Tasks per month: <span id="vN">100,000</span><input type="range" id="iN" min="3" max="7" step="0.1" value="5"><small>log scale, 1,000 to 10 million</small></label>
    <label>Data sensitivity<select id="iS"><option value="0">Public or low</option><option value="1" selected>Internal / personal data</option><option value="2">Must not leave our network</option></select></label>
    <label>Task difficulty<select id="iD"><option value="0">Simple (classify, extract)</option><option value="1" selected>Medium (a few tool calls)</option><option value="2">Hard (long multi-step)</option></select></label>
    <label>Users (for on-device): <span id="vU">50</span><input type="range" id="iU" min="1" max="500" value="50"></label>
    <label>Engineers available to run servers?<select id="iE"><option value="1" selected>Yes</option><option value="0">No</option></select></label>
    <label><input type="checkbox" id="iO"> Must work offline<small>no network at the point of use</small></label>
  </div>
  <div class="lc-cols" id="lcCols"></div>
  <div class="lc-rec" id="lcRec"></div>
  <div class="lc-fit"><b>Will a model fit your hardware?</b> <select id="iH"><option value="16">Laptop 16 GB</option><option value="32" selected>Mac / laptop 32 GB</option><option value="24">GPU 24 GB</option><option value="80">GPU 80 GB</option></select> context <select id="iC"><option value="8000">8k</option><option value="32000" selected>32k</option><option value="128000">128k</option></select><div id="lcFit"></div></div>
  <div class="lc-more"><p>A teaching model: prices, throughput and model shapes are example inputs, the same as <code>cost_crossover.py</code> and <code>memory_calc.py</code> in the series, not quotes or measurements. Read the series: <a href="../blog/local-agents-landscape.html">why run your own</a> · <a href="../blog/local-agents-running.html">runtimes and memory</a> · <a href="../blog/local-agents-small.html">small models</a> · <a href="../blog/local-agents-cost.html">cost, privacy and India</a>.</p><p>Disclosure: Claude, made by Anthropic, helps write this site; Anthropic does not release open-weight models.</p></div>
</div>
</main>
<script src="../app.js"></script>
<script>
(function(){
var embed=/[?&]embed=1/.test(location.search);if(embed)document.body.classList.add('lc-embed');
var g=function(i){return document.getElementById(i)};
var TI=6000,TO=600,AI=3,AO=15,GH=2.5,GP=2,TPH=1500,OPS=6000,DEV=1600,DM=36;
function api(n){return n*(TI*AI+TO*AO)/1e6}
function host(n){var h=730;return GP*h*GH+Math.max(0,n/TPH-GP*h)*GH+OPS}
function dev(u){return u*DEV/DM}
function m(v){return '$'+Math.round(v).toLocaleString('en-US')}
var MODELS=[['4B',4,36],['12B',12,48],['27B',27,62],['70B',70,80]];
function draw(){var n=Math.round(Math.pow(10,+g('iN').value)),S=+g('iS').value,D=+g('iD').value,U=+g('iU').value,E=+g('iE').value,O=g('iO').checked;
 g('vN').textContent=n.toLocaleString('en-US');g('vU').textContent=U;
 var c=[api(n),host(n),dev(U)],ok=[S<2&&!O, !O, D===0||O],why=[[],[],[]];if(D===1&&!O)why[2].push('<span class="no">small models are unreliable for multi-step tool use; only picked for simple tasks or offline</span>');
 if(S===2)why[0].push('<span class="no">data would leave your network</span>');if(O){why[0].push('<span class="no">needs a network</span>');why[1].push('<span class="no">needs your network at the point of use</span>');}
 if(!E){ok[1]=false;why[1].push('<span class="no">no one to run servers</span>');}
 if(D===2){why[2].push('<span class="no">small models struggle with long multi-step tasks</span>');ok[2]=O;}
 if(D===2)why[1].push('needs a large open model (≈70B+ or MoE)');
 var qual=['Highest','Good to high','Limited'],priv=['Leaves your network (under contract)','Stays in your network','Stays on the device'];
 var score=c.map(function(v,i){return ok[i]?v:Infinity});var best=score.indexOf(Math.min.apply(null,score));
 if(!ok[0]&&!ok[1]&&!ok[2])best=-1;
 var names=['Frontier API','Self-hosted open model','On-device'],h='';
 for(var i=0;i<3;i++)h+='<div class="lc-col'+(i===best?' best':'')+'"><h3>'+(i===best?'★ ':'')+names[i]+'</h3><div class="big">'+m(c[i])+'<small style="font-size:.7rem;font-weight:400"> / month</small></div><ul><li>Quality on hard tasks: '+qual[i]+'</li><li>Data: '+priv[i]+'</li>'+(i===2?'<li>'+U+' devices × $1,600 over 36 months</li>':'')+why[i].map(function(w){return '<li>'+w+'</li>'}).join('')+'</ul></div>';
 g('lcCols').innerHTML=h;
 var r='';if(best<0)r='No option fits every constraint: offline plus hard tasks needs a large model on strong local hardware, or a change in the task design.';
 else{r='<b>Pick: '+names[best]+'.</b> ';if(best===0)r+='At '+n.toLocaleString('en-US')+' tasks a month the API costs '+m(c[0])+', less than running servers ('+m(c[1])+'), and your constraints allow it.';
 if(best===1)r+=(S===2?'Your data must stay in your network, ':'At this volume self-hosting ('+m(c[1])+') is cheaper than the API ('+m(c[0])+'), ')+'and you have engineers to run it.';
 if(best===2)r+=(O?'It has to work offline. ':'It is the cheapest option here. ')+'Keep tasks simple and escalate hard cases.';
 if(D>=1&&best!==0)r+=' Consider a hybrid: easy steps local, hard steps sent redacted to a frontier model (Part 3).';
 if(best===0&&S===1)r+=' Check your vendor’s data terms, or redact personal data before sending.';}
 g('lcRec').innerHTML=r+' <span style="color:#64748b">(Hosted open-model APIs are often cheaper still; see Part 4.)</span>';
 var H=+g('iH').value,C=+g('iC').value,t='<table><tr><th>Model</th><th>16-bit</th><th>8-bit</th><th>4-bit</th></tr>';
 MODELS.forEach(function(x){t+='<tr><td>'+x[0]+'</td>';[16,8,4].forEach(function(b){var need=(x[1]*b/8+2*x[2]*8*128*C*2/1e9)*1.1;t+='<td>'+(need<=H?'✅':'❌')+' '+need.toFixed(1)+' GB</td>'});t+='</tr>'});
 g('lcFit').innerHTML=t+'</table><small style="color:#64748b">Weights + 16-bit KV cache + 10%, generic shapes with 8 KV heads; laptops share memory with the operating system.</small>';tell();}
['iN','iS','iD','iU','iE','iO','iH','iC'].forEach(function(i){g(i).oninput=draw;g(i).onchange=draw;});draw();
function tell(){if(embed&&parent!==window)parent.postMessage({lcHeight:Math.ceil(document.querySelector('.lc').getBoundingClientRect().bottom+8)},'*');}
addEventListener('resize',tell);setTimeout(tell,400);
})();
</script>
</body>
</html>
'''
open(R + 'pages/local-agent-chooser.html', 'w').write(head + CSS + nav + BODY)
