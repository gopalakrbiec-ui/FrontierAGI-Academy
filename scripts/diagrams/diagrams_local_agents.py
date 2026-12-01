# Generates assets/diagrams/local-agents/*.svg for the "On-Device and Open-Weight Agents" series
#   python3 scripts/diagrams/diagrams_local_agents.py
# Chart 1 reads data/model-releases.json; charts 3-5 run the scripts in data/code/ (example inputs).
import os, subprocess, sys, json, collections
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'diagrams', 'local-agents') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def run(rel): return subprocess.run([sys.executable, '-S', os.path.join(ROOT, 'data', 'code', rel)], capture_output=True, text=True).stdout.splitlines()

# 1 open-weight LLM releases per year
M = json.load(open(os.path.join(ROOT, 'data', 'model-releases.json')))['items']
o = [x for x in M if x.get('open') == 1 and 'llm' in x['mod']]
cnt = collections.Counter(x['date'][:4] for x in o)
yrs = [str(y) for y in range(2019, 2027)]
W, H = 1000, 400; s = head(W, H, 'Open-weight language model releases tracked on this site, by year', f'{len(o)} releases in data/model-releases.json marked open weights; 2026 to 18 Nov') + ANIM
mx = max(cnt.values())
for i, y in enumerate(yrs):
    v = cnt.get(y, 0); h = v / mx * 240; x = 80 + i * 110
    s += f'<rect class="gu" style="animation-delay:{i*.08}s" x="{x}" y="{320-h:.0f}" width="70" height="{h:.0f}" rx="6" fill="{"#0d9488" if y < "2025" else "#7c3aed"}"/>' + note(x + 35, 312 - h, str(v), '#0f172a', 14, 'middle', True) + note(x + 35, 342, y, '#475569', 13, 'middle', True)
s += note(24, H - 12, 'Our dataset is hand-curated, not a census; it undercounts small labs and fine-tunes. Labs: Meta, Qwen, DeepSeek, Mistral, Google, Moonshot, NVIDIA, OpenAI and others.', '#64748b', 11.5)
save('1-releases.svg', s)

# 2 three ways
W, H = 1200, 360; s = head(W, H, 'Three places an agent’s model can run', 'Same agent code; the model endpoint changes') + ANIM
for i, (t, l, c) in enumerate([('Frontier API', ['best quality, pay per token', 'data leaves your network', 'no hardware to run'], '#2563eb'),
                               ('Self-hosted open model', ['vLLM / SGLang on your GPUs', 'data stays in your cloud', 'you run and update it'], '#0d9488'),
                               ('On-device', ['Ollama / llama.cpp / MLX', 'works offline, private by default', 'small models, limited memory'], '#7c3aed')]):
    x = 40 + i * 384; s += f'<g class="fd" style="animation-delay:{i*.15}s">' + box(x, 90, 344, 130, t, l, c, fs=15) + '</g>'
s += box(380, 250, 440, 60, 'Agent code (framework, tools, evals)', ['talks to an OpenAI-compatible endpoint'], '#0f172a', fs=13)
for i in range(3): s += arr(600, 248, 212 + i * 384, 222)
s += note(24, H - 12, 'llama.cpp, Ollama, vLLM and SGLang all document OpenAI-compatible servers in their READMEs, so most frameworks can switch by changing a URL.', '#64748b', 11.5)
save('2-three-ways.svg', s)

# 3 memory
r = run('local-agents-running/memory_calc.py')
rows = r[2:6]; W, H = 1100, 460; s = head(W, H, 'Memory for the weights alone, by precision', 'memory_calc.py: generic model shapes; add KV cache and ~10% overhead') + ANIM
cols = ['#be123c', '#d97706', '#15803d']
for i, l in enumerate(rows):
    a = l.split(); y = 90 + i * 72; s += note(30, y + 30, a[0], '#0f172a', 15, bold=True)
    for k in range(3):
        v = float(a[1 + k]); w = v / 140 * 800
        s += f'<rect class="gr" style="animation-delay:{(i*3+k)*.05}s" x="110" y="{y+k*18}" width="{max(w,2):.0f}" height="15" rx="4" fill="{cols[k]}"/>' + note(116 + w, y + k * 18 + 12, f'{v:g} GB', '#0f172a', 11.5)
for k, b in enumerate(['16-bit', '8-bit', '4-bit']): s += f'<rect x="{110+k*130}" y="{H-60}" width="14" height="14" fill="{cols[k]}"/>' + note(130 + k * 130, H - 48, b, '#0f172a', 12.5)
s += note(24, H - 12, 'At 4-bit with a 32k context (weights + cache + 10%): ' + ' / '.join(x.strip().split('->')[0].strip() for x in r[-4:]) + '.', '#64748b', 11.5)
save('3-memory.svg', s)

# 4 constrained
r = run('local-agents-small/constrained.py')
W, H = 1100, 330; s = head(W, H, 'A small model writing a tool call: free vs constrained', 'constrained.py: 1,000 simulated calls; rates are illustrative assumptions') + ANIM
for i, l in enumerate(r[:3]):
    name = l[:15].strip(); nums = [float(x.strip('%')) for x in l.split() if x.endswith('%')]
    y = 90 + i * 60; x = 200; s += note(30, y + 24, name, '#0f172a', 14, bold=True)
    for v, c, lab in zip(nums, ['#15803d', '#be123c', '#d97706'], ['ok', 'bad format', 'wrong content']):
        w = v / 100 * 820; s += f'<rect class="gr" style="animation-delay:{i*.15}s" x="{x:.0f}" y="{y}" width="{w:.0f}" height="34" fill="{c}"/>'
        if w > 60: s += note(x + w / 2, y + 22, f'{v:.0f}%', '#fff', 12.5, 'middle', True)
        x += w
for k, (c, lab) in enumerate(zip(['#15803d', '#be123c', '#d97706'], ['ok', 'bad format', 'wrong content'])): s += f'<rect x="{200+k*170}" y="{H-58}" width="14" height="14" fill="{c}"/>' + note(220 + k * 170, H - 46, lab, '#0f172a', 12.5)
s += note(24, H - 12, r[-1], '#64748b', 11.5)
save('4-constrained.svg', s)

# 5 cost
r = run('local-agents-cost/cost_crossover.py')
rows = [l.split() for l in r[1:6]]
W, H = 1150, 440; s = head(W, H, 'Monthly cost by volume, four ways', 'cost_crossover.py: example prices; log scale') + ANIM
import math
cs = ['#2563eb', '#0d9488', '#be123c', '#7c3aed']; labs = ['frontier API', 'open model via API', 'self-hosted (2 GPUs + ops)', 'on-device (50 users)']
Y = lambda v: 340 - (math.log10(max(v, 10)) - 1) / 5 * 250
for e in range(1, 7): s += f'<line x1="120" y1="{Y(10**e):.0f}" x2="1100" y2="{Y(10**e):.0f}" stroke="#e2e8f0"/>' + note(112, Y(10 ** e) + 4, f'${10**e:,}', '#64748b', 11, 'end')
for k in range(4):
    pts_ = [(180 + i * 220, Y(float(a[1 + k].strip('$').replace(',', '')))) for i, a in enumerate(rows)]
    s += '<polyline fill="none" stroke="%s" stroke-width="3" points="%s"/>' % (cs[k], ' '.join(f'{x:.0f},{y:.0f}' for x, y in pts_))
    s += ''.join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="5" fill="{cs[k]}"/>' for x, y in pts_)
for i, a in enumerate(rows): s += note(180 + i * 220, 362, a[0] + ' tasks', '#0f172a', 12.5, 'middle', True)
for k in range(4): s += f'<rect x="{120+k*250}" y="{H-58}" width="14" height="14" fill="{cs[k]}"/>' + note(140 + k * 250, H - 46, labs[k], '#0f172a', 12.5)
s += note(24, H - 12, r[-2], '#64748b', 11.5)
save('5-cost.svg', s)

# 6 hybrid
W, H = 1200, 380; s = head(W, H, 'A hybrid design: private steps local, hard steps in the cloud', 'Our reference pattern for the refund agent') + ANIM
st = [(30, 'Ticket arrives', ['with customer details'], '#0f172a'), (290, 'Local model', ['classify, extract fields', 'redact names, card numbers'], '#7c3aed'),
      (550, 'Router', ['easy: answer locally', 'hard: send redacted text'], '#d97706'), (810, 'Frontier model', ['reasoning on redacted text', 'no personal data'], '#2563eb')]
for i, (x, t, l, c) in enumerate(st):
    s += f'<g class="fd" style="animation-delay:{i*.12}s">' + box(x, 110, 210, 110, t, l, c, fs=14) + '</g>' + (arr(x + 212, 165, x + 258, 165) if i < 3 else '')
s += box(1060, 110, 120, 110, 'Local tools', ['refund API', 'records'], '#0d9488', fs=13) + arr(1022, 165, 1058, 165)
s += arr(655, 222, 655, 280, None, '#7c3aed', dash=True) + note(665, 300, 'easy cases never leave the device or your network', '#7c3aed', 12.5, bold=True)
s += note(24, H - 12, 'Routing and gateways are covered in the LLM gateway article; redaction can miss things, so test it like any other guardrail.', '#64748b', 11.5)
save('6-hybrid.svg', s)
print('ok')
