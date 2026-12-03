# Builds a North Star "Build it" lab page from a cell-marked notebook source.
#   python3 scripts/generators/north-star/lab.py ns-banking-lab
# Source: data/code/<slug>/lab.py  (plain Python; runs top to bottom in CI)
#   # %% md                        prose before a cell ("what this cell does"); lines start with "# "
#   # %% code | phase=03 Agent loop | title=Run the loop
#   # %% note                      "what just happened" box after the cell
#   Inside md/note: blank "#" line = new paragraph; "# - " list item; **bold**, `code`, [text](url);
#   "# !fig file.svg | caption"; "# !hyp title | decided | why | alt | change"; "# !try text".
# Writes blog/<slug>.html and data/code/<slug>/lab.ipynb. Saved outputs come from running every
# code cell in one shared namespace, exactly as `python3 lab.py` does in CI.
import html, io, json, os, re, sys, contextlib
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..') + '/'
S = os.path.dirname(os.path.abspath(__file__)) + '/'
E = html.escape
exec(open(S + 'series.py').read())
SLUG = sys.argv[1]
META = {p[0]: p for p in PARTS_ALL}[SLUG]
TITLE, EMO, SHORT = META[1], META[2], META[3]
SRC = R + f'data/code/{SLUG}/lab.py'
PYODIDE = 'https://cdn.jsdelivr.net/pyodide/v0.26.4/full/'
COLAB = f'https://colab.research.google.com/github/gopalakrbiec-ui/FrontierAGI-Academy/blob/claude/trusting-mendel-u9s1oh/data/code/{SLUG}/lab.ipynb'

# ---------- parse ----------
blocks, cur = [], None
for line in open(SRC, encoding='utf-8').read().split('\n'):
    m = re.match(r'# %% (md|code|note|meta)(.*)$', line)
    if m:
        cur = {'kind': m.group(1), 'attrs': dict(re.findall(r'\|\s*(\w+)=([^|]+)', m.group(2))), 'lines': []}
        cur['attrs'] = {k: v.strip() for k, v in cur['attrs'].items()}
        blocks.append(cur)
    elif cur is not None:
        cur['lines'].append(line)
for b in blocks:
    while b['lines'] and not b['lines'][-1].strip():
        b['lines'].pop()
    if b['kind'] != 'code':
        b['text'] = '\n'.join(re.sub(r'^# ?', '', l) for l in b['lines'])
    else:
        b['code'] = '\n'.join(b['lines']).strip('\n')
meta = next((b['text'] for b in blocks if b['kind'] == 'meta'), '')
M = dict(re.findall(r'^(\w+):\s*(.*)$', meta, re.M))

# ---------- run every code cell in one namespace ----------
ns = {'__name__': '__main__'}
for b in blocks:
    if b['kind'] == 'code':
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            exec(compile(b['code'], f'<cell>', 'exec'), ns)
        b['out'] = buf.getvalue().rstrip('\n')

# ---------- mini markdown ----------
def inline(t):
    t = E(t)
    t = re.sub(r'\[([^\]]+)\]\(([^)]+)\)', lambda m: f'<a href="{m.group(2)}"' + ('' if m.group(2).endswith('.html') and '://' not in m.group(2) else ' target="_blank" rel="noopener"') + f'>{m.group(1)}</a>', t)
    t = re.sub(r'\*\*(.+?)\*\*', r'<b>\1</b>', t)
    t = re.sub(r'`([^`]+)`', r'<code>\1</code>', t)
    return t
def md_html(text):
    out, para, items = [], [], []
    def flush():
        if para: out.append('<p>' + inline(' '.join(para)) + '</p>'); para.clear()
        if items: out.append('<ul class="mo-pts">' + ''.join(f'<li>{inline(x)}</li>' for x in items) + '</ul>'); items.clear()
    fence = None
    for l in text.split('\n'):
        s = l.strip()
        if s.startswith('```'):
            if fence is None:
                flush(); fence = [s[3:].strip() or 'sketch']; continue
            out.append(f'<div class="mo-code"><div class="h"><span>{E(fence[0])}</span><span>sketch, not executed</span></div><pre>{E(chr(10).join(fence[1:]))}</pre></div>'); fence = None; continue
        if fence is not None:
            fence.append(l); continue
        if not s:
            flush(); continue
        if s.startswith('!fig '):
            flush(); f, cap = [x.strip() for x in s[5:].split('|', 1)]
            out.append(f'<figure class="bp-fig"><a href="../assets/diagrams/north-star/{f}" target="_blank" rel="noopener"><img src="../assets/diagrams/north-star/{f}" alt="{E(cap)}" loading="lazy"></a><figcaption>{inline(cap)}</figcaption></figure>')
        elif s.startswith('!hyp '):
            flush(); t, d, w, a, c = [x.strip() for x in s[5:].split('|')]
            out.append(f'<div class="hyp"><b class="t">🔶 HYPOTHETICAL DECISION · {inline(t)}</b><dl><dt>Decided</dt><dd>{inline(d)}</dd><dt>Why</dt><dd>{inline(w)}</dd><dt>A real team might</dt><dd>{inline(a)}</dd><dt>What would change it</dt><dd>{inline(c)}</dd></dl></div>')
        elif s.startswith('!try '):
            flush(); out.append(f'<div class="nb-try"><b>✏️ Try this:</b> {inline(s[5:])}</div>')
        elif s.startswith('- '):
            if para: flush()
            items.append(s[2:])
        else:
            if items: flush()
            para.append(s)
    flush()
    return ''.join(out)
def md_plain(text):  # for .ipynb markdown
    lines = []
    for l in text.split('\n'):
        s = l.strip()
        if s.startswith('!fig '):
            f, cap = [x.strip() for x in s[5:].split('|', 1)]
            lines.append(f'![{cap}](https://gopalakrbiec-ui.github.io/FrontierAGI-Academy/assets/diagrams/north-star/{f})')
        elif s.startswith('!hyp '):
            t, d, w, a, c = [x.strip() for x in s[5:].split('|')]
            lines.append(f'> 🔶 **Hypothetical decision · {t}.** Decided: {d} Why: {w} A real team might: {a} What would change it: {c}')
        elif s.startswith('!try '):
            lines.append(f'> ✏️ **Try this:** {s[5:]}')
        else:
            lines.append(re.sub(r'\]\(((?!https?://)[^)]+\.html)\)', r'](https://gopalakrbiec-ui.github.io/FrontierAGI-Academy/blog/\1)', l))
    return '\n'.join(lines)

# ---------- page ----------
body, cells_json, k, sections = [], [], 0, []
for b in blocks:
    if b['kind'] == 'meta':
        continue
    if b['kind'] == 'md':
        h = re.match(r'^## (.+)$', b['text'].split('\n')[0])
        if h:
            k_id = re.sub(r'[^a-z0-9]+', '-', h.group(1).lower()).strip('-')[:40]
            sections.append((k_id, h.group(1)))
            body.append(f'<h2 id="{k_id}" class="wr-sec">{len(sections)}. {E(h.group(1))}</h2>' + md_html('\n'.join(b['text'].split('\n')[1:])))
        else:
            body.append(md_html(b['text']))
    elif b['kind'] == 'note':
        body.append(f'<div class="nb-note"><b class="t">🔎 What just happened</b>{md_html(b["text"])}</div>')
    else:
        k += 1
        ph = b['attrs'].get('phase', ''); tt = b['attrs'].get('title', '')
        cells_json.append(b['code'])
        rows = b['code'].count('\n') + 1
        body.append(f'''<div class="nb-cell" data-i="{k-1}">
  <div class="nb-h"><span class="nb-n">[{k}]</span><span class="nb-t">{E(tt)}</span>{f'<span class="nb-ph">Phase {E(ph)}</span>' if ph else ''}
    <span class="nb-btns"><button type="button" class="nb-run" title="Run this cell (runs earlier cells first if needed)">▶ Run</button><button type="button" class="nb-restore" title="Restore the original code" hidden>↺ Restore</button></span></div>
  <textarea class="nb-code" spellcheck="false" rows="{rows}" aria-label="Code cell {k}">{E(b['code'])}</textarea>
  <div class="mo-out" data-saved="1">{E(b['out']) if b['out'] else '<span class="nb-empty">(no printed output)</span>'}</div>
</div>''')
nb_html = '\n'.join(body)
toc = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in sections) + '</div>'
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<textarea.*?</textarea>|<div class="mo-out".*?</div>', '', nb_html, flags=re.S)).split())
mins = round(words / 230 + k * 0.6)

T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')].replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#0f766e 45%,#1d4ed8)')
CSS = open(R + 'scripts/generators/capstone/story.py').read().split("CSS = '''")[1].split("'''")[0]
CSS += open(S + 'light_code.css').read() + '''<style>
.wr-hero p{color:#e2e8f0}
.hyp{border:1.5px solid #f59e0b;background:#fffbeb;border-radius:12px;padding:12px 16px;margin:16px 0}
.hyp b.t{display:block;color:#92400e;font-size:.86rem;letter-spacing:.3px;margin-bottom:6px}
.hyp dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 12px;margin:0;font-size:.95rem}.hyp dt{font-weight:700;color:#78350f}.hyp dd{margin:0}
@media (max-width:600px){.hyp dl{grid-template-columns:1fr}}
.nb-bar{position:sticky;top:96px;z-index:5;display:flex;flex-wrap:wrap;gap:8px;align-items:center;background:#0f172a;color:#e2e8f0;border-radius:12px;padding:10px 14px;margin:18px 0;font-size:.9rem}
.nb-bar button,.nb-bar a{background:#1e293b;color:#f8fafc;border:1px solid #334155;border-radius:8px;padding:6px 12px;font:600 .85rem system-ui,sans-serif;cursor:pointer;text-decoration:none}
.nb-bar button:hover,.nb-bar a:hover{background:#334155}
@media (max-width:768px){.nb-bar{position:static;padding:8px 10px}.nb-bar button,.nb-bar a{padding:5px 9px;font-size:.8rem}.nb-status{margin-left:0;width:100%}}.nb-status{margin-left:auto;font-size:.82rem;color:#94a3b8}
.nb-cell{border:1px solid #cbd5e1;border-radius:12px;margin:14px 0 8px;overflow:hidden;background:#f8fafc}
.nb-h{display:flex;flex-wrap:wrap;align-items:center;gap:8px;padding:8px 12px;background:#e2e8f0;font:600 .82rem system-ui,sans-serif;color:#0f172a}
.nb-n{color:#64748b;font-family:ui-monospace,monospace}.nb-ph{background:#0f766e;color:#fff;border-radius:999px;padding:2px 9px;font-size:.72rem}
.nb-btns{margin-left:auto;display:flex;gap:6px}.nb-btns button{border:1px solid #0f766e;background:#fff;color:#0f766e;border-radius:7px;padding:4px 11px;font:700 .8rem system-ui,sans-serif;cursor:pointer}
.nb-btns button.nb-run{background:#0f766e;color:#fff}.nb-btns button:disabled{opacity:.6;cursor:wait}
.nb-code{display:block;width:100%;box-sizing:border-box;border:0;resize:vertical;padding:12px 14px;background:#0b1220;color:#e2e8f0;font:13px/1.5 ui-monospace,SFMono-Regular,Menlo,monospace;tab-size:4;white-space:pre;overflow:auto}
.nb-cell .mo-out{margin:0;border-radius:0;max-height:420px;overflow:auto;white-space:pre;font-size:12.5px}
.nb-cell .mo-out.live{border-left:4px solid #10b981}.nb-cell .mo-out.err{border-left:4px solid #ef4444;color:#fecaca}
.nb-empty{opacity:.6;font-style:italic}
.nb-note{border-left:4px solid #0f766e;background:#f0fdfa;border-radius:8px;padding:10px 14px;margin:8px 0 22px}.nb-note b.t{color:#115e59;display:block;margin-bottom:4px}
.nb-try{background:#eef2ff;border-radius:8px;padding:8px 12px;margin:10px 0;font-size:.95rem}
.nb-q{border:1px solid #cbd5e1;border-radius:10px;padding:10px 14px;margin:10px 0}.nb-q label{display:block;margin:4px 0;cursor:pointer}
.nb-q .fb{display:none;margin-top:6px;font-size:.92rem}.nb-q.done .fb{display:block}
</style>'''
RUNTIME = '''<script>
(function(){
  var SRC = __CELLS__, BASE = '__PYO__', py = null, loading = null, ns = null, upTo = -1;
  var st = document.getElementById('nbStatus');
  function status(t){ if(st) st.textContent = t; }
  function load(){
    if (py) return Promise.resolve(py);
    if (loading) return loading;
    status('Starting Python in your browser… (first time only, ~10 MB)');
    loading = new Promise(function(res, rej){
      var s = document.createElement('script'); s.src = BASE + 'pyodide.js';
      s.onload = function(){ loadPyodide({indexURL: BASE}).then(function(p){ py = p; fresh(); status('Python ready · cells share one session'); res(p); }, rej); };
      s.onerror = function(){ status('Could not load Python (offline or blocked). Saved outputs are shown.'); rej(new Error('load')); };
      document.head.appendChild(s);
    });
    return loading;
  }
  function fresh(){ ns = py.globals.get('dict')(); ns.set('__name__', '__main__'); upTo = -1; }
  function cellEl(i){ return document.querySelector('.nb-cell[data-i="'+i+'"]'); }
  function code(i){ return cellEl(i).querySelector('.nb-code').value; }
  function exec(i){
    var el = cellEl(i), out = el.querySelector('.mo-out'), buf = [];
    py.setStdout({batched: function(t){ buf.push(t); }}); py.setStderr({batched: function(t){ buf.push(t); }});
    try { py.runPython(code(i), {globals: ns}); out.className = 'mo-out live'; out.textContent = buf.join('\\n') || '(no printed output)'; }
    catch(e){ out.className = 'mo-out err'; out.textContent = (buf.join('\\n') + '\\n' + String(e.message || e)).trim(); throw e; }
    finally { upTo = Math.max(upTo, i); }
  }
  function runTo(i, btn){
    if (btn) btn.disabled = true;
    return load().then(function(){
      try { for (var j = upTo + 1; j < i; j++) exec(j); exec(i); status('Ran cell ['+(i+1)+'] · Python ready'); }
      catch(e){ status('Error in a cell — see its output'); }
    }).catch(function(){}).then(function(){ if (btn) btn.disabled = false; });
  }
  document.querySelectorAll('.nb-cell').forEach(function(el){
    var i = +el.getAttribute('data-i'), ta = el.querySelector('.nb-code'), rs = el.querySelector('.nb-restore');
    el.querySelector('.nb-run').addEventListener('click', function(){ runTo(i, this); });
    ta.addEventListener('input', function(){ rs.hidden = ta.value === SRC[i]; ta.style.height = 'auto'; ta.style.height = ta.scrollHeight + 'px'; });
    ta.addEventListener('keydown', function(e){ if (e.key === 'Enter' && e.shiftKey){ e.preventDefault(); runTo(i); } if (e.key === 'Tab'){ e.preventDefault(); var s = ta.selectionStart; ta.value = ta.value.slice(0, s) + '    ' + ta.value.slice(ta.selectionEnd); ta.selectionStart = ta.selectionEnd = s + 4; } });
    rs.addEventListener('click', function(){ ta.value = SRC[i]; rs.hidden = true; });
  });
  var ra = document.getElementById('nbRunAll'), rr = document.getElementById('nbReset');
  if (ra) ra.addEventListener('click', function(){ var b = this; b.disabled = true; load().then(function(){ fresh(); var n = SRC.length; try { for (var j = 0; j < n; j++) exec(j); status('Ran all ' + n + ' cells · Python ready'); } catch(e){ status('Stopped at an error — see the cell output'); } }).catch(function(){}).then(function(){ b.disabled = false; }); });
  if (rr) rr.addEventListener('click', function(){ if (py){ fresh(); } document.querySelectorAll('.nb-cell .mo-out').forEach(function(o){ o.className = 'mo-out'; }); status(py ? 'Session reset · run cells again from the top' : 'Saved outputs shown · press ▶ Run on any cell'); });
  document.querySelectorAll('.nb-q').forEach(function(q){ q.querySelectorAll('input').forEach(function(r){ r.addEventListener('change', function(){ q.classList.add('done'); q.querySelector('.fb').innerHTML = (r.value === q.getAttribute('data-a') ? '✅ ' : '❌ ') + q.getAttribute('data-why'); }); }); });
})();
</script>'''.replace('__CELLS__', json.dumps(cells_json)).replace('__PYO__', PYODIDE)

QUIZ = ''
if M.get('quiz'):
    qs = json.load(open(R + f'data/code/{SLUG}/{M["quiz"]}', encoding='utf-8'))
    QUIZ = '<h2 id="checkpoint" class="wr-sec">Checkpoint: six questions</h2>' + ''.join(
        f'<div class="nb-q" data-a="{q["a"]}" data-why="{E(q["why"])}"><b>{i+1}. {E(q["q"])}</b>' + ''.join(
            f'<label><input type="radio" name="q{i}" value="{j}"> {E(o)}</label>' for j, o in enumerate(q['o'])) + '<div class="fb"></div></div>' for i, q in enumerate(qs))
    sections.append(('checkpoint', 'Checkpoint'))
    toc = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in sections) + '</div>'

DISC = ('<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. The notebook uses no model provider: a scripted stand-in plays the model so every cell runs offline and gives the same answer every time.')
bar = (f'<div class="nb-bar"><button type="button" id="nbRunAll">▶▶ Run all</button><button type="button" id="nbReset">↺ Reset session</button>'
       f'<a href="../data/code/{SLUG}/lab.ipynb" download>⬇ .ipynb</a><a href="{COLAB}" target="_blank" rel="noopener">Open in Colab ↗</a>'
       f'<span class="nb-status" id="nbStatus">Saved outputs shown · press ▶ Run on any cell</span></div>')
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap st">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>North Star Engagements</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">North Star Engagements · Part {part_no(SLUG)} · Build it (runnable notebook)</span>
      <h1>{E(TITLE.split(": ", 1)[1])}</h1>
      <p>{inline(M.get('hero', ''))}</p>
    </div>
    <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 2, 2026 · {mins} min read · {k} runnable cells</div></div></div></div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to use this notebook</b>{inline(M.get('caveat', ''))} Each cell shows the output saved from the last verified run; press <b>▶ Run</b> to run it live in your browser (Python via Pyodide, loaded on first use), edit the code and re-run, or <b>↺ Restore</b> it. Cells share one session, like Jupyter; running a later cell runs the earlier ones first. Shift+Enter runs the cell you are editing. <b>Legend:</b> 🔶 hypothetical decision · ⚠️ secondary source · <i>our reading</i> = judgement. {DISC}</div>
    {toc}
    {bar}
{nb_html}
{QUIZ}
<div class="mo-out">$ python3 lab.py · runs every cell above, top to bottom; CI checks that each cell's output matches what this page shows</div>
{series_box(SLUG, E)}
</main>{tail_css}{RUNTIME}<script src="../app.js"></script>
</body>
</html>
'''
open(R + 'blog/' + SLUG + '.html', 'w', encoding='utf-8').write(head.replace('</head>', CSS + '</head>', 1) + main)

# ---------- .ipynb ----------
nb_cells = []
for b in blocks:
    if b['kind'] == 'meta':
        continue
    if b['kind'] in ('md', 'note'):
        txt = md_plain(b['text'])
        if b['kind'] == 'note':
            txt = '> 🔎 **What just happened.** ' + txt.replace('\n', '\n> ')
        nb_cells.append({'cell_type': 'markdown', 'metadata': {}, 'source': txt.splitlines(True)})
    else:
        nb_cells.append({'cell_type': 'code', 'execution_count': None, 'metadata': {'phase': b['attrs'].get('phase', '')}, 'source': b['code'].splitlines(True),
                         'outputs': ([{'output_type': 'stream', 'name': 'stdout', 'text': (b['out'] + '\n').splitlines(True)}] if b['out'] else [])})
nb = {'nbformat': 4, 'nbformat_minor': 5, 'metadata': {'kernelspec': {'name': 'python3', 'display_name': 'Python 3', 'language': 'python'}, 'language_info': {'name': 'python'}},
      'cells': [{'cell_type': 'markdown', 'metadata': {}, 'source': [f'# {TITLE}\n', '\n', f'FrontierAGI Academy. Web version: https://gopalakrbiec-ui.github.io/FrontierAGI-Academy/blog/{SLUG}.html\n']}] + nb_cells}
for i, c in enumerate(nb['cells']):
    c['id'] = f'c{i:03d}'
open(R + f'data/code/{SLUG}/lab.ipynb', 'w', encoding='utf-8').write(json.dumps(nb, indent=1, ensure_ascii=False) + '\n')
print(SLUG, 'cells', k, 'words', words)
