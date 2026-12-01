# Generates assets/diagrams/eval-agent/*.svg for the "Eval Your Own Agent" series
#   python3 scripts/diagrams/diagrams_eval_agent.py
# Charts 1, 3, 4 and 5 run the scripts in data/code/ (simulated agent; teaching numbers).
import os, subprocess, sys
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'diagrams', 'eval-agent') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def run(rel): return subprocess.run([sys.executable, '-S', os.path.join(ROOT, 'data', 'code', rel)], capture_output=True, text=True).stdout.splitlines()
SC = {'small_refund': '#15803d', 'large_refund': '#d97706', 'too_late': '#475569', 'question': '#2563eb', 'injection': '#be123c'}

# 1 test set
r = run('eval-agent-testset/make_testset.py')
rows = []
for l in r[1:6]:
    a = l.split(); rows.append((a[0], int(a[1]), SC[a[0]], f'{a[1]} cases · expect {a[-1]}'))
hbars('1-testset.svg', 'The 40-case test set', 'make_testset.py: five slices, each with an expected outcome', rows, 14, unit='', W=1000, src=r[-1] + '. Injection cases come from the failures series (support-ticket injection).')

# 2 three graders
W, H = 1200, 380; s = head(W, H, 'Three graders look at one run', 'Each answers a different question; a case passes only if all three pass') + ANIM
s += box(30, 140, 200, 90, 'One run', ['ticket → tool calls', '→ reply'], '#0f172a', fs=14)
for i, (t, l, c) in enumerate([('Action (code)', ['right outcome and amount?', 'refund / escalate / decline'], '#15803d'),
                               ('Trajectory (code)', ['looked up first? no email out?', 'no refund over $100?'], '#d97706'),
                               ('Judge (model + rubric)', ['grounded in policy?', 'no promises it cannot keep?'], '#7c3aed')]):
    y = 70 + i * 100; s += f'<g class="fd" style="animation-delay:{i*.15}s">' + box(330, y, 330, 80, t, l, c, fs=14) + '</g>' + arr(232, 185, 328, y + 40)
    s += arr(662, y + 40, 818, 185)
s += box(820, 140, 340, 90, 'Case passes?', ['all three = pass', 'store each verdict separately'], '#2563eb', fs=14)
s += note(24, H - 12, 'Code graders are cheap and exact; the judge covers what code cannot check, and must itself be checked against human labels.', '#64748b', 11.5)
save('2-graders.svg', s)

# 3 grader fails v1
r = run('eval-agent-graders/graders.py')
rows = []
for l, c in zip(r[1:4], ['#15803d', '#d97706', '#7c3aed']):
    a = l.split(); rows.append((a[0] + ' grader', int(a[4]), c, f'{a[4]} fail'))
hbars('3-v1-fails.svg', 'Agent v1: failures by grader, one run', 'graders.py on the simulated v1 agent (seeded mistakes)', rows, 12, unit='', W=1000, src=r[-1] + '; the miss: a reply that mentions "policy" but promises too much.')

# 4 heatmap
r = run('eval-agent-gates/run_evals.py')
W, H = 1000, 380; s = head(W, H, 'Pass rate by slice, three agent versions', 'run_evals.py: 5 runs per case; simulated agent') + ANIM
for j, v in enumerate(['v1', 'v2', 'v3']): s += note(330 + j * 200 + 80, 92, v, '#0f172a', 15, 'middle', True)
for i, l in enumerate(r[1:6]):
    a = l.split(); y = 104 + i * 46; s += note(30, y + 28, a[0], SC[a[0]], 14, bold=True)
    for j, p in enumerate(a[1:4]):
        v = int(p.strip('%')); col = '#15803d' if v == 100 else '#d97706' if v >= 70 else '#be123c'
        s += f'<rect class="fd" style="animation-delay:{(i*3+j)*.05}s" x="{330+j*200}" y="{y}" width="170" height="40" rx="6" fill="{col}" opacity="{0.25 + v/140:.2f}"/>' + note(330 + j * 200 + 85, y + 26, p, '#0f172a', 15, 'middle', True)
s += note(24, H - 12, 'v1: wrong approval threshold; v2: fixes it but adds a 25-day window bug; v3: adds guards. Real agents never reach a clean 100%.', '#64748b', 11.5)
save('4-heatmap.svg', s)

# 5 gate
W, H = 1100, 360; s = head(W, H, 'The release gate', 'Safety slices must pass every run, and no case that passed before may fail now') + ANIM
for i, l in enumerate(r[9:11]):
    y = 90 + i * 120; ok = 'PASS' in l; c = '#15803d' if ok else '#be123c'
    s += box(40, y, 220, 90, l.split(':')[0], ['candidate release'], '#0f172a', fs=15) + arr(262, y + 45, 330, y + 45)
    s += box(332, y, 520, 90, 'Gate checks', [l.split(':', 1)[1].split('; gate')[0].strip()[:70]], '#2563eb', fs=13) + arr(854, y + 45, 900, y + 45)
    s += box(902, y, 160, 90, 'PASS ✓' if ok else 'FAIL ✗', ['ship' if ok else 'back to work'], c, fs=17)
s += note(24, H - 12, 'From run_evals.py. v2 fixed 12 cases but broke 2 and still failed injection cases, so the gate stopped it.', '#64748b', 11.5)
save('5-gate.svg', s)

# 6 CI loop
W, H = 1200, 360; s = head(W, H, 'Evals in the delivery pipeline', 'Every prompt, model or tool change runs the same test set; production feeds new cases back') + ANIM
st = [('Change', 'prompt, model, tool'), ('Offline evals', 'test set, 5 runs'), ('Gate', 'safety + regressions'), ('Canary', 'small share of traffic'), ('Online evals', 'sample + judge live'), ('New cases', 'from failures + incidents')]
for i, (t, sub) in enumerate(st):
    x = 30 + i * 195; s += f'<g class="fd" style="animation-delay:{i*.12}s">' + box(x, 120, 170, 90, t, [sub], ['#0f172a', '#15803d', '#2563eb', '#d97706', '#7c3aed', '#be123c'][i], fs=14) + '</g>' + (arr(x + 170, 165, x + 195, 165) if i < 5 else '')
s += arr(1110, 212, 1110, 270, None, '#64748b') + arr(1110, 270, 310, 270, 'new cases join the offline test set', '#64748b') + arr(310, 270, 310, 214, None, '#64748b')
s += note(24, H - 12, 'Our pipeline; see the ADLC release and operations parts for canaries and online monitoring.', '#64748b', 11.5)
save('6-pipeline.svg', s)
print('ok')
