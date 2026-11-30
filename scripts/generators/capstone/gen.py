import html, re, sys, subprocess
R = '/home/user/Claude_Project_3_LLM/'
S = R + 'scripts/generators/capstone/'
E = html.escape
SLUG = 'capstone-build-one-agent'
TITLE = 'Build One Agent, End to End: From a Business Problem to Production'
PARTS = ['From problem to spec', 'Design and build v1', 'Evaluate, fix and pass the gate', 'Guard it and ship it', 'Run it and improve it']
slug, title = SLUG, TITLE
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(title) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')]
tail_css = tail_css.replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#0369a1 45%,#15803d)')

def fig(f, alt, cap): return f'<figure class="bp-fig"><a href="../assets/diagrams/capstone/{f}" target="_blank" rel="noopener"><img src="../assets/diagrams/capstone/{f}" alt="{E(alt)}" loading="lazy"></a><figcaption>{cap} <span class="bp-zoom">Tap to open full size.</span></figcaption></figure>'
def pts(*items):
    s = '<ul class="mo-pts">'
    for it in items:
        if isinstance(it, tuple): s += '<li>' + it[0] + '<ul>' + ''.join('<li>' + x + '</li>' for x in it[1]) + '</ul></li>'
        else: s += '<li>' + it + '</li>'
    return s + '</ul>'
def tbl(hd, rows): return '<div class="wr-scroll"><table class="as-cmp"><tr>' + ''.join('<th>' + h + '</th>' for h in hd) + '</tr>' + ''.join('<tr>' + ''.join('<td>' + c + '</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
def box(label, body, kind='wr-box'): return f'<div class="{kind}"><b class="l">{label}</b>{body}</div>'
def A(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def CODE(h, t, note='example, not executed'): return f'<div class="mo-code"><div class="h"><span>{h}</span><span>{note}</span></div><pre>{E(t)}</pre></div>'
def RUN(slug_, f):
    p = R + f'data/code/{slug_}/{f}'
    src = open(p).read(); out = subprocess.run(['python3', '-I', p], capture_output=True, text=True).stdout
    return f'<div class="mo-code"><div class="h"><span>$ python3 {f}</span><span>data/code/{slug_}/{f}</span></div><pre>{E(src)}</pre></div><div class="mo-out">$ python3 {f}\n{E(out)}</div>'
def RUNX(slug_, f, start, end=None, label='excerpt'):
    p = R + f'data/code/{slug_}/{f}'
    src = open(p).read(); i = src.index(start); j = src.index(end, i) if end else len(src)
    out = subprocess.run(['python3', '-I', p], capture_output=True, text=True).stdout
    return (f'<div class="mo-code"><div class="h"><span>{f} ({label})</span><span>full file: data/code/{slug_}/{f}</span></div><pre>{E(src[i:j].strip())}</pre></div>'
            f'<div class="mo-out">$ python3 {f}\n{E(out)}</div>')
def CODEX(slug_, f, start, end, label):
    src = open(R + f'data/code/{slug_}/{f}').read(); i = src.index(start); j = src.index(end, i)
    return f'<div class="mo-code"><div class="h"><span>{f} ({label})</span><span>data/code/{slug_}/{f}</span></div><pre>{E(src[i:j].strip())}</pre></div>'
SEC = []
def sec(i, t, body): SEC.append((i, t, body))
MAP = ''
def SER(here=None):
    return '<div class="wr-box sf-ser"><b class="l">🏗️ Go deeper on each stage</b><p><a href="ent-agents-workflows.html">workflows and cost</a> · <a href="adlc-requirements-evals.html">requirements and eval sets</a> · <a href="multi-agent-map.html">multi-agent patterns</a> · <a href="context-eng-map.html">context engineering</a> · <a href="eval-agent-testset.html">Eval Your Own Agent</a> · <a href="agent-failures-playbook.html">agent failures</a> · <a href="adlc-release-rollout.html">release and rollout</a> · <a href="adlc-operations-observability.html">operations</a> · <a href="adlc-maintenance-improvement.html">maintenance and improvement</a></p></div>'
DISC = '<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. The capstone uses a fake model so the code runs offline; where we show real SDK snippets they come from several vendors (OpenAI, Google, Anthropic and open-source projects), and the series does not recommend one. The shop, tickets and numbers are made up.'
import json as _j
INC = {d['id']: d for d in _j.load(open(R + 'data/agent-incidents.json'))['items']}
TYPE = {'answer': 'Wrong answer', 'inject': 'Prompt injection', 'destroy': 'Destructive action', 'supply': 'Supply chain'}
def CASE(i):
    d = INC[i]
    return (f'<div class="wr-box"><b class="l">🗂️ Case file · {d["date"]} · {TYPE[d["type"]]} · fix at {d["layer"]}</b>'
            f'<p><b>{E(d["who"])}</b></p>' + tbl(['', ''], [['What happened', E(d['what'])], ['Root cause', E(d['cause'])], ['Fix', E(d['fix'])], ['Cost', E(d['cost'])],
            ['Source', A(d['src'], 'main source') + (' ⚠️ press or secondary' if d['sec'] else ' (primary)')]]) + '</div>')
import os
ALL, SRC, CAVS = [], [], []
for n in range(1, 6):
    SEC.clear()
    exec(open(S + f'p{n}.py').read())
    if os.path.exists(S + f'x{n}.py'): exec(open(S + f'x{n}.py').read())
    CAVS.append(CAV)
    first = True
    for i, t, b in SEC:
        if i == 'next': continue
        if i == 'sources': SRC.append(b); continue
        if i in ('mistakes', 'faq', 'glossary'): t = f'{t} ({PARTS[n-1].lower()})'
        if first: b = f'<div class="wr-box" style="border-left:5px solid #0369a1"><b class="l">Stage group {n} of 5 · {PARTS[n-1]}</b></div>' + b; first = False
        ALL.append((f'p{n}-{i}', t, b))
ALL.append(('sources', 'Sources and related reading', ''.join(SRC)))
SEC[:] = ALL
HERO = 'Section 07 covers every part of an agent in its own series. This article puts them together on one project: a made-up online shop with 20,000 support tickets a month and a refund agent built from the business problem to a running system. Nine stages in five groups (spec, build, evaluate, guard and ship, operate), five runnable scripts, and a link at every stage to the series that goes deeper.'
CAV = 'The shop, tickets and numbers are made up; the agent uses a fake model so every script runs offline, and its pass rates show the method, not any real model’s quality. Costs use example prices; time and team estimates are our reading.'
nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<pre>.*?</pre>', '', body, flags=re.S)).split())
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>Agents in Production</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">Agents in Production · Capstone</span>
      <h1>{E(title)}</h1>
      <p>{HERO}</p>
    </div>
    <div class="blog-meta-row">
      <div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">November 30, 2026 · {max(1, round(words/230))} min read</div></div></div>
    </div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this (as of 30 Nov 2026)</b>{CAV} Figures marked ⚠️ come from vendors, press or secondary reports; “our reading” marks judgement; simulations and calculators are our own simple models with example inputs. {DISC}</div>
    {nav}
{body}
{SER()}
</main>{tail_css}<script src="../app.js"></script>
{JS}
</body>
</html>
'''
open(R + 'blog/' + slug + '.html', 'w').write(head + main)
print(slug, 'words', words)
