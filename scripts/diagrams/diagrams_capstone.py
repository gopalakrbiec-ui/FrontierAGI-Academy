# Generates assets/diagrams/capstone/*.svg for the "Build One Agent, End to End" capstone.
#   python3 scripts/diagrams/diagrams_capstone.py
# Charts 2, 4, 5, 6 and 7 run the scripts in data/code/capstone-build-one-agent/ (simulated; example inputs).
import os, subprocess, sys, re
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'diagrams', 'capstone') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def run(rel): return subprocess.run([sys.executable, '-I', os.path.join(ROOT, 'data', 'code', rel)], capture_output=True, text=True).stdout.splitlines()
C = ['#2563eb', '#7c3aed', '#0d9488', '#15803d', '#d97706', '#be123c', '#475569', '#0891b2', '#b45309']

# 1 the track
ST = [('Problem', 'business case'), ('Spec', '40 test cases'), ('Design', 'one agent + tools'), ('Build', 'agent v1'), ('Evaluate', 'v1 → v3, gate'),
      ('Guard', 'limits, approvals'), ('Ship', 'canary, kill switch'), ('Operate', 'traces, cost'), ('Improve', 'incidents → tests')]
W, H = 1240, 300; s = head(W, H, 'Building one agent: nine stages', 'Each stage leaves an artefact the next stage uses') + ANIM
for i, (t, sub) in enumerate(ST):
    x = 24 + i * 135; s += f'<g class="fd" style="animation-delay:{i*.12}s">' + box(x, 100, 120, 90, f'{i+1}. {t}', [sub], C[i], fs=13) + '</g>'
    if i < 8: s += arr(x + 121, 145, x + 134, 145)
for p, (a, b) in enumerate([(0, 1), (2, 3), (4, 4), (5, 6), (7, 8)]):
    x1, x2 = 24 + a * 135, 24 + b * 135 + 120
    s += f'<rect x="{x1}" y="210" width="{x2-x1}" height="26" rx="6" fill="#0f172a0d" stroke="#0f172a"/>' + note((x1 + x2) / 2, 228, f'Group {p+1}', '#0f172a', 12, 'middle', True)
s += note(24, H - 16, 'Our structure for the capstone; every stage links to the series on this site that covers it in depth.', '#64748b', 11.5)
save('1-track.svg', s)

# 2 business case
r = run('capstone-build-one-agent/spec_and_cases.py')
today = int(re.sub(r'[^\d]', '', r[0].split('/')[0])); after = int(re.sub(r'[^\d]', '', r[2].split('/')[0]))
hbars('2-business.svg', 'The business case', 'spec_and_cases.py: 20,000 tickets a month, example inputs', [('Today (people only)', today / 1000, '#475569', f'${today:,} / month'), ('With the agent', after / 1000, '#15803d', f'${after:,} / month')], 70, unit='', W=1000,
      src=r[1] + '; ' + r[3] + '.')

# 3 the loop
W, H = 1100, 360; s = head(W, H, 'Agent v1: the loop', 'One model, three tools, a step limit; the model decides the next action each turn') + ANIM
s += box(30, 140, 190, 80, 'Ticket', ['text + order id'], '#0f172a')
s += box(300, 110, 230, 140, 'Model', ['system prompt + policy', 'tool specs', 'history so far'], '#7c3aed')
s += box(640, 80, 200, 60, 'lookup_order', None, '#0d9488') + box(640, 160, 200, 60, 'refund (≤ $100)', None, '#15803d') + box(640, 240, 200, 60, 'request_approval', None, '#d97706')
s += box(880, 140, 190, 80, 'Reply', ['to the customer'], '#2563eb')
s += arr(222, 180, 298, 180) + arr(532, 150, 638, 110, 'call') + arr(638, 190, 532, 190, 'result') + arr(532, 230, 638, 270) + '<path d="M480 108 C 540 64, 880 64, 960 138" fill="none" stroke="#334155" stroke-width="1.7" marker-end="url(#a)"/>' + note(575, 98, 'done → reply', '#1e293b', 12, 'middle')
s += note(300, 290, 'Stop after 5 steps → hand to a person', '#be123c', 12, bold=True)
s += note(24, H - 16, 'agent_v1.py replaces the LLM with a few rules so the loop runs offline; the structure is what a real SDK gives you.', '#64748b', 11.5)
save('3-loop.svg', s)

# 4 eval
r = run('capstone-build-one-agent/eval_capstone.py')
rows = []
for l, c in zip([x for x in r if x.startswith('v') and 'pass@1' in x], ['#be123c', '#d97706', '#15803d']):
    v = l.split(':')[0]; p = int(re.search(r'pass@1 (\d+)%', l).group(1)); rows.append((f'agent {v}', p, c, ''))
gl = [x for x in r if 'gate' in x]
hbars('4-eval.svg', 'Evaluate: pass@1 on 40 cases, five runs each', 'eval_capstone.py (simulated agent with seeded mistakes)', rows, 100, W=1000, src='v1→v2: gate FAIL (2 regressions); v2→v3: gate PASS. Simulation, not a real model.')

# 5 guards
r = run('capstone-build-one-agent/guard_and_rollout.py')
W, H = 1100, 120 + 5 * 52; s = head(W, H, 'Guard: replaying attacks', 'guard_and_rollout.py: each action is checked in code before it runs') + ANIM
for i, l in enumerate(r[1:6]):
    name, res = l[:46].strip(), l[46:].strip(); y = 80 + i * 52; c = '#15803d' if res == 'allowed' else '#be123c'
    s += note(24, y + 24, name, '#0f172a', 14, bold=True) + f'<rect class="gr" style="animation-delay:{i*.15}s" x="560" y="{y+4}" width="480" height="30" rx="6" fill="{c}1a" stroke="{c}"/>' + note(572, y + 25, res, c, 13, bold=True)
s += note(24, H - 16, 'Code checks do not trust the model: they hold even when an injected note fools it.', '#64748b', 11.5)
save('5-guards.svg', s)

# 6 canary
rows = []
for l in r[7:]:
    d = l.split(':')[0].strip(); v = float(re.search(r'rate ([\d.]+)%', l).group(1)); rows.append((d, v, '#be123c' if 'STOP' in l else '#0891b2', 'STOP' if 'STOP' in l else ''))
hbars('6-canary.svg', 'Ship: canary complaint rate', 'guard_and_rollout.py: new version on 5% of traffic; stop at 2.5× the base rate of 1.0%', rows, 5, W=1000, src='A provider model update on day 5 raises complaints; the stop rule rolls back. Simulated.')

# 7 ops
r = run('capstone-build-one-agent/ops_month.py')
rows = []
for l in [x for x in r if x.strip().startswith('days')]:
    a = l.split(':'); rows.append((a[0].strip(), int(a[1].split()[1]), '#b45309' if int(a[1].split()[1]) > 200 else '#0d9488', f"{int(a[1].split()[1])} flagged"))
hbars('7-ops.svg', 'Operate: tickets flagged by the online judge', 'ops_month.py: a new product line from day 18 is not in the policy text', rows, 500, unit='', W=1000, src=r[0] + '.')
print('ok')

# ---- story version (Dec 2026): architecture growing in six versions, cost chart, approvals swim-lane ----
COMP = [  # x, y, w, h, title, sub, version it appears in, colour
 (20, 250, 150, 70, 'Customer', 'chat · email', 1, '#0f172a'),
 (200, 250, 150, 70, 'Help desk', 'tickets in/out', 1, '#475569'),
 (390, 220, 210, 130, 'Agent loop', 'prompt · policy|3 tools · step limit 5', 1, '#7c3aed'),
 (640, 150, 170, 52, 'lookup_order', None, 1, '#0d9488'),
 (640, 222, 170, 52, 'refund ≤ $100', None, 1, '#15803d'),
 (640, 294, 170, 52, 'request_approval', None, 1, '#d97706'),
 (860, 150, 160, 52, 'Order API', 'service account', 2, '#0d9488'),
 (860, 222, 160, 52, 'Payments API', 'key capped $100', 2, '#15803d'),
 (390, 400, 210, 60, 'LLM gateway', 'spend caps · fallback · logs', 2, '#2563eb'),
 (640, 400, 170, 60, 'Model A', '+ tested fallback B', 2, '#2563eb'),
 (860, 300, 160, 52, 'Secrets vault', 'keys rotated', 2, '#475569'),
 (390, 90, 210, 60, 'Eval suite + CI gate', '40 cases × 5 runs', 3, '#c2410c'),
 (640, 80, 170, 52, 'Guards in code', 'allowlist · amount check', 4, '#be123c'),
 (200, 360, 150, 60, 'Canary + kill switch', '5% → 100%', 5, '#0891b2'),
 (860, 400, 160, 60, 'Traces + dashboard', 'cost · quality', 5, '#0891b2'),
 (1040, 250, 145, 110, 'Online judge', 'flags|→ new test cases', 6, '#b45309'),
]
ARR = [(170, 285, 198, 285, 1), (350, 285, 388, 285, 1), (600, 260, 638, 176, 1), (600, 285, 638, 248, 1), (600, 310, 638, 320, 1),
       (810, 176, 858, 176, 2), (810, 248, 858, 248, 2), (495, 350, 495, 398, 2), (600, 430, 638, 430, 2),
       (495, 150, 495, 218, 3), (725, 132, 725, 148, 4), (275, 360, 275, 322, 5), (810, 430, 858, 430, 5), (1020, 430, 1100, 362, 6), (1050, 290, 1022, 290, 6)]
VT = {1: 'v1 · the first sketch: one agent, three tools', 2: 'v2 · the stack, procured: real APIs, gateway, models, vault',
      3: 'v3 · after the first test run: evaluation gate', 4: 'v4 · after security review: guards in code',
      5: 'v5 · launch: canary, kill switch, traces', 6: 'v6 · handover: online judge and the improvement loop'}
for v in range(1, 7):
    W, H = 1200, 500; s = head(W, H, 'The refund agent, ' + VT[v].split(' · ')[0], VT[v].split(' · ')[1] + '. New parts outlined in bold.') + ANIM
    for x1, y1, x2, y2, av in ARR:
        if av <= v: s += arr(x1, y1, x2, y2)
    for x, y, w, h, t, sub, av, c in COMP:
        if av > v: continue
        b = box(x, y, w, h, t, sub.split('|') if sub else None, c, fs=13)
        if av == v and v > 1: b = b.replace('stroke-width="1.6"', 'stroke-width="3.2"', 1)
        s += f'<g class="fd" style="animation-delay:{(av == v) * .3}s">{b}</g>'
    s += note(24, H - 14, 'Our design for a made-up shop; component names are generic, not product recommendations.', '#64748b', 11.5)
    save(f'a{v}-arch.svg', s)

r = run('capstone-build-one-agent/cost_benefit.py')
rows = []
for l, c in zip(r[1:4], ['#64748b', '#d97706', '#15803d']):
    name = l[:16].strip(); tot = int(l.split('total')[1]); rows.append((name, tot, c, f'${tot:,}k over 3 years'))
hbars('8-tco.svg', 'Three-year cost of three routes', 'cost_benefit.py: build + three years of running, example inputs', rows, 2600, unit='', W=1000, src=r[4].strip() + '; ' + r[5].strip() + '.')

W, H = 1200, 430; s = head(W, H, 'Who signs what, and when', 'Approvals and procurement for the refund agent, weeks 1–6 (made-up engagement)') + ANIM
LANES = [('Engineering', '#7c3aed'), ('Shop IT', '#0d9488'), ('Security & privacy', '#be123c'), ('Legal', '#2563eb'), ('Finance & procurement', '#d97706')]
for i, (n, c) in enumerate(LANES):
    y = 80 + i * 64; s += f'<rect x="20" y="{y}" width="1160" height="56" rx="8" fill="{c}0d" stroke="{c}55"/>' + note(30, y + 33, n, c, 13, bold=True)
for k in range(6): s += note(250 + k * 150, 72, f'Week {k+1}', '#475569', 12, bold=True)
ITEMS = [(0, 1.0, 1.9, 'Model bake-off'), (0, 2.6, 3.9, 'Build v1, tests'), (1, 1.2, 3.0, 'Order + payments API access (9 days)'), (2, 1.5, 2.6, 'Security questionnaire'),
         (2, 3.2, 4.4, 'Privacy review + red team'), (3, 2.0, 3.6, 'Provider DPA + terms'), (3, 4.4, 5.1, 'AI disclosure text'), (4, 1.0, 1.6, 'Budget line'),
         (4, 2.4, 3.4, 'PO + committed spend'), (0, 5.2, 6.0, 'Canary launch')]
for i, (ln, a, b, t) in enumerate(ITEMS):
    y = 80 + ln * 64 + 12; x1 = 250 + (a - 1) * 150; w = (b - a) * 150; c = LANES[ln][1]
    s += f'<rect class="gr" style="animation-delay:{i*.08}s" x="{x1}" y="{y}" width="{w}" height="32" rx="6" fill="{c}" opacity=".85"/>' + note(x1 + 6, y + 21, t, '#ffffff', 11.5, bold=True)
s += note(24, H - 14, 'The critical path ran through IT access and the provider contract, not through engineering. Durations are our illustration.', '#64748b', 11.5)
save('9-approvals.svg', s)
print('story diagrams ok')
