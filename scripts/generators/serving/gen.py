# Builds one part of "Serving One Model, Step by Step":  python3 scripts/generators/serving/gen.py N
import html, re, subprocess, sys, os
S = os.path.dirname(os.path.abspath(__file__)) + '/'
R = os.path.normpath(S + '../../..') + '/'
E = html.escape
PARTS = [  # (slug, title after "Serving One Model, Part N: ", emoji, built?)
 ('srv-00-one-request', 'One Request, End to End', '🛰️'),
 ('srv-01-model-files', 'The Model on Disk: Files, Parameters and Bytes', '📦'),
 ('srv-02-decode-loop', 'Tokens and the Decode Loop: Why Answers Take Seconds', '🔁'),
 ('srv-03-gpu-roofline', 'GPU Physics: Memory, Bandwidth and the Roofline', '📈'),
 ('srv-04-kv-cache', 'The KV Cache: How Many Users Fit on One GPU', '🧮'),
 ('srv-05-first-server', 'First Server: llama.cpp vs vLLM', '🖥️'),
 ('srv-06-batching', 'Batching and the Scheduler', '🚦'),
 ('srv-07-paged-prefix', 'PagedAttention and Prefix Caching', '🧱'),
 ('srv-08-cheaper', 'Cheaper: Quantisation and Speculative Decoding', '✂️'),
 ('srv-09-many-gpus', 'A Bigger Model on Several GPUs', '🧩'),
 ('srv-10-cluster', 'The Cluster: Routing, Prefill/Decode Split, Autoscaling', '🌐'),
 ('srv-11-production', 'Production: Service Levels, Security, Host or Buy', '🏁'),
 ('srv-12-capstone', 'Capstone: The Whole Design on One Page', '🎓')]
BUILT = 13
exec(open(R + 'scripts/generators/north-star/decks.py').read())
n = int(sys.argv[1]); SLUG, SHORT, EMO = PARTS[n]
TITLE = f'Serving One Model, Part {n}: {SHORT}'
T = open(R + 'blog/computer-use-labs.html').read()
head = T[:T.index('<!-- NAV:END -->') + len('<!-- NAV:END -->')]
head = re.sub(r'<title>.*?</title>', '<title>' + E(TITLE) + ' — FrontierAGI Academy</title>', head, 1)
head = re.sub(r'<!-- SEO:START -->.*?<!-- SEO:END -->\n?', '', head, 1, flags=re.S)
tail_css = T[T.index('</main>') + 7:T.index('<script src="../app.js')].replace('linear-gradient(135deg,#0f172a,#7c3aed 50%,#d97706)', 'linear-gradient(135deg,#0f172a,#4f46e5 50%,#0891b2)')
CSS = open(R + 'scripts/generators/capstone/story.py').read().split("CSS = '''")[1].split("'''")[0]
CSS += open(R + 'scripts/generators/north-star/light_code.css').read() + open(S + 'widgets.css').read() + DECK_CSS
def P(*ps): return ''.join(f'<p>{p}</p>' for p in ps)
def FACT(t, body): return f'<div class="fact"><b class="t">📌 {t}</b> {body}</div>'
def SCEN(body): return f'<div class="wr-box wr-caveat"><b class="l">Scenario (made up)</b>{body}</div>'
def YT(q, a): return f'<details class="yt"><summary>🤔 Your turn: {q}</summary>{P(*a) if isinstance(a, list) else P(a)}</details>'
def TBL(hd, rows): return '<div class="wr-scroll"><table class="as-cmp mini"><tr>' + ''.join(f'<th>{h}</th>' for h in hd) + '</tr>' + ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in r) + '</tr>' for r in rows) + '</table></div>'
def UL(*xs): return '<ul class="mo-pts">' + ''.join(f'<li>{x}</li>' for x in xs) + '</ul>'
def A(u, t): return f'<a href="{u}" target="_blank" rel="noopener">{t}</a>'
def L(s, t): return f'<a href="{s}.html">{t}</a>'
def CODE(h, t): return f'<div class="mo-code"><div class="h"><span>{h}</span><span>example, not executed by us</span></div><pre>{E(t)}</pre></div>'
def RUN(f):
    p = R + f'data/code/{SLUG}/{f}'; src = open(p).read(); out = subprocess.run(['python3', '-I', p], capture_output=True, text=True).stdout
    return f'<div class="mo-code"><div class="h"><span>$ python3 {f}</span><span>data/code/{SLUG}/{f}</span></div><pre>{E(src)}</pre></div><div class="mo-out">$ python3 {f}\n{E(out)}</div>'
def PREDICT(pid, q, opts, right, reveal):
    """Predict, then reveal: the reader commits to a guess before seeing the calculated answer."""
    bs = ''.join(f'<button type="button" data-i="{i}">{E(o)}</button>' for i, o in enumerate(opts))
    return (f'<div class="pr" data-id="{SLUG}:{pid}" data-right="{right}"><b class="pr-t">🎯 Predict first</b><p class="pr-q">{q}</p>'
            f'<div class="pr-o">{bs}</div><div class="pr-r" hidden>{reveal}</div></div>')
def HYP(title, decided, why, alt, change):
    return (f'<div class="hyp"><b class="t">🔶 HYPOTHETICAL DECISION · {title}</b><dl><dt>Decided</dt><dd>{decided}</dd>'
            f'<dt>Why</dt><dd>{why}</dd><dt>A real team might</dt><dd>{alt}</dd><dt>What would change it</dt><dd>{change}</dd></dl></div>')
def REAL(title, cmd, look):
    return f'<details class="real"><summary>🖥️ On a real GPU: {title}</summary>{CODE("shell", cmd)}<p><b>What to look for:</b> {look}</p></details>'
def TRACE(steps):
    items = ''.join(f'<li><span class="tr-i">{e}</span><b>{t}</b><span class="tr-t">{tm}</span><p>{d}</p></li>' for e, t, d, tm in steps)
    return f'<div class="tr"><div class="tr-ctl"><button type="button" class="tr-play">▶ Play</button><button type="button" class="tr-prev">‹</button><button type="button" class="tr-next">›</button><span class="tr-n"></span></div><ol class="tr-l">{items}</ol></div>'
PROG = '<div class="pr-prog"></div>'
# GPU data-sheet figures used by every calculator: name, memory GB, bandwidth GB/s, dense BF16 TFLOP/s
GPUS_JS = "var GPUS=[['RTX 4090',24,1008,165],['L40S',48,864,362],['A100 80GB',80,2039,312],['H100 SXM',80,3350,989]];"
GPU_SRC = ('GPU figures from vendor pages: ' + A('https://www.nvidia.com/en-us/data-center/h100/', 'H100') + ', ' + A('https://www.nvidia.com/en-us/data-center/a100/', 'A100') + ', '
           + A('https://www.nvidia.com/en-us/data-center/l40s/', 'L40S') + ' and the ' + A('https://images.nvidia.com/aem-dam/Solutions/geforce/ada/nvidia-ada-gpu-architecture.pdf', 'Ada architecture whitepaper') + ' (RTX 4090). '
           'BF16 figures are dense (vendors also quote double "with sparsity"); the RTX 4090 figure assumes FP32 accumulation.')
QWEN = 'https://huggingface.co/Qwen/Qwen3-8B'
SCORE_KEYS = ['GPU', 'Requests at once', 'First token', 'Tokens/s per user', '$ per M tokens']
def SCORE(vals, note):
    cells = ''.join(f'<div><span>{k}</span><b>{vals.get(k, "—")}</b></div>' for k in SCORE_KEYS)
    return f'<div class="sb"><b class="sb-t">📊 Corvane scoreboard after Part {n}</b><div class="sb-g">{cells}</div><p>{note}</p></div>'
SEC = []
def sec(i, t, b): SEC.append((i, t, b))
DISC = ('<b>Disclosure:</b> Claude, made by Anthropic, helps write this site. The example model is an open-weight model from Alibaba\'s Qwen team, chosen because its files and licence are public; '
        'we do not recommend one model, GPU or engine over another.')
exec(open(S + f'p{n}.py').read())
ser = ''.join(('<li class="here">' if i == n else '<li>') + f'<span>{e} Part {i}</span> '
              + (f'<b>{E(t)}</b>' if i == n else (f'<a href="{s}.html">{E(t)}</a>' if i < BUILT else f'{E(t)} <i>(coming)</i>')) + '</li>' for i, (s, t, e) in enumerate(PARTS))
SER = ('<div class="wr-box sf-ser"><b class="l">🛰️ Serving One Model, Step by Step · one example, from one request to a production cluster</b><ol>' + ser + '</ol>'
       '<p>Related: <a href="how-llm-inference-works.html">how LLM inference works</a> · <a href="ml-inference-engines.html">the inference engines</a> · '
       '<a href="memory-wall-hbm.html">the memory wall</a> · <a href="ns-insurance-build.html">Corvane\'s triage agent, how it is built</a>.</p></div>')
nav = '<div class="wr-section-nav">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t, _ in SEC) + '</div>'
body = ''.join(f'<h2 id="{i}" class="wr-sec">{k+1}. {E(t)}</h2>\n{b}\n' for k, (i, t, b) in enumerate(SEC))
words = len(re.sub(r'<[^>]+>', ' ', re.sub(r'<pre>.*?</pre>|<div class="mo-out">.*?</div>|<script.*?</script>', '', body, flags=re.S)).split())
main = f'''
<main style="padding-top: 94px;">
  <div class="blog-post-wrap st">
    <div class="blog-breadcrumb"><a href="../index.html">Home</a><span>›</span><a href="../pages/blog.html">Blog</a><span>›</span><span>Serving One Model</span></div>
    <div class="wr-hero cs-hero as-hero sf-hero">
      <span class="wr-badge">Serving One Model · Part {n} of {len(PARTS) - 1} · {EMO} {E(SHORT.split(":")[0])}</span>
      <h1>{E(SHORT)}</h1>
      <p>{HERO}</p>
    </div>
    <div class="blog-meta-row"><div class="blog-author-chip"><div class="blog-author-avatar">FL</div><div><div class="blog-author-name">FrontierAGI Team</div><div class="blog-post-date">December 4, 2026 · {round(words/230)} min read</div></div></div></div>
    <div class="wr-box wr-caveat"><b class="l">⚠️ How to read this</b>Corvane Insurance and its load are made up (🔶). Model facts come from the model's own files; GPU figures are from vendor data sheets.
    Times and throughputs here are <b>calculated</b> from those specifications, as ideal-hardware bounds, not measured; real engines reach a fraction of them, and later parts add what we can source.
    "On a real GPU" boxes show commands we have <b>not run</b>. {DISC}</div>
    {nav}
{body}
{SER}
</main>{tail_css}{DECK_JS if 'class="dk"' in body else ''}<script>{open(S + "widgets.js").read()}</script><script src="../app.js"></script>
</body>
</html>
'''
open(R + 'blog/' + SLUG + '.html', 'w').write(head.replace('</head>', CSS + '</head>', 1) + main)
print(SLUG, 'words', words)
