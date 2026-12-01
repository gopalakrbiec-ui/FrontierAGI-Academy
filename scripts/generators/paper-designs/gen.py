# Builds one part of "Agent Design, Paper by Paper":  python3 scripts/generators/paper-designs/gen.py N
import html, re, subprocess, sys, os
R = '/home/user/Claude_Project_3_LLM/'; S = R + 'scripts/generators/paper-designs/'
E = html.escape
PARTS = [
 ('design-macrs', 'Agent Design, Paper by Paper, Part 1: MACRS and the Planner That Chooses the Next Move', '💬'),
 ('design-eureka', 'Agent Design, Paper by Paper, Part 2: Eureka and the Agent That Writes Its Own Reward', '🏆'),
 ('design-chainbuddy', 'Agent Design, Paper by Paper, Part 3: ChainBuddy and the Blank Page Problem', '🧩'),
 ('design-webvoyager', 'Agent Design, Paper by Paper, Part 4: WebVoyager and the Agent That Sees the Web', '🌐'),
 ('design-mulan', 'Agent Design, Paper by Paper, Part 5: MuLan and Building an Image One Object at a Time', '🎨'),
 ('design-openclaw', 'Agent Design, Paper by Paper, Part 6: OpenClaw and the Personal Assistant on Your Own Machine', '🦞'),
 ('design-exercises', 'Agent Design, Paper by Paper, Part 7: Design Exercises — Smart Parking, an AI Hospital and a Review Checklist', '📝'),
]
n = int(sys.argv[1]); SLUG, TITLE, EMO = PARTS[n - 1]
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')].replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#4338ca 45%,#0d9488)')
CSS = open(R + 'scripts/generators/capstone/story.py').read().split("CSS = '''")[1].split("'''")[0]
def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)
def LES(title, body): return f'<div class="dec"><b class="t">💡 {title}</b><div>{body}</div></div>'
def YT(q, a): return f'<details class="yt"><summary>🤔 Your turn: {q}</summary>{P(*a) if isinstance(a, list) else P(a)}</details>'
def FIG(f, alt, cap): return f'<figure class="bp-fig"><a href="../assets/diagrams/paper-designs/{f}" target="_blank" rel="noopener"><img src="../assets/diagrams/paper-designs/{f}" alt="{E(alt)}" loading="lazy"></a><figcaption>{cap} <span class="bp-zoom">Tap to open full size.</span></figcaption></figure>'
def TBL(hd, rows): return '<div class="wr-scroll"><table class="as-cmp mini"><tr>' + ''.join(f'<th>{h}</th>' for h in hd) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
def A(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def L(s, t): return f'<a href="{s}.html">{t}</a>'
def RUN(f):
    p = R + f'data/code/{SLUG}/{f}'; src = open(p).read(); out = subprocess.run(['python3', '-I', p], capture_output=True, text=True).stdout
    return f'<div class="mo-code"><div class="h"><span>$ python3 {f}</span><span>data/code/{SLUG}/{f}</span></div><pre>{E(src)}</pre></div><div class="mo-out">$ python3 {f}\n{E(out)}</div>'
SEC = []
def sec(i, t, b): SEC.append((i, t, b))
MAP = '<p class="sf-map"><b>🗺️ Explore it:</b> <a href="../pages/agent-design-patterns.html">Design Patterns Across Papers</a> lines up all six systems against the patterns they use: planning, reflection, search, multi-agent roles, perception, people in the loop and safety.</p>'
DISC = ('<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. The papers here used OpenAI models (GPT-3.5, GPT-4, GPT-4V) and open models; OpenAI and Anthropic compete. '
        'OpenClaw supports Claude among other models. We summarise each paper from its own text; numbers are the authors\' results under their set-ups, and our toy scripts are simulations, not reproductions.')
exec(open(S + f'p{n}.py').read())
SEC.sort(key=lambda x: {'next': 1, 'sources': 2}.get(x[0], 0))
SER = '<div class="wr-box sf-ser"><b class="l">📚 Agent Design, Paper by Paper · 7 parts</b><ol>' + ''.join(
    ('<li class="here">' if i + 1 == n else '<li>') + f'<span>{p[2]} Part {i+1}</span> ' + (f'<b>{E(p[1].split(": ", 1)[1])}</b>' if i + 1 == n else f'<a href="{p[0]}.html">{E(p[1].split(": ", 1)[1])}</a>') + '</li>' for i, p in enumerate(PARTS)) + \
    '</ol><p>Related: <a href="multi-agent-map.html">multi-agent patterns</a> · <a href="computer-use-map.html">computer-use agents</a> · <a href="capstone-build-one-agent.html">build one agent, end to end</a> · <a href="agent-failures-playbook.html">agent failures</a>.</p></div>'
nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<pre>.*?</pre>|<div class="mo-out">.*?</div>', '', body, flags=re.S)).split())
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap st">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>Agent Design, Paper by Paper</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">Agent Design, Paper by Paper · Part {n} of 7</span>
      <h1>{E(TITLE.split(": ", 1)[1])}</h1>
      <p>{HERO}</p>
    </div>
    <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 1, 2026 · {round(words/230)} min read</div></div></div></div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this</b>{CAV} {DISC}</div>
    {nav}
{body}
{SER}
</main>{tail_css}<script src="../app.js"></script>
</body>
</html>
'''
open(R + 'blog/' + SLUG + '.html', 'w').write(head.replace('</head>', CSS + '</head>', 1) + main)
print(SLUG, 'words', words)
