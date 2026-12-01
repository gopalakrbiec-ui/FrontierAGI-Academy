# Generates assets/diagrams/enterprise-agents/*.svg for the "Agents in the Enterprise" series
#   python3 scripts/diagrams/diagrams_enterprise_agents.py
# Survey figures are from the sources named on each chart; charts 3, 6 and 8 run scripts in data/code/ (example inputs);
# chart 5 reads data/enterprise-agents.json (our reading).
import os, subprocess, sys, json
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
OUT = os.path.join(ROOT, 'assets', 'diagrams', 'enterprise-agents') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')
def run(rel): return subprocess.run([sys.executable, '-S', os.path.join(ROOT, 'data', 'code', rel)], capture_output=True, text=True).stdout.splitlines()

# 1 four tests
W, H = 1200, 340; s = head(W, H, 'Four tests for whether agents can take a workflow', 'Our checklist; the more yes answers, the more of the work an agent can do today') + ANIM
for i, (t, l, c) in enumerate([('Repetitive?', ['many similar cases', 'clear patterns'], '#2563eb'), ('Digital record?', ['inputs and systems', 'reachable by tools'], '#0d9488'),
                               ('Checkable?', ['right answer can be', 'verified cheaply'], '#7c3aed'), ('Error cost bounded?', ['mistakes are caught', 'or reversible'], '#be123c')]):
    x = 30 + i * 292; s += f'<g class="fd" style="animation-delay:{i*.12}s">' + box(x, 90, 260, 120, t, l, c, fs=16) + '</g>'
s += note(30, 260, 'Customer service, invoices and IT tickets pass all four; KYC and claims pass three (errors are costly); strategy and negotiation pass few.', '#0f172a', 13, bold=True)
s += note(24, H - 12, 'Our reading. Compare with the “four tests” in the Software Factory series for coding work.', '#64748b', 11.5)
save('1-four-tests.svg', s)

# 2 adoption
rows = [('Use AI in ≥1 function (2025)', 88, '#94a3b8', 'McKinsey'), ('Experimenting with agents (2025)', 39, '#2563eb', 'McKinsey'),
        ('Scaling an agent somewhere (2025)', 23, '#7c3aed', 'McKinsey'), ('Large orgs scaling agents (2026)', 40, '#7c3aed', 'McKinsey, >$1B revenue'),
        ('Smaller orgs scaling agents (2026)', 22, '#a78bfa', 'McKinsey'), ('Financial firms with agents at scale', 10, '#d97706', 'Accenture via Banking Dive ⚠️'),
        ('Gartner: projects cancelled by 2027', 40, '#be123c', 'Gartner prediction, >40%')]
hbars('2-adoption.svg', 'Adoption: lots of use, little scale', 'Survey and analyst figures, % of organisations (different surveys, not comparable one to one)', rows, 100, unit='%', W=1150, src='McKinsey State of AI 2025 and 2026; Accenture banking survey (secondary); Gartner press release 25 Jun 2025.')

# 3 workflow ROI
r = run('ent-agents-workflows/workflow_roi.py')
rows = []
for l in r[1:7]:
    name = l[:26].strip(); a = l[26:].split(); rows.append((name, int(a[2].strip('%')), '#15803d', f'{a[2]} saving · payback {a[3]} mo'))
hbars('3-roi.svg', 'Monthly cost saving by workflow', 'workflow_roi.py: example inputs ($30/hour loaded cost); not any company’s figures', rows, 70, unit='', W=1100, src=r[-1])

# 4 claims workflow steps
W, H = 1200, 330; s = head(W, H, 'One workflow, step by step: an insurance claim', 'Which steps an agent can do today and which stay with people (our reading)') + ANIM
st = [('Intake', 'read forms, photos', 'A'), ('Check cover', 'policy lookup', 'A'), ('Fraud signals', 'flag, not decide', 'A'), ('Assess', 'estimate, simple cases', 'B'), ('Decide', 'approve / deny', 'H'), ('Pay & notify', 'payment, letter', 'A'), ('Disputes', 'appeals, edge cases', 'H')]
C = {'A': '#15803d', 'B': '#d97706', 'H': '#be123c'}
for i, (t, sub, k) in enumerate(st):
    x = 20 + i * 168; s += f'<g class="fd" style="animation-delay:{i*.1}s">' + box(x, 100, 150, 90, t, [sub], C[k], fs=14) + '</g>' + (arr(x + 152, 145, x + 166, 145) if i < 6 else '')
for j, (k, lab) in enumerate([('A', 'agent does it'), ('B', 'agent drafts, person checks'), ('H', 'person decides')]): s += f'<rect x="{30+j*300}" y="230" width="16" height="16" fill="{C[k]}"/>' + note(54 + j * 300, 243, lab, '#0f172a', 13)
s += note(24, H - 12, 'Regulators and customers expect a named person to own denials and disputes; see the EU AI Act notes in the release article.', '#64748b', 11.5)
save('4-claims.svg', s)

# 5 heatmap
D = json.load(open(os.path.join(ROOT, 'data', 'enterprise-agents.json')))
ind, wf = D['industries'], D['workflows']; cell = {(c['ind'], c['wf']): c for c in D['cells']}
W, H = 1200, 130 + len(ind) * 40; s = head(W, H, 'Where agents can do the work today', 'Industry × workflow, our reading (0 = little, 3 = most of the workflow with checks)') + ANIM
cols = ['#f1f5f9', '#fde68a', '#86efac', '#15803d']
SHORT = ['Service', 'Finance', 'IT', 'Sales', 'HR', 'Legal', 'Operations', 'Research']
for j, (k, n) in enumerate(wf): s += note(250 + j * 118 + 55, 92, SHORT[j], '#0f172a', 12, 'middle', True)
for i, (k, n) in enumerate(ind):
    y = 104 + i * 40; s += note(20, y + 24, n, '#0f172a', 13, bold=True)
    for j, (w, _) in enumerate(wf):
        v = cell[(k, w)]['ready']; s += f'<rect class="fd" style="animation-delay:{(i+j)*.03}s" x="{250+j*118}" y="{y}" width="110" height="34" rx="5" fill="{cols[v]}"/>' + note(250 + j * 118 + 55, y + 22, str(v), '#fff' if v == 3 else '#0f172a', 13, 'middle', True)
s += note(24, H - 12, 'Columns: customer service, finance & back office, IT, sales & marketing, HR, legal & compliance, operations, research. Our judgement, not survey data.', '#64748b', 11.5)
save('5-heatmap.svg', s)

# 6 headcount
r = run('ent-agents-jobs/headcount_model.py')
rows = [l.split() for l in r[1:6]]
W, H = 1100, 430; s = head(W, H, 'A 200-person support team as agents take more tickets', 'headcount_model.py: tickets grow 15% a year; example inputs') + ANIM
for i, a in enumerate(rows):
    x = 120 + i * 190; ppl = int(a[3]); new = int(a[4]); h1 = ppl * 1.05; h2 = new * 1.05
    s += f'<rect class="gu" style="animation-delay:{i*.12}s" x="{x}" y="{350-h1:.0f}" width="80" height="{h1:.0f}" rx="5" fill="#2563eb"/>'
    s += f'<rect class="gu" style="animation-delay:{i*.12+.1}s" x="{x}" y="{350-h1-h2:.0f}" width="80" height="{h2:.0f}" rx="5" fill="#7c3aed"/>' + note(x + 40, 342 - h1 - h2, a[5], '#0f172a', 13, 'middle', True)
    s += note(x + 40, 372, f'Year {a[0]}', '#0f172a', 13, 'middle', True) + note(x + 40, 390, f'agents {a[2]}', '#475569', 11.5, 'middle')
s += '<rect x="120" y="66" width="14" height="14" fill="#2563eb"/>' + note(140, 78, 'people handling tickets', '#0f172a', 12.5) + '<rect x="360" y="66" width="14" height="14" fill="#7c3aed"/>' + note(380, 78, 'new roles: agent ops, evals, escalations', '#0f172a', 12.5)
s += note(24, H - 12, r[-1], '#64748b', 11.5)
save('6-headcount.svg', s)

# 7 company claims timeline
W, H = 1150, 120 + 8 * 36; s = head(W, H, 'What companies have said about agents and jobs', 'Company statements as reported; most are not independently verified ⚠️') + ANIM
EV = [('Feb 2024', 'Klarna: AI assistant does the work of 700 agents', '#be123c'), ('May 2025', 'Klarna: hiring humans again so customers can reach a person', '#15803d'),
      ('May 2025', 'IBM: AI agents took over work of a few hundred HR staff; total headcount up', '#d97706'), ('Jun 2025', 'Gartner: over 40% of agentic projects cancelled by 2027', '#475569'),
      ('Aug 2025', 'Salesforce: support cut from about 9,000 to 5,000', '#be123c'), ('Aug 2025', 'MIT NANDA: 95% of gen-AI pilots show no P&L impact ⚠️', '#475569'),
      ('Dec 2025', 'Accenture: $2.2B advanced-AI bookings in one quarter', '#2563eb'), ('Jan–Jul 2026', 'Indian IT: AI deals rise, headcount flat or down, “AI deflation”', '#d97706')]
s += f'<line x1="128" y1="90" x2="128" y2="{H-40}" stroke="#cbd5e1" stroke-width="2"/>'
for i, (d, t, c) in enumerate(EV):
    y = 96 + i * 36; s += f'<g class="fd" style="animation-delay:{i*.08}s">' + note(110, y + 5, d, '#475569', 12.5, 'end', True) + f'<circle cx="128" cy="{y}" r="7" fill="{c}"/>' + note(146, y + 5, t, '#0f172a', 13, bold=True) + '</g>'
s += note(24, H - 12, 'Sources: company statements via press (Bloomberg, WSJ, podcasts, earnings calls), Gartner, MIT NANDA via Fortune; see each part.', '#64748b', 11.5)
save('7-claims.svg', s)

# 8 opportunity score
r = run('ent-agents-bets/opportunity_score.py')
rows = [(l[:38].strip(), float(l[38:44]), '#7c3aed' if float(l[38:44]) >= 3.5 else '#94a3b8', '') for l in r[:-1]]
hbars('8-opportunity.svg', 'Where the next agent products could be', 'opportunity_score.py: five weighted criteria, scores 1–5 (our judgement)', rows, 5, unit='', W=1100, src=r[-1])

# 9 consulting models
W, H = 1200, 360; s = head(W, H, 'Ways to sell agent services', 'Who does the work and how they are paid (our grouping)') + ANIM
for i, (t, l, c) in enumerate([('Strategy & pilots', ['big consultancies', 'fixed fee, short'], '#2563eb'), ('Build projects', ['systems integrators, boutiques', 'time and materials'], '#0d9488'),
                               ('Managed agent operations', ['run, monitor, improve', 'monthly fee or per task'], '#7c3aed'), ('Outcome contracts', ['paid per result', 'vendor carries risk'], '#be123c')]):
    x = 30 + i * 292; s += f'<g class="fd" style="animation-delay:{i*.12}s">' + box(x, 90, 260, 120, t, l, c, fs=15) + '</g>'
s += arr(60, 260, 1140, 260, 'more recurring revenue, more risk carried by the provider →', '#334155')
s += note(24, H - 12, 'Indian IT firms report shorter AI projects replacing long annuity contracts (Business Today, Jul 2026 ⚠️).', '#64748b', 11.5)
save('9-consulting.svg', s)
print('ok')
