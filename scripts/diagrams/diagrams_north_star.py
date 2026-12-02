# Generates assets/diagrams/north-star/*.svg for "North Star Engagements".
#   python3 scripts/diagrams/diagrams_north_star.py
# Harbourline Bank is a made-up client; its volumes in these figures are hypothetical assumptions.
import os
_src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'diagrams_adlc.py')).read().split('# 1 ' + 'timeline')[0]
exec(_src)
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'assets', 'diagrams', 'north-star') + '/'
os.makedirs(OUT, exist_ok=True)
def save(n, s): open(OUT + n, 'w').write(s + '</svg>')

# 1 the method: ten steps in two rows
W, H = 1200, 470
s = head(W, H, 'The North Star method in ten steps', 'Find every idea, rank them openly, then take one all the way to a funded roadmap') + ANIM
STEPS = [('1 Map the field', ['every agentic idea', 'in the value chain'], '#2563eb'), ('2 Score', ['8 criteria, 1–5', 'weights shown'], '#2563eb'),
         ('3 Re-rank', ['3 buyer profiles', 'keep the robust'], '#2563eb'), ('4 Pick one', ['say why #2 lost'], '#7c3aed'),
         ('5 Baseline', ['measure today', 'before any AI'], '#7c3aed'), ('6 North Star', ['one metric', '+ 2–3 guardrails'], '#7c3aed'),
         ('7 Value & cost', ['ranges, P10/P50/P90', 'break-even'], '#0d9488'), ('8 Architecture', ['mapped to a', 'blueprint layer by layer'], '#0d9488'),
         ('9 Proof plan', ['eval set, gates,', 'pilot with control'], '#c2410c'), ('10 Roadmap', ['30/60/90, decision log,', 'kill criteria'], '#c2410c')]
for i, (t, sub, c) in enumerate(STEPS):
    r, k = divmod(i, 5); x = 30 + k * 232; y = 100 + r * 180
    s += f'<g class="fd" style="animation-delay:{i*.08}s">' + box(x, y, 200, 92, t, sub, c, fs=14) + '</g>'
    if k < 4: s += arr(x + 200, y + 46, x + 230, y + 46)
s += arr(1058, 192, 1058, 230, None, '#334155', True) + arr(1058, 230, 130, 230, None, '#334155', True) + arr(130, 230, 130, 278, None, '#334155', True)
s += note(30, 410, 'Steps 1–4 happen in every article of the series; steps 5–10 go deep on the one use case the ranking picks.', '#0f172a', 13, bold=True)
s += note(30, 450, 'Our method, drawn from the FDE engagement pattern on this site and standard business-case practice. 🔶 marks every hypothetical decision in the articles.', '#64748b', 11.5)
save('1-method.svg', s)

# 2 banking ranking (values printed by data/code/ns-banking/rank_usecases.py)
rows = [('F1 AML alert investigation', 80.4, '#7c3aed', '80.4'), ('R5 Staff policy Q&A', 77.2, '#94a3b8', '77.2 (not agentic enough)'),
        ('P1 Payment repair', 73.6, '#0d9488', '73.6'), ('P3 Reconciliation breaks', 73.6, '#0d9488', '73.6'), ('T2 IT incident triage', 73.6, '#0d9488', '73.6'),
        ('K3 Periodic KYC refresh', 73.2, '#2563eb', '73.2'), ('P5 Card disputes', 70.8, '#0d9488', '70.8'), ('S2 RM meeting prep', 70.8, '#2563eb', '70.8'),
        ('S3 Complaint triage', 70.8, '#2563eb', '70.8'), ('K1 Onboarding documents', 70.0, '#2563eb', '70.0')]
hbars('2-banking-ranking.svg', 'Banking: the top 10 of 32 agentic ideas', 'Balanced weights, score 0–100. Scores are our judgement; weights are a hypothetical decision', rows, 100, '',
      src='From data/code/ns-banking/rank_usecases.py. Change the weights and re-run to see what moves.')

# 3 AML alert flow today
W, H = 1200, 400
s = head(W, H, 'How an AML alert is worked today (typical flow)', 'Harbourline Bank volumes are hypothetical; the shape of the flow is standard practice') + ANIM
B = [(20, 150, 170, 80, 'Monitoring rules', ['scenarios + thresholds'], '#334155'), (230, 150, 170, 80, 'Alert queue', ['~180k a year 🔶'], '#c2410c'),
     (440, 150, 200, 80, 'L1 analyst', ['~35 min each 🔶', 'gathers data by hand'], '#7c3aed'), (690, 80, 180, 70, 'Close', ['most alerts'], '#64748b'),
     (690, 220, 180, 70, 'L2 investigation', ['a few percent 🔶'], '#be123c'), (920, 220, 250, 70, 'SAR filed (US)', ['≤30 days from detection'], '#0f172a')]
for i, b in enumerate(B): s += f'<g class="fd" style="animation-delay:{i*.1}s">' + box(*b[:4], b[4], b[5], b[6], fs=13.5) + '</g>'
s += arr(190, 190, 228, 190) + arr(400, 190, 438, 190) + arr(640, 175, 688, 120) + arr(640, 205, 688, 250) + arr(870, 255, 918, 255)
s += note(20, 318, 'Tabs an L1 analyst opens per alert: core banking, KYC file, prior alerts, counterparties, adverse media, notes. That is the time sink.', '#334155', 12.5)
s += note(20, 348, 'Industry sources commonly put the share of alerts that turn out not to be suspicious at 90–95% or more ⚠️ (secondary estimate, see the article).', '#0f172a', 12.5)
s += note(20, 380, 'SAR deadline: 31 CFR 1020.320, 30 calendar days after initial detection (up to 60 if no suspect is identified).', '#64748b', 11.5)
save('3-aml-today.svg', s)

# 4 architecture
W, H = 1200, 600
s = head(W, H, 'The AML alert investigation agent: reference architecture', 'Our design for the made-up client. A person decides every alert; the agent prepares and scores') + ANIM
s += band(20, 80, 250, 470, 'SOURCES (read-only)', '#334155') + band(300, 80, 560, 470, 'AGENT LAYER', '#7c3aed') + band(890, 80, 290, 470, 'PEOPLE & CONTROL', '#c2410c')
src = ['Alert + scenario', 'Core banking txns', 'KYC / CDD file', 'Prior alerts & SARs', 'Counterparty graph', 'Sanctions / PEP lists', 'Adverse media']
for i, t in enumerate(src): s += box(36, 112 + i * 60, 218, 46, t, None, '#334155', fs=13)
s += box(320, 112, 250, 70, 'Tool gateway (MCP)', ['scoped, read-only, logged'], '#2563eb', fs=13)
s += box(320, 212, 250, 90, 'Orchestrator', ['fixed investigation plan', '+ bounded follow-ups'], '#7c3aed', fs=13)
s += box(590, 112, 250, 70, 'Decision model', ['calibrated escalate score'], '#0d9488', fs=13)
s += box(590, 212, 250, 90, 'LLM case writer', ['evidence-linked summary', 'no free claims'], '#7c3aed', fs=13)
s += box(320, 330, 520, 70, 'Evidence store + audit log', ['every fact links to its source record; prompts, versions, outputs kept'], '#0f172a', fs=13)
s += box(320, 425, 520, 90, 'Evals & monitoring', ['golden set from past dispositions · drift · calibration · cost', 'model risk validation (SR 11-7 style)'], '#be123c', fs=13)
s += box(910, 112, 250, 90, 'Analyst workbench', ['fast lane or full review', 'human decides'], '#c2410c', fs=13)
s += box(910, 232, 250, 70, 'QA sampling', ['10% of fast lane 🔶'], '#c2410c', fs=13)
s += box(910, 330, 250, 70, 'L2 + SAR filing', ['unchanged, human-owned'], '#c2410c', fs=13)
s += box(910, 425, 250, 90, 'Model risk & audit', ['independent validation,', 'regulator-ready records'], '#c2410c', fs=13)
s += arr(254, 300, 318, 147) + arr(445, 182, 445, 210) + arr(570, 240, 588, 150) + arr(570, 270, 588, 260) + arr(840, 150, 908, 150) + arr(840, 260, 908, 170)
s += arr(1035, 202, 1035, 230) + arr(1035, 302, 1035, 328) + arr(580, 302, 580, 328)
s += note(20, 585, 'Our design. Layer names match the Production Agent Blueprints series, so each box maps to a Google Cloud, AWS, Azure or open-source component (table in the article).', '#64748b', 11.5)
save('4-aml-architecture.svg', s)

# 5 value tree
W, H = 1200, 430
s = head(W, H, 'Value tree: from the North Star metric to money', 'North Star = alerts cleared per analyst-day, with no rise in missed true positives') + ANIM
s += box(30, 170, 230, 90, 'North Star', ['alerts cleared per', 'analyst-day'], '#7c3aed', fs=14)
D = [('Case-file prep time', ['data gathering by the agent'], 90), ('Fast lane share', ['low-score alerts, shorter review'], 200), ('Rework & QA', ['fewer returns from QA / L2'], 310)]
for i, (t, sub, y) in enumerate(D): s += box(330, y - 20, 260, 76, t, sub, '#2563eb', fs=13) + arr(260, 215, 328, y + 18)
M = [('Analyst-hours freed', ['× loaded cost = $'], 110), ('Backlog & SLA', ['alerts closed within policy'], 230), ('Capacity for growth', ['volume +10%/yr 🔶 without hiring'], 330)]
for i, (t, sub, y) in enumerate(M): s += box(670, y - 20, 250, 76, t, sub, '#0d9488', fs=13)
s += arr(590, 108, 668, 128) + arr(590, 218, 668, 128) + arr(590, 218, 668, 248) + arr(590, 328, 668, 348)
s += box(960, 140, 220, 90, 'Guardrails', ['misses ≤ today', 'QA disagreement ≤ 5% 🔶', 'audit trail 100%'], '#be123c', fs=13)
s += note(30, 410, 'Values in data/code/ns-banking/value_model.py; every input is a hypothetical range for a made-up bank.', '#64748b', 11.5)
save('5-value-tree.svg', s)
print('north-star diagrams written')
