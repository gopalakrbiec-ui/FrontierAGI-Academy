# Builds one part of "North Star Engagements":  python3 scripts/generators/north-star/gen.py <slug>  (or a legacy number 0-3)
import html, re, subprocess, sys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..') + '/'
S = os.path.dirname(os.path.abspath(__file__)) + '/'
E = html.escape
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'series.py')).read())
PARTS = [p for p in PARTS_ALL if p[4] in ('decide', 'howbuilt')]
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'decks.py')).read())
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'trace.py')).read())
FILES = {'ns-method': 'p0.py', 'ns-banking': 'p1.py', 'ns-insurance': 'p2.py', 'ns-insurance-build': 'p3.py', 'ns-banking-build': 'p1c.py',
         'ns-healthcare': 'p4.py', 'ns-healthcare-build': 'p5.py',
         'ns-pharma': 'p6.py', 'ns-pharma-build': 'p7.py'}
_arg = sys.argv[1]  # a slug, or a legacy number (0 method, 1 banking, 2 insurance, 3 insurance-build)
if _arg.isdigit(): _arg = ['ns-method', 'ns-banking', 'ns-insurance', 'ns-insurance-build'][int(_arg)]
SLUG, TITLE, EMO, SHORT, KIND = next(p for p in PARTS if p[0] == _arg)
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')].replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#1d4ed8 45%,#ca8a04)')
CSS = open(R + 'scripts/generators/capstone/story.py').read().split("CSS = '''")[1].split("'''")[0]
CSS += DECK_CSS + open(S + 'light_code.css').read() + '''<style>
.hyp{border:1.5px solid #f59e0b;background:#fffbeb;border-radius:12px;padding:12px 16px;margin:16px 0}
.hyp b.t{display:block;color:#92400e;font-size:.86rem;letter-spacing:.3px;margin-bottom:6px}
.hyp dl{display:grid;grid-template-columns:max-content 1fr;gap:4px 12px;margin:0;font-size:.95rem}.hyp dt{font-weight:700;color:#78350f}.hyp dd{margin:0}
@media (max-width:600px){.hyp dl{grid-template-columns:1fr}.hyp dd{margin-bottom:6px}}
.fact{border-left:4px solid #0d9488;background:#f0fdfa;border-radius:8px;padding:10px 14px;margin:14px 0;font-size:.95rem}
.fact b.t{color:#115e59}
.wr-hero p{color:#e2e8f0}
</style>'''
def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)
def LES(title, body): return f'<div class="dec"><b class="t">💡 {title}</b><div>{body}</div></div>'
def HYP(title, decided, why, alt, change):
    return (f'<div class="hyp"><b class="t">🔶 HYPOTHETICAL DECISION · {title}</b><dl><dt>Decided</dt><dd>{decided}</dd>'
            f'<dt>Why</dt><dd>{why}</dd><dt>A real team might</dt><dd>{alt}</dd><dt>What would change it</dt><dd>{change}</dd></dl></div>')
def FACT(t, body): return f'<div class="fact"><b class="t">📌 {t}</b> {body}</div>'
def SCEN(body): return f'<div class="wr-box wr-caveat"><b class="l">Scenario (made up)</b>{body}</div>'
def YT(q, a): return f'<details class="yt"><summary>🤔 Your turn: {q}</summary>{P(*a) if isinstance(a, list) else P(a)}</details>'
def FIG(f, alt, cap): return f'<figure class="bp-fig"><a href="../assets/diagrams/north-star/{f}" target="_blank" rel="noopener"><img src="../assets/diagrams/north-star/{f}" alt="{E(alt)}" loading="lazy"></a><figcaption>{cap} <span class="bp-zoom">Tap to open full size.</span></figcaption></figure>'
def TBL(hd, rows): return '<div class="wr-scroll"><table class="as-cmp mini"><tr>' + ''.join(f'<th>{h}</th>' for h in hd) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
def UL(*xs): return '<ul class="mo-pts">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def A(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def L(s, t): return f'<a href="{s}.html">{t}</a>'
def PG(s, t): return f'<a href="../pages/{s}.html">{t}</a>'
def CODE(h, t): return f'<div class="mo-code"><div class="h"><span>{h}</span><span>example, not executed</span></div><pre>{E(t)}</pre></div>'
def RUN(f):
    p = R + f'data/code/{SLUG}/{f}'; src = open(p).read(); out = subprocess.run(['python3', '-I', p], capture_output=True, text=True).stdout
    return f'<div class="mo-code"><div class="h"><span>$ python3 {f}</span><span>data/code/{SLUG}/{f}</span></div><pre>{E(src)}</pre></div><div class="mo-out">$ python3 {f}\n{E(out)}</div>'
SEC = []
def sec(i, t, b): SEC.append((i, t, b))
DISC = ('<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. Some products named here are built with Anthropic, Google, Microsoft, Amazon or OpenAI models; '
        'Amazon and Google are Anthropic investors. We name vendors only where their own pages or reliable reporting show the product exists, and we do not recommend one over another.')
exec(open(S + FILES[SLUG]).read())
SEC.sort(key=lambda x: {'next': 1, 'sources': 2}.get(x[0], 0))
SER = series_box(SLUG, E)
nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<pre>.*?</pre>|<div class="mo-out">.*?</div>', '', body, flags=re.S)).split())
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap st">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>North Star Engagements</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">North Star Engagements · Part {part_no(SLUG)} · {SHORT} · {'Decide' if KIND == 'decide' else 'How it is built'}</span>
      <h1>{E(TITLE.split(": ", 1)[1])}</h1>
      <p>{HERO}</p>
    </div>
    <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 2, 2026 · {round(words/230)} min read</div></div></div></div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this</b>{CAV} <b>Legend:</b> 🔶 hypothetical decision (ours, for a made-up client) · ⚠️ secondary or unverified source · <i>our reading</i> = judgement · company figures are the company's claims. {DISC}</div>
    {nav}
{body}
{SER}
</main>{tail_css}{DECK_JS if 'class="dk"' in body else ''}<script src="../app.js"></script>
</body>
</html>
'''
open(R + 'blog/' + SLUG + '.html', 'w').write(head.replace('</head>', CSS + '</head>', 1) + main)
print(SLUG, 'words', words)
