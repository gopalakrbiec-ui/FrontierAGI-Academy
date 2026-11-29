import html, re, sys, subprocess
R = '/home/user/Claude_Project_3_LLM/'
S = R + 'scripts/generators/enterprise-agents/'
E = html.escape
PARTS = [
 ('ent-agents-map', 'Agents in the Enterprise: Which Work Can Agents Take On?', '🏢'),
 ('ent-agents-workflows', 'Six Workflows, Step by Step: Where Agents Save Money and Where They Don’t', '🔄'),
 ('ent-agents-industries', 'Agents Industry by Industry: Banking, Insurance, Healthcare, Retail and More', '🏭'),
 ('ent-agents-jobs', 'Agents and Jobs: Replace, Reshape or Redeploy?', '👥'),
 ('ent-agents-bets', 'Who Is Betting on Enterprise Agents, and Where the Next Products Are', '🎯'),
 ('ent-agents-consulting', 'Is There Room for AI Consulting? How Firms Buy and Who Gets Paid', '🤝'),
]
n = int(sys.argv[1]); slug, title, emoji = PARTS[n - 1]
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(title) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')]
tail_css = tail_css.replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#1d4ed8 45%,#b45309)')

def fig(f, alt, cap): return f'<figure class="bp-fig"><a href="../assets/diagrams/enterprise-agents/{f}" target="_blank" rel="noopener"><img src="../assets/diagrams/enterprise-agents/{f}" alt="{E(alt)}" loading="lazy"></a><figcaption>{cap} <span class="bp-zoom">Tap to open full size.</span></figcaption></figure>'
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
MAP = '<p class="sf-map"><b>🗺️ Explore it:</b> <a href="../pages/agent-opportunity-map.html">The Agent Opportunity Map</a> shows ten industries × eight workflows, coloured by how much agents can do today, how crowded the vendor market is, or where the next products could be; tap a cell for notes and sources.</p>'
def SER(here):
    rows = ''.join(('<li class="here">' if i + 1 == here else '<li>') + f'<span>{p[2]} Part {i+1}</span> ' + (f'<b>{E(p[1])}</b> (you are here)' if i + 1 == here else f'<a href="{p[0]}.html">{E(p[1])}</a>') + '</li>' for i, p in enumerate(PARTS))
    return f'<div class="wr-box sf-ser"><b class="l">🏢 Agents in the Enterprise · 6 parts</b><ol>{rows}</ol><p>Map: <a href="../pages/agent-opportunity-map.html">The Agent Opportunity Map</a>. Related on this site: <a href="ai-economy-jobs-evidence.html">AI and jobs: the evidence</a>, <a href="ai-economy-adoption-sectors.html">adoption by sector</a>, <a href="vertical-agents-map.html">agents as products</a>, <a href="tech-jobs-consulting-ai.html">consulting and AI</a>, <a href="fde-role-2026.html">the forward deployed engineer</a>.</p></div>'
DISC = '<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. Anthropic sells to enterprises and publishes the Anthropic Economic Index cited on this site; companies discussed here (Salesforce, ServiceNow, Microsoft, Google, Amazon, Accenture and others) are Anthropic partners, investors, customers or competitors. Company figures are their own claims unless stated.'
import json as _j
INC = {d['id']: d for d in _j.load(open(R + 'data/agent-incidents.json'))['items']}
TYPE = {'answer': 'Wrong answer', 'inject': 'Prompt injection', 'destroy': 'Destructive action', 'supply': 'Supply chain'}
def CASE(i):
    d = INC[i]
    return (f'<div class="wr-box"><b class="l">🗂️ Case file · {d["date"]} · {TYPE[d["type"]]} · fix at {d["layer"]}</b>'
            f'<p><b>{E(d["who"])}</b></p>' + tbl(['', ''], [['What happened', E(d['what'])], ['Root cause', E(d['cause'])], ['Fix', E(d['fix'])], ['Cost', E(d['cost'])],
            ['Source', A(d['src'], 'main source') + (' ⚠️ press or secondary' if d['sec'] else ' (primary)')]]) + '</div>')
exec(open(S + f'p{n}.py').read())
import os
if os.path.exists(S + f'x{n}.py'): exec(open(S + f'x{n}.py').read())
SEC.sort(key=lambda x: {'checklist': 1, 'next': 1, 'sources': 2}.get(x[0], 0))
nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<script.*?</script>|<pre>.*?</pre>', '', body, flags=re.S)).split())
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>Agents in the Enterprise</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">Agents in the Enterprise · Part {n} of 6</span>
      <h1>{E(title)}</h1>
      <p>{HERO}</p>
    </div>
    <div class="blog-meta-row">
      <div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">November 29, 2026 · {max(1, round(words/230))} min read</div></div></div>
    </div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this (as of 29 Nov 2026)</b>{CAV} Figures marked ⚠️ come from vendors, press or secondary reports; “our reading” marks judgement; simulations and calculators are our own simple models with example inputs. {DISC}</div>
    {nav}
{body}
{SER(n)}
</main>{tail_css}<script src="../app.js"></script>
{JS}
</body>
</html>
'''
open(R + 'blog/' + slug + '.html', 'w').write(head + main)
print(slug, 'words', words)
