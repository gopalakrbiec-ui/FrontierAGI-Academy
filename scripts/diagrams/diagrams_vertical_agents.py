# Generates assets/diagrams/vertical-agents/*.svg for the "Vertical Agent Companies" series
#   python3 scripts/diagrams/diagrams_vertical_agents.py
# Company figures come from data/agent-companies.json (mostly press and tracker estimates, marked there).
# Charts 4 and 5 run the toy models in data/code/ (example inputs).
import os, subprocess, sys, json
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 timeline')[0]
exec(_src)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'diagrams', 'vertical-agents') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def run(rel): return subprocess.run([sys.executable, '-S', os.path.join(ROOT, 'data', 'code', rel)], capture_output=True, text=True).stdout.splitlines()
D = json.load(open(os.path.join(ROOT, 'data', 'agent-companies.json')))['items']
VC = {'Support': '#be123c', 'Legal': '#1d4ed8', 'Code': '#7c3aed', 'Healthcare': '#0d9488'}

# 1 landscape
W, H = 1200, 470; s = head(W, H, 'Vertical agent companies covered in this series', 'By vertical; position = how much of the work the product does on its own (our reading)') + ANIM
for i, v in enumerate(VC):
    x = 24 + i * 292; s += band(x, 70, 276, 340, v.upper(), VC[v])
    for j, c in enumerate([c for c in D if c[1] == v]):
        lab = {1: 'answers / copilot', 2: 'agent + human', 3: 'sold on outcomes'}[c[2]]
        val = f'${c[3]:g}B valuation ⚠️' if c[3] else 'valuation n/a'
        s += f'<g class="fd" style="animation-delay:{(i*3+j)*.08}s">' + box(x + 16, 108 + j * 96, 244, 80, c[0], [lab, val], VC[v], fs=13) + '</g>'
s += note(24, H - 30, 'Valuations as reported in 2025–26 (press and trackers, unaudited); Cursor’s figure is a reported acquisition price. Details and sources: data/agent-companies.json.', '#64748b', 11.5)
s += note(24, H - 12, 'Many more companies exist in each vertical (sales, finance, insurance, recruiting); we cover ones with sourced figures.', '#64748b', 11.5)
save('1-landscape.svg', s)

# 2 pricing models
W, H = 1200, 310; s = head(W, H, 'Three ways to charge for an agent', 'What the customer pays for, and whose incentive it follows') + ANIM
for i, (t, lines, c) in enumerate([
    ('Per seat', ['$ per person per month', 'Harvey, Abridge, classic SaaS', 'Shrinks if AI replaces people'], '#1d4ed8'),
    ('Per use', ['$ per conversation, task, token or credit', 'Decagon (default), Cursor allowances, Devin', 'Vendor paid even if the agent fails'], '#7c3aed'),
    ('Per outcome', ['$ per resolved ticket or finished job', 'Intercom Fin $0.99, Sierra', 'Vendor carries the risk of failure'], '#be123c')]):
    x = 40 + i * 384; s += f'<g class="fd" style="animation-delay:{i*.15}s">' + box(x, 80, 344, 120, t, lines, c, fs=15) + '</g>'
s += arr(80, 250, 1120, 250, 'risk moves from customer to vendor →', '#334155')
s += note(24, H - 12, 'Examples from company pages and press (Fin: Intercom pricing page; Decagon: its pricing resources; Sierra: secondary ⚠️). Many vendors mix models.', '#64748b', 11.5)
save('2-pricing.svg', s)

# 3 ARR bars
rows = [(c[0], c[5], VC[c[1]], f'${c[5]:g}B ({c[6]}) ⚠️') for c in D if c[5]]
rows.sort(key=lambda r: -r[1])
hbars('3-arr.svg', 'Reported annualised revenue, $ billions', 'Run-rate figures from press and trackers, 2025–26; not audited, different dates', [(a, b, c, d) for a, b, c, d in rows], 4.4, unit='', W=1100, src='Sources per company in data/agent-companies.json. Cursor ≈ 10× the next company; code agents sell to developers who already pay for tools.')
s = open(OUT + '3-arr.svg').read()

# 4 margin from script
r = run('vertical-agents-support/resolution_margin.py'); cost = r[0].split('$')[1]
rows = [l.split() for l in r[2:7]]
W, H = 1100, 400; s = head(W, H, 'Vendor margin per conversation: per-resolution vs per-conversation', f'Toy model (resolution_margin.py): cost ${cost} per conversation, $0.99 per resolution vs $0.60 per conversation') + ANIM
X0, BW = 140, 170
for i, a in enumerate(rows):
    x = X0 + i * BW; m1 = int(a[2].strip('%')); m2 = int(a[4].strip('%'))
    for k, (m, c) in enumerate([(m1, '#be123c'), (m2, '#7c3aed')]):
        h = m * 3.4; s += f'<rect class="gu" style="animation-delay:{i*.12}s" x="{x+k*56}" y="{320-h:.0f}" width="48" height="{h:.0f}" rx="5" fill="{c}"/>' + note(x + k * 56 + 24, 314 - h, f'{m}%', '#0f172a', 12.5, 'middle', True)
    s += note(x + 52, 342, f'{a[0]} resolved', '#0f172a', 13, 'middle', True)
s += f'<rect x="{X0}" y="70" width="14" height="14" fill="#be123c"/>' + note(X0 + 20, 82, 'per resolution ($0.99)', '#0f172a', 12.5) + f'<rect x="{X0+240}" y="70" width="14" height="14" fill="#7c3aed"/>' + note(X0 + 260, 82, 'per conversation ($0.60)', '#0f172a', 12.5)
s += note(24, H - 12, r[-1] + '. Example inputs, not any vendor’s numbers.', '#64748b', 11.5)
save('4-margin.svg', s)

# 5 seat compression from script
r = run('vertical-agents-business/seat_compression.py')
rows = [l.split() for l in r[1:6]]
W, H = 1100, 420; s = head(W, H, 'One customer over five years: seats shrink, outcomes grow', 'Toy model (seat_compression.py): 50,000 tickets a month, $150 per seat, $0.99 per AI resolution') + ANIM
for i, a in enumerate(rows):
    x = 140 + i * 180; seat = int(a[3].strip('$').replace(',', '')); out = int(a[4].strip('$').replace(',', ''))
    for k, (v, c) in enumerate([(seat, '#1d4ed8'), (out, '#be123c')]):
        h = v / 40000 * 260; s += f'<rect class="gu" style="animation-delay:{i*.12}s" x="{x+k*56}" y="{330-h:.0f}" width="48" height="{h:.0f}" rx="5" fill="{c}"/>' + note(x + k * 56 + 24, 324 - h, f'${v/1000:.1f}k', '#0f172a', 12, 'middle', True)
    s += note(x + 52, 352, f'Year {a[0]}: AI {a[1]}', '#0f172a', 13, 'middle', True) + note(x + 52, 370, f'{a[2]} human agents', '#475569', 11.5, 'middle')
s += f'<rect x="140" y="70" width="14" height="14" fill="#1d4ed8"/>' + note(160, 82, 'seat revenue / month', '#0f172a', 12.5) + '<rect x="380" y="70" width="14" height="14" fill="#be123c"/>' + note(400, 82, 'outcome revenue / month', '#0f172a', 12.5)
s += note(24, H - 12, r[-1] + ' (people + software). Example inputs.', '#64748b', 11.5)
save('5-seats.svg', s)

# 6 who owns what
W, H = 1200, 440; s = head(W, H, 'Who owns which layer', 'A vertical agent company sits between a model lab and the customer; labs are moving up') + ANIM
L = [('Customer relationship, contracts, trust', '#0f172a'), ('Workflow, integrations, domain data', '#be123c'), ('Harness: tools, evals, guardrails', '#7c3aed'), ('Model', '#475569')]
for i, (t, c) in enumerate(L):
    y = 76 + i * 80; s += box(300, y, 600, 64, t, None, c, fs=14)
s += box(40, 156, 220, 144, 'Vertical company', ['owns the top three', 'rents the model', 'often multi-model'], '#be123c', fs=14)
s += box(940, 236, 220, 144, 'Model lab', ['owns the model', 'ships its own agents', '(moving up ↑)'], '#475569', fs=14)
s += arr(1050, 232, 1050, 120, 'labs move up', '#475569', dash=True)
s += arr(262, 190, 298, 190)
s += note(24, H - 12, 'Our reading. Harvey describes itself as multi-model (Anthropic, Google DeepMind, OpenAI models) on its blog; the risk of labs moving up is covered in the Market briefs.', '#64748b', 11.5)
save('6-layers.svg', s)
print('ok')
