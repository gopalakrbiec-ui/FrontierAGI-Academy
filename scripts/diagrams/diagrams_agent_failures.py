# Generates assets/diagrams/agent-failures/*.svg for the "Agent Failures, Case by Case" series
#   python3 scripts/diagrams/diagrams_agent_failures.py
# Incidents come from data/agent-incidents.json; charts 4 and 5 run the scripts in data/code/.
import os, subprocess, sys, json
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'diagrams', 'agent-failures') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def run(rel): return subprocess.run([sys.executable, '-S', os.path.join(ROOT, 'data', 'code', rel)], capture_output=True, text=True).stdout.splitlines()
D = json.load(open(os.path.join(ROOT, 'data', 'agent-incidents.json')))['items']
TC = {'answer': '#d97706', 'inject': '#7c3aed', 'destroy': '#be123c', 'supply': '#0f172a'}
TL = {'answer': 'Wrong answer with consequences', 'inject': 'Prompt injection / manipulation', 'destroy': 'Destructive action', 'supply': 'Supply chain'}

# 1 timeline (vertical list)
W, H = 1100, 150 + len(D) * 32; s = head(W, H, 'Fourteen public agent incidents, 2023–2026', 'One row per incident, oldest first, coloured by type; ⚠️ = user report, not independently verified') + ANIM
for j, (t, c) in enumerate(TC.items()):
    s += f'<circle cx="{34+j*270}" cy="84" r="7" fill="{c}"/>' + note(46 + j * 270, 89, TL[t], '#0f172a', 12.5)
s += f'<line x1="140" y1="104" x2="140" y2="{H-40}" stroke="#cbd5e1" stroke-width="2"/>'
for i, d in enumerate(D):
    y = 120 + i * 32; c = TC[d['type']]
    s += f'<g class="fd" style="animation-delay:{i*.07}s">' + note(124, y + 5, d['date'], '#475569', 12.5, 'end', True) + f'<circle cx="140" cy="{y}" r="7" fill="{c}"/>' + note(160, y + 5, d['title'] + (' ⚠️' if '⚠️' in d['who'] else ''), '#0f172a', 13, bold=True) + note(1080, y + 5, d['layer'], c, 11.5, 'end') + '</g>'
s += note(24, H - 12, 'Right column: the stack layer where the main fix belongs (our reading). Sources in data/agent-incidents.json.', '#64748b', 11.5)
save('1-timeline.svg', s)

# 2 lethal trifecta
W, H = 1100, 510; s = head(W, H, 'The lethal trifecta', 'Private data + untrusted content + a way to send data out (Simon Willison, June 2025). The leak incidents had all three.') + ANIM
for (cx, cy, t, c) in [(430, 210, 'Private data', '#1d4ed8'), (670, 210, 'Untrusted content', '#7c3aed'), (550, 330, 'A way out', '#be123c')]:
    s += f'<circle class="fd" cx="{cx}" cy="{cy}" r="125" fill="{c}" opacity=".14" stroke="{c}" stroke-width="2"/>' + note(cx + (-50 if cx < 550 else 50 if cx > 550 else 0), cy + (-70 if cy < 300 else 95), t, c, 15, 'middle', True)
s += note(550, 255, 'GitHub MCP', '#0f172a', 13, 'middle', True) + note(550, 273, 'EchoLeak', '#0f172a', 13, 'middle', True) + note(550, 291, 'Supabase MCP', '#0f172a', 13, 'middle', True)
for i, (t, sub) in enumerate([('Private data', 'private repos, mailbox, database tokens'), ('Untrusted content', 'public issue, inbound email, support ticket'), ('A way out', 'public PR, outbound link/image, ticket reply')]):
    s += note(860, 140 + i * 60, t, '#0f172a', 13, bold=True) + note(860, 158 + i * 60, sub, '#475569', 11.5)
s += note(24, H - 12, 'Remove any one circle and these attacks stop working (our reading of the three write-ups).', '#64748b', 11.5)
save('2-trifecta.svg', s)

# 3 layer counts
from collections import Counter
cnt = Counter(d['layer'] for d in D)
LC = {'L4 context': '#0d9488', 'L5 tools': '#2563eb', 'L6 policy': '#d97706', 'L7 execution': '#be123c', 'L8 model': '#475569'}
hbars('3-layers.svg', 'Where the main fix belongs, by stack layer', 'Count of the 14 incidents; layers from our eight-layer reference stack (our reading)', [(k, cnt[k], LC[k], str(cnt[k])) for k in LC], max(cnt.values()) + 1, unit='', W=1000, src='L4 context = what the model sees; L5 tools; L6 policy & safety; L7 execution (where commands run); L8 model.')

# 4 guard replay
r = run('agent-failures-destructive/guard_replay.py')
a = r[1:10]; b = r[12:21]
W, H = 1200, 470; s = head(W, H, 'One toy session, replayed with and without guards', 'guard_replay.py: four guards (read-only production, project folder only, no outbound network, approval for irreversible steps)') + ANIM
s += note(40, 92, 'No guards', '#be123c', 15, bold=True) + note(640, 92, 'All four guards', '#15803d', 15, bold=True)
for i in range(9):
    cmd = a[i][:38].strip(); res = b[i][38:].strip()
    y = 112 + i * 32
    s += f'<rect x="40" y="{y}" width="540" height="26" rx="5" fill="#f8fafc" stroke="#e2e8f0"/>' + note(50, y + 18, cmd, '#0f172a', 12.5) + note(570, y + 18, 'ran', '#be123c' if i >= 4 else '#64748b', 12, 'end', True)
    c = '#15803d' if res == 'ran' else '#be123c' if res.startswith('blocked') else '#d97706'
    s += f'<rect x="640" y="{y}" width="520" height="26" rx="5" fill="#f8fafc" stroke="#e2e8f0"/>' + note(650, y + 18, res, c, 12, bold=True)
s += note(40, H - 48, r[10].strip(), '#be123c', 13, bold=True) + note(640, H - 48, r[21].strip(), '#15803d', 13, bold=True)
s += note(24, H - 12, 'Actions are a made-up composite of the public cases, not a real log.', '#64748b', 11.5)
save('4-guards.svg', s)

# 5 control coverage
r = run('agent-failures-playbook/incident_score.py')
rows = [(l[:32].strip(), int(l.split('stops')[1].split('of')[0]), c, l.split('stops')[1].strip()) for l, c in zip(r[:3], ['#d97706', '#2563eb', '#15803d'])]
hbars('5-coverage.svg', 'How many of the 14 incidents would each design have stopped?', 'incident_score.py; mapping of incident → controls is our reading; the hardened design was built from the list, so 14 of 14 is by construction', rows, 15, unit='', W=1050, src='Most frequent controls: ' + ', '.join(x.split()[0] for x in r[4:9]) + '.')

# 6 incident loop
W, H = 1200, 360; s = head(W, H, 'After an incident: the loop', 'From detection to a permanent control and a new test case (our playbook)') + ANIM
st = [('Detect', 'alerts, users, logs'), ('Contain', 'kill switch, revoke keys'), ('Recover', 'restore from backups'), ('Explain', 'timeline from traces'), ('Fix the control', 'not just the prompt'), ('Add a test', 'replay in the eval set')]
for i, (t, sub) in enumerate(st):
    x = 30 + i * 195; s += f'<g class="fd" style="animation-delay:{i*.12}s">' + box(x, 120, 170, 90, t, [sub], ['#be123c', '#d97706', '#0d9488', '#2563eb', '#7c3aed', '#15803d'][i], fs=14) + '</g>' + (arr(x + 170, 165, x + 195, 165) if i < 5 else '')
s += arr(1110, 212, 1110, 270, None, '#64748b') + arr(1110, 270, 110, 270, 'the next agent release must pass the new test', '#64748b') + arr(110, 270, 110, 214, None, '#64748b')
s += note(24, H - 12, 'Several of the public post-mortems ended with a control change (Replit: dev/prod separation; DataTalks.Club: no auto-execution for Terraform; AWS: token scope).', '#64748b', 11.5)
save('6-loop.svg', s)
print('ok')
