# Builds the ten "Agent Patterns on Gemini 4" pages and the overview map.
#   python3 scripts/generators/gemini4-patterns/gen.py
# Content: data/gemini4-patterns.json (transcribed from a public ten-card infographic; flags = claims not confirmed).
import html, json, os, re
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..') + '/'
S = os.path.dirname(os.path.abspath(__file__)) + '/'
E = html.escape
exec(open(S + 'diagrams.py').read())
DATA = json.load(open(R + 'data/gemini4-patterns.json', encoding='utf-8'))
P, SRC = DATA['patterns'], DATA['sources']
CREDIT = 'Layout adapted from a public infographic guide (ten cards, dated 2 Dec 2026, based on Google Cloud docs; its creator is not named on the cards).'
DISC = ('<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. Google is an Anthropic investor. '
        'This page is not affiliated with or endorsed by Google; Gemini, Google Cloud and Antigravity are Google trademarks.')
LV = {'LOW': '#64748b', 'MEDIUM': '#0ea5e9', 'HIGH': '#7c3aed', 'XHIGH': '#be123c'}
MODEL_C = {'Gemini 4 Neon': '#2563eb', 'Gemini 4 Hydrogen': '#16a34a', 'Gemini 4 Carbon': '#dc2626', 'Google Antigravity': '#0f172a'}

T = open(R + 'blog/computer-use-labs.html').read()
HEAD = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
HEAD = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', HEAD, 1, flags=re.S)
TAIL_CSS = T[T.index('</main>') + 7:T.index('<script src="../app.js')]

CSS = '''<style>
.g4{max-width:900px;margin:0 auto;padding:0 16px 40px}
.g4-top{display:flex;justify-content:space-between;align-items:center;gap:12px;font:600 .78rem ui-monospace,monospace;color:#64748b;letter-spacing:.06em;border-bottom:1px solid #e2e8f0;padding:14px 0 10px;flex-wrap:wrap}
.g4-hero{display:grid;grid-template-columns:auto 1fr;gap:6px 22px;align-items:start;margin:18px 0 6px}
.g4-num{font:800 5.2rem/0.9 Inter,system-ui,sans-serif;color:var(--pc);grid-row:span 2}
.g4-chips{display:flex;flex-wrap:wrap;gap:8px;justify-content:flex-end}
.g4-chip{border:1.5px solid var(--c);color:var(--c);border-radius:999px;padding:5px 12px;font:700 .85rem system-ui,sans-serif;background:#fff;animation:g4in .6s both}
.g4 h1{font:800 2.6rem/1.05 Inter,system-ui,sans-serif;margin:8px 0 4px;color:#0f172a}
.g4-tag{font:700 1.45rem/1.2 Inter,system-ui,sans-serif;color:var(--pc);margin:0 0 12px}
.g4-intro{font-size:1.08rem;line-height:1.6;color:#334155}
.g4-fig{border:1.5px solid #cbd5e1;border-radius:14px;padding:10px;margin:18px 0 6px;background:#fff}
.g4-fig svg{width:100%;height:auto;display:block}
.g4-ctl{display:flex;gap:8px;align-items:center;justify-content:flex-end;margin-bottom:6px}
.g4-ctl button{border:1px solid #cbd5e1;background:#f8fafc;border-radius:8px;padding:5px 12px;font:600 .82rem system-ui,sans-serif;cursor:pointer}
.g4-cap{font-size:.92rem;color:#475569;margin:6px 4px 0}.g4-cap b{color:#0f172a}
.g4-sec{font:700 .78rem ui-monospace,monospace;letter-spacing:.12em;color:#64748b;margin:28px 0 10px;border-top:1px solid #e2e8f0;padding-top:16px;text-transform:uppercase}
.g4-team{display:grid;gap:10px}
.g4-tm{display:grid;grid-template-columns:minmax(220px,300px) 1fr;gap:14px;align-items:center}
.g4-tmb{border:1.5px solid var(--c);background:color-mix(in srgb,var(--c) 7%,#fff);border-radius:10px;padding:10px 14px;display:flex;justify-content:space-between;align-items:center;gap:8px}
.g4-tmb b{display:block;font-size:1rem}.g4-tmb span{font:500 .8rem ui-monospace,monospace;color:var(--c)}
.g4-lv{font:700 .7rem ui-monospace,monospace;border:1.5px solid var(--l);color:var(--l);border-radius:6px;padding:2px 7px}
.g4-tm p{margin:0;font-size:.95rem;color:#334155}
.g4-how{list-style:none;padding:0;margin:0;display:grid;gap:10px}
.g4-how li{display:flex;gap:12px;align-items:flex-start;padding:8px 10px;border-radius:10px;cursor:default;transition:background .2s}
.g4-how li:hover,.g4-how li.on{background:#f1f5f9}
.g4-how i{flex:none;width:28px;height:28px;border-radius:50%;background:#166534;color:#fff;font:700 .9rem/28px system-ui;text-align:center;font-style:normal}
.g4-pk{display:grid;grid-template-columns:1fr 1fr;gap:0;border-radius:12px;overflow:hidden;border:1px solid #e2e8f0}
.g4-pk div{padding:12px 16px}.g4-pk .y{background:#f0fdf4}.g4-pk .n{background:#fef2f2}
.g4-pk h4{margin:0 0 6px;font:700 .78rem ui-monospace,monospace;letter-spacing:.1em}
.g4-pk ul{margin:0;padding:0;list-style:none}.g4-pk li{margin:6px 0;padding-left:22px;position:relative;font-size:.95rem}
.g4-pk .y li:before{content:"✓";position:absolute;left:0;color:#16a34a;font-weight:800}.g4-pk .n li:before{content:"✕";position:absolute;left:0;color:#dc2626;font-weight:800}
.g4-use{display:grid;grid-template-columns:1fr 1fr;gap:10px}.g4-use div{background:#f8fafc;border:1px solid #e2e8f0;border-radius:10px;padding:10px 14px}
.g4-use b{display:block;font-size:1rem}.g4-use span{font-size:.92rem;color:#475569}
.g4-pc{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:12px}.g4-pc div{border-radius:10px;padding:10px 14px;font-size:.93rem}
.g4-pc .p{background:#f0fdf4;border:1px solid #bbf7d0}.g4-pc .c{background:#fef2f2;border:1px solid #fecaca}
.g4-facts{display:grid;grid-template-columns:repeat(3,1fr);gap:0;border-top:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;margin:18px 0}
.g4-facts div{padding:10px 12px}.g4-facts small{display:block;font:700 .7rem ui-monospace,monospace;letter-spacing:.1em;color:#64748b}.g4-facts b{font-size:1rem}
.g4-rule{border-left:4px solid #16a34a;background:#f0fdf4;border-radius:8px;padding:12px 16px;margin:12px 0}.g4-rule h4{margin:0 0 6px;font:700 .78rem ui-monospace,monospace;letter-spacing:.1em;color:#166534}
.g4-flag{display:block;margin-top:8px;font-size:.88rem;color:#92400e;background:#fffbeb;border-radius:6px;padding:6px 10px}
.g4-try{background:#0f172a;color:#e2e8f0;border-radius:10px;padding:12px 16px;margin:12px 0;position:relative}
.g4-try h4{margin:0 0 6px;font:700 .78rem ui-monospace,monospace;letter-spacing:.1em;color:#facc15}
.g4-try pre{white-space:pre-wrap;margin:0;font:13px/1.55 ui-monospace,monospace}
.g4-try button{position:absolute;top:10px;right:10px;background:#1e293b;color:#f8fafc;border:1px solid #334155;border-radius:6px;padding:3px 10px;font:600 .78rem system-ui;cursor:pointer}
.g4-src{font-size:.85rem;color:#475569;border-top:1px solid #e2e8f0;margin-top:22px;padding-top:12px}.g4-src li{margin:3px 0}
.g4-pager{display:flex;justify-content:space-between;gap:10px;margin:22px 0 8px;flex-wrap:wrap}.g4-pager a{font-weight:700;text-decoration:none}
.g4-dots{display:flex;gap:6px;justify-content:center;flex-wrap:wrap;margin:10px 0}
.g4-dots a{width:32px;height:32px;border-radius:50%;border:1.5px solid #cbd5e1;display:flex;align-items:center;justify-content:center;font:700 .78rem ui-monospace,monospace;color:#334155;text-decoration:none}
.g4-dots a.on{background:var(--pc);border-color:var(--pc);color:#fff}
.g4n.hl .g4glow{opacity:1;transition:opacity .2s}
@keyframes g4in{from{opacity:0;transform:translateY(6px)}}
@media (max-width:700px){.g4-fig{overflow-x:auto}.g4-fig svg{min-width:640px}.g4-cap i:after{content:' Swipe the diagram sideways.'}.g4-num{font-size:3.6rem}.g4 h1{font-size:2rem}.g4-tag{font-size:1.15rem}.g4-tm,.g4-pk,.g4-use,.g4-pc{grid-template-columns:1fr}.g4-facts{grid-template-columns:1fr}.g4-hero{grid-template-columns:1fr}.g4-chips{justify-content:flex-start}}
@media (prefers-reduced-motion:reduce){.g4-chip{animation:none}}
</style>'''
JS = '''<script>
(function(){
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.querySelectorAll('svg.g4d').forEach(function(svg){
    if (!svg.pauseAnimations) return;
    svg.pauseAnimations(); svg.setCurrentTime(0);
    var wrap = svg.closest('[data-fig]'), btnP = wrap && wrap.querySelector('.g4-play'), btnR = wrap && wrap.querySelector('.g4-replay');
    function play(){ svg.unpauseAnimations(); if (btnP) btnP.textContent = '⏸ Pause'; }
    function pause(){ svg.pauseAnimations(); if (btnP) btnP.textContent = '▶ Play'; }
    if (reduce){ svg.setCurrentTime(1.2); } else if ('IntersectionObserver' in window){
      new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting) play(); else pause(); }); }, {threshold: .35}).observe(svg);
    }
    if (btnP) btnP.addEventListener('click', function(){ svg.animationsPaused() ? play() : pause(); });
    if (btnR) btnR.addEventListener('click', function(){ svg.setCurrentTime(0); play(); });
  });
  document.querySelectorAll('.g4-how li[data-hl]').forEach(function(li){
    var svg = document.querySelector('svg.g4d'), ids = li.getAttribute('data-hl').split(' ');
    function set(on){ li.classList.toggle('on', on); ids.forEach(function(id){ var g = svg && svg.querySelector('[data-n="'+id+'"]'); if (g) g.classList.toggle('hl', on); }); }
    li.addEventListener('mouseenter', function(){ set(true); }); li.addEventListener('mouseleave', function(){ set(false); });
    li.addEventListener('click', function(){ var on = !li.classList.contains('on'); document.querySelectorAll('.g4-how li.on').forEach(function(x){ x.dispatchEvent(new Event('mouseleave')); }); set(on); });
  });
  document.querySelectorAll('.g4-try button').forEach(function(b){ b.addEventListener('click', function(){ var t = b.parentNode.querySelector('pre').textContent; (navigator.clipboard ? navigator.clipboard.writeText(t) : Promise.reject()).then(function(){ b.textContent = 'Copied ✓'; setTimeout(function(){ b.textContent = 'Copy'; }, 1500); }, function(){ b.textContent = 'Select & copy'; }); }); });
})();
</script>'''

def flagspan(flag, mark=False):
    return ((' ⚠️' if mark else '') + '<span class="g4-flag">⚠️ ' + E(flag) + '</span>') if flag else ''
def cite(keys):
    return ''.join(f'<sup><a href="{SRC[k][1]}" target="_blank" rel="noopener" title="{E(SRC[k][0])}">[{list(SRC).index(k) + 1}]</a></sup>' for k in keys)
def fig_block(p, did, steps_ids=None):
    d, steps = build(p['n'])
    return d.svg(did), steps

def page(i, p):
    svg, steps = fig_block(p, f'g4d{p["n"]}')
    chips = ''.join(f'<span class="g4-chip" style="--c:{MODEL_C[m]};animation-delay:{k * .08}s">✦ {E(m)}</span>' for k, m in enumerate(p['models']))
    team = ''.join(f'<div class="g4-tm"><div class="g4-tmb" style="--c:{MODEL_C[m]}"><div><b>{E(r)}</b><span>{E(m)}</span></div><span class="g4-lv" style="--l:{LV[l]}">{l}</span></div>'
                   f'<p>{E(why)}{cite(src)}{flagspan(flag, True)}</p></div>' for r, m, l, why, src, flag in p['team'])
    how = ''.join(f'<li data-hl="{" ".join(steps[k])}"><i>{k + 1}</i><span>{E(t)}</span></li>' for k, t in enumerate(p['how']))
    use = ''.join(f'<div><b>{E(t)}</b><span>{E(d)}</span></div>' for t, d in p['use'])
    flag = f'<span class="g4-flag">⚠️ {E(p["flag"])}</span>' if p['flag'] else ''
    srcs = sorted({k for t in p['team'] for k in t[4]} | set(p['intro_src']) | set(p['rule_src']) | set(p['procon_src']), key=lambda k: list(SRC).index(k))
    prev_ = P[i - 1] if i > 0 else None; next_ = P[i + 1] if i < len(P) - 1 else None
    dots = ''.join(f'<a href="{q["slug"]}.html" class="{"on" if q is p else ""}" title="{E(q["title"])}">{q["n"]:02d}</a>' for q in P)
    title = f'Agent Patterns on Gemini 4, {p["n"]:02d}/10: {p["title"]}'
    head = re.sub(r'<title>.*?</title>', f'<title>{E(title)} — FrontierAGI Academy</title>', HEAD, 1)
    body = f'''
<main style="padding-top: 94px;">
<div class="g4" style="--pc:{p['color']}">
  <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/gemini4-agent-patterns.html">Agent Patterns on Gemini 4</a><span>›</span><span>{p['n']:02d} {E(p['title'])}</span></div>
  <div class="g4-top"><span>GEMINI 4 · AGENT PATTERNS · {p['n']:02d} / 10</span><span>Neon · Hydrogen · Carbon · Antigravity</span></div>
  <div class="g4-hero"><div class="g4-num">{p['n']:02d}</div><div class="g4-chips">{chips}</div></div>
  <h1>{E(p['title'])}</h1>
  <p class="g4-tag">{E(p['tagline'])}</p>
  <p class="g4-intro">{E(p['intro'])}{cite(p['intro_src'])}</p>
  <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 3, 2026 · 4 min read · pattern {p['n']} of 10</div></div></div></div>
  <div data-fig><div class="g4-fig"><div class="g4-ctl"><button type="button" class="g4-play">▶ Play</button><button type="button" class="g4-replay">↺ Replay</button></div>{svg}</div>
  <p class="g4-cap"><b>Fig. {p['n']}.</b> {E(p['fig'])} <i>Animated redraw; hover a step below to highlight its part of the diagram.</i></p></div>
  <div class="g4-sec">The Gemini 4 team</div><div class="g4-team">{team}</div>
  <div class="g4-sec">How it works</div><ol class="g4-how">{how}</ol>
  <div class="g4-sec">Pick it when · Skip it when</div>
  <div class="g4-pk"><div class="y"><h4>PICK IT WHEN</h4><ul>{''.join(f"<li>{E(x)}</li>" for x in p['pick'])}</ul></div><div class="n"><h4>SKIP IT WHEN</h4><ul>{''.join(f"<li>{E(x)}</li>" for x in p['skip'])}</ul></div></div>
  <div class="g4-sec">Use it for</div><div class="g4-use">{use}</div>
  <div class="g4-pc"><div class="p">＋ {E(p['pro'])}{cite(p['procon_src'])}</div><div class="c">－ {E(p['con'])}{cite(p['procon_src'])}</div></div>
  <div class="g4-facts"><div><small>ADK WORKFLOW</small><b>{E(p['adk'])}</b></div><div><small>WHERE IT RUNS</small><b>{E(p['runs'])}</b></div><div><small>COST GROWS WITH</small><b>{E(p['cost'])}</b></div></div>
  <div class="g4-rule"><h4>GEMINI 4 RULE{" ⚠️" if p['flag'] else ""}</h4>{E(p['rule'])}{cite(p['rule_src'])}{flag}</div>
  <div class="g4-try"><h4>TRY THIS PROMPT</h4><button type="button">Copy</button><pre>{E(p['prompt'])}</pre></div>
  <div class="g4-dots">{dots}</div>
  <div class="g4-pager">{f'<a href="{prev_["slug"]}.html">← {prev_["n"]:02d} {E(prev_["title"])}</a>' if prev_ else '<a href="../pages/gemini4-agent-patterns.html">← All ten patterns</a>'}{f'<a href="{next_["slug"]}.html">{next_["n"]:02d} {E(next_["title"])} →</a>' if next_ else '<a href="../pages/gemini4-agent-patterns.html">All ten patterns →</a>'}</div>
  <ol class="g4-src">{''.join(f'<li value="{list(SRC).index(k) + 1}">{A(SRC[k])}</li>' for k in srcs)}
  <li style="list-style:none">Card text as published, checked against Google's documentation on 3 Dec 2026; ⚠️ marks claims we could not confirm there. {CREDIT} See also <a href="../pages/multi-agent-patterns.html">Multi-agent patterns, side by side</a>. {DISC}</li></ol>
</div>
</main>{TAIL_CSS}{JS}<script src="../app.js"></script>
</body>
</html>
'''
    open(R + f'blog/{p["slug"]}.html', 'w', encoding='utf-8').write(head.replace('</head>', CSS + '</head>', 1) + body)

def A(s): return f'<a href="{s[1]}" target="_blank" rel="noopener">{E(s[0])}</a>'

for i, p in enumerate(P):
    page(i, p)

# ---------- overview map ----------
CHOOSER = [('Does one agent with a few tools do the job?', 1), ('Do the steps always run in the same order?', 2), ('Are there independent sub-tasks to run at once?', 3),
           ('Is success a checkable state you can loop to?', 4), ('Must a second model check the output first?', 5), ('Does one long output improve pass by pass?', 6),
           ('Do requests vary and need routing to specialists?', 7), ('Is the goal open-ended and splits into branches?', 8), ('Do experts need to debate trade-offs?', 9),
           ('Is any step risky or irreversible?', 10)]
FLT = {1: 'code', 2: 'code', 3: 'code', 4: 'code', 5: 'code', 6: 'code', 7: 'model', 8: 'model', 9: 'model', 10: 'human'}
tiles = ''
for p in P:
    d, _ = build(p['n'])
    tiles += (f'<a class="mp-t" href="../blog/{p["slug"]}.html" target="_top" data-k="{FLT[p["n"]]}" style="--pc:{p["color"]}"><div class="mp-h"><b>{p["n"]:02d}</b><span>{E(p["title"])}</span></div>'
              f'<div class="mp-svg">{d.svg("mp" + str(p["n"]))}</div><p>{E(p["tagline"])}</p><small>Cost grows with: {E(p["cost"])} · {E(", ".join(m.replace("Gemini 4 ", "") for m in p["models"] if m.startswith("Gemini")))}</small></a>')
MAPCSS = '''<style>
.mp{max-width:1200px;margin:0 auto;padding:12px 16px 40px}.mp h1{font:800 2.2rem/1.1 Inter,system-ui,sans-serif;margin:10px 0 4px}.mp .lead{color:#475569;max-width:860px}
.mp-bar{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0}.mp-bar button{border:1.5px solid #cbd5e1;background:#fff;border-radius:999px;padding:6px 14px;font:600 .85rem system-ui;cursor:pointer}.mp-bar button.on{background:#0f172a;color:#fff;border-color:#0f172a}
.mp-g{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:14px}
.mp-t{display:block;border:1.5px solid #e2e8f0;border-radius:14px;padding:10px 12px;text-decoration:none;color:#0f172a;background:#fff;transition:transform .15s,box-shadow .15s,opacity .2s}
.mp-t:hover{transform:translateY(-2px);box-shadow:0 8px 22px rgba(15,23,42,.1);border-color:var(--pc)}.mp-t.dim{opacity:.25}.mp-t.pick{outline:3px solid var(--pc)}
.mp-h{display:flex;gap:8px;align-items:baseline}.mp-h b{font:800 1.6rem Inter,system-ui;color:var(--pc)}.mp-h span{font-weight:700}
.mp-svg svg{width:100%;height:auto;display:block}.mp-t p{margin:6px 0 2px;color:var(--pc);font-weight:700;font-size:.95rem}.mp-t small{color:#64748b}
.mp-ch{border:1.5px solid #cbd5e1;border-radius:14px;padding:12px 16px;margin:18px 0;background:#f8fafc}.mp-ch b{display:block;margin-bottom:6px}
.mp-ch label{display:flex;gap:8px;align-items:flex-start;margin:4px 0;cursor:pointer;font-size:.95rem}.mp-res{margin-top:8px;font-weight:700}
.mp-note{font-size:.85rem;color:#475569;margin-top:18px}
body.mp-embed .navbar,body.mp-embed .nav-panel-wrap,body.mp-embed .nav-backdrop,body.mp-embed .mp-intro,body.mp-embed .mp-note{display:none!important}body.mp-embed main{padding-top:0!important}
</style>'''
MAPJS = '''<script>
(function(){
  if (/[?&]embed/.test(location.search)) document.body.classList.add('mp-embed');
  document.querySelectorAll('.mp-bar button').forEach(function(b){ b.addEventListener('click', function(){
    document.querySelectorAll('.mp-bar button').forEach(function(x){ x.classList.toggle('on', x === b); });
    var k = b.getAttribute('data-k'); document.querySelectorAll('.mp-t').forEach(function(t){ t.classList.toggle('dim', k !== 'all' && t.getAttribute('data-k') !== k); });
  }); });
  var res = document.getElementById('mpRes');
  document.querySelectorAll('.mp-ch input').forEach(function(c){ c.addEventListener('change', function(){
    var on = [].map.call(document.querySelectorAll('.mp-ch input:checked'), function(x){ return +x.value; });
    document.querySelectorAll('.mp-t').forEach(function(t, i){ t.classList.toggle('pick', on.indexOf(i + 1) >= 0); });
    res.textContent = on.length ? 'Start with: ' + on.map(function(n){ return ('0' + n).slice(-2); }).join(', ') + (on.length > 1 ? ' (combine them; most real systems mix two or three)' : '') : 'Tick what is true for your task.';
  }); });
  document.querySelectorAll('svg.g4d').forEach(function(s){ if (matchMedia('(prefers-reduced-motion: reduce)').matches && s.pauseAnimations){ s.pauseAnimations(); s.setCurrentTime(1.2); } });
  function post(){ try { parent.postMessage({g4Height: document.documentElement.scrollHeight}, '*'); } catch(e){} }
  addEventListener('load', post); addEventListener('resize', post); setTimeout(post, 600);
})();
</script>'''
mp_head = re.sub(r'<title>.*?</title>', '<title>Agent Patterns on Gemini 4 — FrontierAGI Academy</title>', HEAD.replace('../', '../'), 1)
mp_body = f'''
<main style="padding-top: 94px;">
<div class="mp">
  <div class="mp-intro"><div class="g4-top" style="display:flex;justify-content:space-between;font:600 .78rem ui-monospace,monospace;color:#64748b;border-bottom:1px solid #e2e8f0;padding:8px 0">GEMINI 4 · AGENT PATTERNS · 10 CARDS</div>
  <h1>Ten Agent Patterns on Gemini 4</h1>
  <p class="lead">From one agent in a loop to swarms and human checkpoints: each pattern with the Gemini 4 model team that runs it (Neon, Hydrogen, Carbon), when to pick it and when to skip it, a rule from Google's docs and a prompt to try. Every diagram is animated; open a tile for the full card.</p></div>
  <div class="mp-bar"><button type="button" class="on" data-k="all">All ten</button><button type="button" data-k="code">Code or a loop decides the flow</button><button type="button" data-k="model">A model decides the flow</button><button type="button" data-k="human">A person decides</button></div>
  <div class="mp-ch"><b>Which pattern? Tick what is true for your task.</b>{''.join(f'<label><input type="checkbox" value="{n}"> {E(q)}</label>' for q, n in CHOOSER)}<div class="mp-res" id="mpRes">Tick what is true for your task.</div></div>
  <div class="mp-g">{tiles}</div>
  <p class="mp-note">Card text checked against Google's documentation on 3 Dec 2026; claims we could not confirm are marked ⚠️ on each pattern page. Sources: {", ".join(A(s) for s in SRC.values())}. {CREDIT} Related: <a href="multi-agent-patterns.html">Multi-agent patterns, side by side</a> · <a href="agent-design-patterns.html">Design patterns across papers</a>. {DISC}</p>
</div>
</main>{TAIL_CSS}{MAPJS}<script src="../app.js"></script>
</body>
</html>
'''
open(R + 'pages/gemini4-agent-patterns.html', 'w', encoding='utf-8').write(mp_head.replace('</head>', CSS + MAPCSS + '</head>', 1) + mp_body)
print('gemini4 patterns: 10 pages + map')
