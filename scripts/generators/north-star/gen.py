# Builds one part of "North Star Engagements":  python3 scripts/generators/north-star/gen.py N   (N = 0, 1, ...)
import html, re, subprocess, sys, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..') + '/'
S = os.path.dirname(os.path.abspath(__file__)) + '/'
E = html.escape
PARTS = [  # (slug, title, emoji, short label)
 ('ns-method', 'North Star Engagements, Part 0: The Method — From Every Idea to One Funded Agent', '🧭', 'The method'),
 ('ns-banking', 'North Star Engagements, Part 1: Banking — 32 Agentic Ideas, Ranked, and an AML Alert Agent Built in Depth', '🏦', 'Banking'),
]
n = int(sys.argv[1]); SLUG, TITLE, EMO, SHORT = PARTS[n]
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')].replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#1d4ed8 45%,#ca8a04)')
CSS = open(R + 'scripts/generators/capstone/story.py').read().split("CSS = '''")[1].split("'''")[0]
CSS += '''<style>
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
exec(open(S + f'p{n}.py').read())
SEC.sort(key=lambda x: {'next': 1, 'sources': 2}.get(x[0], 0))
SER = '<div class="wr-box sf-ser"><b class="l">🧭 North Star Engagements · industries and functions, one at a time</b><ol>' + ''.join(
    ('<li class="here">' if i == n else '<li>') + f'<span>{p[2]} Part {i}</span> ' + (f'<b>{E(p[1].split(": ", 1)[1])}</b>' if i == n else f'<a href="{p[0]}.html">{E(p[1].split(": ", 1)[1])}</a>') + '</li>' for i, p in enumerate(PARTS)) + \
    '</ol><p>Coming next, one article each: insurance, healthcare, pharma, manufacturing, retail, logistics, energy, telecom, public sector; then finance, legal, procurement, sales, customer service, IT, HR and marketing.</p>' \
    '<p>Related: <a href="fde-engagement.html">inside an FDE engagement</a> · <a href="agentic-blueprint-compared.html">production agent blueprints</a> · <a href="eval-agent-testset.html">eval your own agent</a> · <a href="agent-failures-playbook.html">agent failures</a> · <a href="capstone-build-one-agent.html">capstone: one agent, end to end</a>.</p></div>'
nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<pre>.*?</pre>|<div class="mo-out">.*?</div>', '', body, flags=re.S)).split())
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap st">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>North Star Engagements</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">North Star Engagements · Part {n} · {SHORT}</span>
      <h1>{E(TITLE.split(": ", 1)[1])}</h1>
      <p>{HERO}</p>
    </div>
    <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 2, 2026 · {round(words/230)} min read</div></div></div></div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this</b>{CAV} <b>Legend:</b> 🔶 hypothetical decision (ours, for a made-up client) · ⚠️ secondary or unverified source · <i>our reading</i> = judgement · company figures are the company's claims. {DISC}</div>
    {nav}
{body}
{SER}
</main>{tail_css}<script src="../app.js"></script>
</body>
</html>
'''
open(R + 'blog/' + SLUG + '.html', 'w').write(head.replace('</head>', CSS + '</head>', 1) + main)
print(SLUG, 'words', words)
