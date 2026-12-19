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
# ---------- lab concept diagrams (shared by the "Build it" notebooks) ----------
def simple(name, title, sub, boxes, arrows, foot, W=1200, H=360):
    s = head(W, H, title, sub) + ANIM
    for i, (x, y, w, h, t, lines, c) in enumerate(boxes):
        s += f'<g class="fd" style="animation-delay:{i*.08}s">' + box(x, y, w, h, t, lines, c, fs=13.5) + '</g>'
    for a in arrows:
        s += arr(*a[:4], a[4] if len(a) > 4 else None, a[5] if len(a) > 5 else '#334155', a[6] if len(a) > 6 else False)
    s += note(24, H - 16, foot, '#64748b', 11.5); save(name, s)

simple('lab-1-scripted-model.svg', 'A scripted model: why the lab runs offline', 'Same interface as a real model, canned answers, so every run gives the same output',
 [(30, 120, 220, 90, 'Agent code', ['builds the prompt', 'parses the reply'], '#7c3aed'),
  (330, 70, 300, 80, 'Real model (production)', ['HTTP call, tokens, cost,', 'different answer each time'], '#64748b'),
  (330, 190, 300, 80, 'Scripted model (this lab)', ['looks up a canned reply', 'by task; counts tokens'], '#0f766e'),
  (720, 120, 230, 90, 'Schema check', ['reject malformed JSON', 'before acting on it'], '#c2410c'),
  (1010, 120, 160, 90, 'Next step', ['tool call', 'or answer'], '#0f172a')],
 [(250, 150, 328, 110, None, '#94a3b8', True), (250, 180, 328, 230), (630, 230, 718, 175), (630, 110, 718, 150, None, '#94a3b8', True), (950, 165, 1008, 165)],
 'Swap the scripted model for a real endpoint and nothing else in the agent changes; that is the point of the interface.')

simple('lab-2-gateway.svg', 'The tool gateway: one door, read-only, logged', 'Every tool call goes through one function that checks scope, blocks writes and records the call',
 [(30, 130, 200, 90, 'Agent', ['asks for a tool', 'by name + args'], '#7c3aed'),
  (300, 100, 290, 150, 'Gateway', ['1 tool exists?', '2 scope allows it?', '3 write? → blocked', '4 log call + result'], '#2563eb'),
  (670, 60, 230, 70, 'Read-only tools', ['customer, transactions, …'], '#334155'),
  (670, 160, 230, 70, 'Write tools', ['none in this design'], '#be123c'),
  (670, 260, 230, 60, 'Audit log', ['every call kept'], '#0f172a'),
  (970, 110, 200, 90, 'Approval gate', ['a person approves', 'anything that acts'], '#c2410c')],
 [(230, 175, 298, 175), (590, 140, 668, 95), (590, 180, 668, 195, 'blocked', '#dc2626', True), (590, 220, 668, 290), (900, 195, 968, 160, None, '#94a3b8', True)],
 'Enforced in code and identity permissions, never by asking the model nicely. See the Agent Failures series.')

simple('lab-3-loop.svg', 'Workflow-first loop: a fixed plan, bounded follow-ups', 'The plan is the same for every case; the model may add at most N follow-up steps, then must stop',
 [(30, 130, 180, 80, 'Case arrives', ['alert / invoice / claim'], '#0f172a'),
  (260, 130, 200, 80, 'Fixed plan', ['the same steps', 'every time'], '#2563eb'),
  (510, 130, 200, 80, 'Anything unusual?', ['model decides'], '#7c3aed'),
  (760, 60, 200, 70, 'Follow-up', ['≤ N extra steps'], '#7c3aed'),
  (760, 200, 200, 70, 'Stop', ['budget, done or limit'], '#c2410c'),
  (1010, 130, 160, 80, 'Output', ['case file / draft'], '#0f766e')],
 [(210, 170, 258, 170), (460, 170, 508, 170), (710, 150, 758, 95, 'yes'), (710, 190, 758, 235, 'no'), (860, 130, 860, 198, 'limit hit'), (960, 235, 1008, 180)],
 'Easier to test, explain and validate than an open-ended loop. Most regulated deployments look like this (our reading).')

simple('lab-4-context.svg', 'Context budget: what enters the prompt', 'Raw data is compacted before it reaches the model; the full data stays in the evidence store',
 [(30, 110, 230, 110, 'Raw records', ['5,000 transactions,', 'notes, documents'], '#334155'),
  (330, 110, 230, 110, 'Compaction', ['aggregate, top-N,', 'outliers kept whole'], '#2563eb'),
  (630, 110, 230, 110, 'Prompt', ['within token budget', 'each fact has an id'], '#7c3aed'),
  (930, 50, 240, 80, 'Evidence store', ['full records, by id'], '#0f172a'),
  (930, 190, 240, 80, 'Over budget?', ['fallback: "incomplete,', 'review manually"'], '#be123c')],
 [(260, 165, 328, 165), (560, 165, 628, 165), (260, 140, 928, 90, 'kept in full', '#94a3b8', True), (860, 190, 928, 225)],
 'Compaction is a design decision with a test: the outliers that matter must survive it.')

simple('lab-5-evidence.svg', 'Evidence links: every sentence points at a record', 'A checker drops any sentence whose cited records do not support it, before a person sees the draft',
 [(30, 100, 330, 150, 'Draft summary', ['S1: wires from 3 new payers', '   → txn:771, txn:772, txn:775', 'S2: within expected activity', '   → kyc:C-55#expected', 'S3: linked to a sanctioned firm', '   → (no record)'], '#7c3aed'),
  (440, 120, 260, 110, 'Faithfulness checker', ['cited ids exist?', 'numbers match records?'], '#2563eb'),
  (780, 70, 390, 80, 'Kept: S1, S2', ['shown with clickable evidence'], '#0f766e'),
  (780, 200, 390, 80, 'Dropped: S3', ['unsupported claim, logged for the eval set'], '#be123c')],
 [(360, 175, 438, 175), (700, 155, 778, 110), (700, 195, 778, 240)],
 'This is what makes a closure explainable to an auditor or examiner.')

simple('lab-6-threat.svg', 'Threat model: what bad input could make the agent do', 'Each tool is an entry point; each threat has a control and a test in the notebook',
 [(30, 90, 260, 80, 'Untrusted text', ['news, emails, payment refs'], '#be123c'),
  (30, 200, 260, 80, 'Over-broad data', ['too many records pulled'], '#be123c'),
  (360, 90, 300, 80, 'Injection: "close this case"', ['text never selects tools'], '#c2410c'),
  (360, 200, 300, 80, 'Exfiltration / over-reach', ['scopes + row limits'], '#c2410c'),
  (740, 90, 200, 80, 'Control', ['quote as data only'], '#0f766e'),
  (740, 200, 200, 80, 'Control', ['gateway scope check'], '#0f766e'),
  (1000, 140, 170, 80, 'Test cell', ['proves it holds'], '#0f172a')],
 [(290, 130, 358, 130), (290, 240, 358, 240), (660, 130, 738, 130), (660, 240, 738, 240), (940, 130, 998, 170), (940, 240, 998, 190)],
 'Adapted to the use case in each lab. Real incidents behind these threats: see the Agent Failures series.')

simple('lab-7-gate.svg', 'The release gate: numbers agreed before the run', 'The eval harness prints PASS or FAIL per gate; one FAIL blocks the release',
 [(30, 120, 220, 90, 'Golden set', ['cases with known', 'right answers'], '#334155'),
  (320, 120, 220, 90, 'Run the agent', ['same versions', 'as production'], '#7c3aed'),
  (610, 60, 260, 70, 'Completeness ≥ gate?', [], '#2563eb'), (610, 145, 260, 70, 'Faithfulness ≥ gate?', [], '#2563eb'),
  (610, 230, 260, 70, 'Misses ≤ today?', [], '#2563eb'),
  (950, 120, 220, 90, 'Release decision', ['all PASS → ship', 'any FAIL → fix'], '#0f766e')],
 [(250, 165, 318, 165), (540, 165, 608, 95), (540, 165, 608, 180), (540, 165, 608, 265), (870, 95, 948, 150), (870, 180, 948, 165), (870, 265, 948, 180)],
 'Gates come from the main article\'s proof plan. See Eval Your Own Agent, Part 3.')

simple('lab-8-budget.svg', 'Budgets and fallback: the agent always finishes', 'Steps and tokens are counted per case; hitting a limit produces an honest partial result, never a silent cut',
 [(30, 120, 240, 90, 'Each step', ['+1 step', '+tokens used'], '#7c3aed'),
  (350, 120, 260, 90, 'Within budget?', ['steps ≤ max,', 'tokens ≤ max'], '#2563eb'),
  (690, 60, 230, 70, 'Continue', [], '#0f766e'),
  (690, 190, 230, 80, 'Fallback', ['"incomplete: review', 'manually" + reason'], '#be123c'),
  (990, 120, 180, 90, 'Cost report', ['per case, per day'], '#0f172a')],
 [(270, 165, 348, 165), (610, 150, 688, 95, 'yes'), (610, 185, 688, 230, 'no'), (920, 95, 988, 150), (920, 230, 988, 180)],
 'Cheap-model-first routing and per-case budgets keep inference cost predictable.')
print('lab diagrams written')
# ---------- insurance (Part 2) ----------
rows = [('U1 Submission intake + triage', 84.8, '#7c3aed', '84.8'), ('D1 Broker inbox triage', 77.6, '#0d9488', '77.6'),
        ('O1 Guideline Q&A', 77.2, '#94a3b8', '77.2 (not agentic enough)'), ('P2 Certificates of insurance', 77.2, '#0d9488', '77.2'),
        ('U3 Loss-run extraction', 75.2, '#2563eb', '75.2'), ('C2 Claims triage', 73.6, '#2563eb', '73.6'), ('C6 Subrogation finder', 73.2, '#2563eb', '73.2'),
        ('U2 Risk summary memo', 73.2, '#2563eb', '73.2'), ('U4 Property risk enrichment', 71.6, '#2563eb', '71.6'), ('U6 Renewal re-underwriting', 71.6, '#2563eb', '71.6')]
hbars('ins-1-ranking.svg', 'Insurance: the top 10 of 32 agentic ideas', 'Balanced weights, score 0–100. Scores are our judgement; weights are a hypothetical decision', rows, 100, '',
      src='From data/code/ns-insurance/rank_usecases.py.')

W, H = 1200, 420
s = head(W, H, 'How a commercial submission is handled today (typical flow)', 'Corvane Insurance volumes are hypothetical; the shape of the flow is how industry sources describe it') + ANIM
B = [(20, 140, 180, 90, 'Broker email', ['ACORD forms, SOV,', 'loss runs, emails'], '#334155'), (240, 140, 190, 90, 'Shared inbox', ['~3,400 a month 🔶', 'read in order'], '#c2410c'),
     (470, 140, 210, 90, 'Assistant keys data', ['~55 min each 🔶', 'into the system'], '#7c3aed'), (720, 70, 200, 70, 'Underwriter review', ['appetite, pricing'], '#2563eb'),
     (720, 210, 200, 70, 'Never reviewed in time', ['broker goes elsewhere'], '#be123c'), (960, 70, 220, 70, 'Quote → maybe bound', [], '#0f766e')]
for i, b in enumerate(B): s += f'<g class="fd" style="animation-delay:{i*.1}s">' + box(*b[:4], b[4], b[5], b[6], fs=13.5) + '</g>'
s += arr(200, 185, 238, 185) + arr(430, 185, 468, 185) + arr(680, 170, 718, 110) + arr(680, 200, 718, 245) + arr(920, 105, 958, 105)
s += note(20, 330, 'Industry figures, all ⚠️ secondary: about 8 days average from submission to quote (vendor research); ~13% of underwriter time on data entry (consultancy survey);', '#0f172a', 12)
s += note(20, 350, 'and a widely repeated, unsourced claim that most commercial submissions are never quoted. See the article for the sources and their limits.', '#0f172a', 12)
s += note(20, 400, 'Our drawing. The bottleneck is reading and keying documents before anyone with authority looks at the risk.', '#64748b', 11.5)
save('ins-2-today.svg', s)

W, H = 1200, 600
s = head(W, H, 'The submission intake and triage agent: reference architecture', 'Our design for the made-up insurer. The agent extracts, enriches and ranks; underwriters decide every quote and every decline') + ANIM
s += band(20, 80, 250, 470, 'INPUTS (read-only)', '#334155') + band(300, 80, 560, 470, 'AGENT LAYER', '#7c3aed') + band(890, 80, 290, 470, 'PEOPLE & CONTROL', '#c2410c')
src = ['Broker email + attachments', 'ACORD / application forms', 'Schedule of values (SOV)', 'Loss runs (PDF)', 'Appetite guide + rules', 'Third-party data (hazard, firmo.)', 'Policy & claims history']
for i, t in enumerate(src): s += box(36, 112 + i * 60, 218, 46, t, None, '#334155', fs=12.5)
s += box(320, 112, 250, 70, 'Document reader', ['classify, extract, normalise'], '#2563eb', fs=13)
s += box(590, 112, 250, 70, 'Enrichment tools (MCP)', ['hazard, firmographics, history'], '#2563eb', fs=13)
s += box(320, 212, 250, 90, 'Orchestrator', ['fixed intake plan', '+ bounded follow-ups'], '#7c3aed', fs=13)
s += box(590, 212, 250, 90, 'Appetite + win score', ['calibrated, explained', 'per guideline'], '#0d9488', fs=13)
s += box(320, 330, 520, 70, 'Submission record + evidence', ['every field links to the page and line it came from; versions kept'], '#0f172a', fs=13)
s += box(320, 425, 520, 90, 'Evals & monitoring', ['golden set of past submissions with keyed data · extraction accuracy', 'ranking vs bound outcomes · drift · cost'], '#be123c', fs=13)
s += box(910, 112, 250, 90, 'Underwriter workbench', ['ranked queue, prefilled', 'record, missing-info list'], '#c2410c', fs=13)
s += box(910, 232, 250, 70, 'Broker follow-up', ['drafted, a person sends'], '#c2410c', fs=13)
s += box(910, 330, 250, 70, 'Decline / refer', ['always a person'], '#c2410c', fs=13)
s += box(910, 425, 250, 90, 'Model governance', ['inventory, testing, NAIC', 'bulletin-style program'], '#c2410c', fs=13)
s += arr(254, 300, 318, 147) + arr(570, 147, 588, 147) + arr(445, 182, 445, 210) + arr(570, 257, 588, 257) + arr(840, 257, 908, 157) + arr(580, 302, 580, 328)
s += arr(1035, 202, 1035, 230) + arr(1035, 302, 1035, 328)
s += note(20, 585, 'Our design. Blocks follow the Production Agent Blueprints series, so each maps to a Google Cloud, AWS, Azure or open-source component (table in Part 2b).', '#64748b', 11.5)
save('ins-3-architecture.svg', s)

W, H = 1200, 420
s = head(W, H, 'Value tree: from the North Star to money', 'North Star = in-appetite submissions quoted within 48 hours, with no rise in wrongly declined risks') + ANIM
s += box(30, 170, 240, 90, 'North Star', ['in-appetite submissions', 'quoted within 48 h'], '#7c3aed', fs=14)
D = [('Intake time', ['reading + keying by the agent'], 90), ('Queue order', ['best risks reviewed first'], 200), ('Broker follow-ups', ['missing info asked on day 1'], 310)]
for t, sub, y in D: s += box(340, y - 20, 260, 76, t, sub, '#2563eb', fs=13) + arr(270, 215, 338, y + 18)
M = [('Underwriter hours freed', ['× loaded cost = $'], 110), ('More quotes, sooner', ['higher hit and bind ratio'], 230), ('Margin on extra premium', ['contribution margin 🔶'], 330)]
for t, sub, y in M: s += box(680, y - 20, 250, 76, t, sub, '#0d9488', fs=13)
s += arr(600, 108, 678, 128) + arr(600, 218, 678, 248) + arr(600, 328, 678, 248) + arr(805, 286, 805, 310)
s += box(960, 140, 220, 100, 'Guardrails', ['wrong declines ≤ today', 'extraction errors ≤ 2% 🔶', 'every decline by a person'], '#be123c', fs=13)
s += note(30, 405, 'Values in data/code/ns-insurance/value_model.py; every input is a hypothetical range for a made-up insurer.', '#64748b', 11.5)
save('ins-4-value-tree.svg', s)
print('insurance diagrams written')

# ---------- healthcare (Part 3) ----------
rows = [('R1 Prior authorization agent', 86.8, '#7c3aed', '86.8'), ('R2 Denials and appeals', 82.4, '#0d9488', '82.4'), ('R4 Eligibility and benefits', 80.0, '#0d9488', '80.0'),
        ('O4 Staff policy Q&A', 77.2, '#94a3b8', '77.2 (not agentic enough)'), ('A1 Referral and order intake', 77.2, '#2563eb', '77.2'), ('P1 Medication prior auth', 76.0, '#2563eb', '76.0'),
        ('Q1 Registry abstraction', 76.0, '#2563eb', '76.0'), ('A4 No-show outreach', 75.6, '#2563eb', '75.6'), ('O3 IT service desk', 75.6, '#2563eb', '75.6'), ('D3 CDI query agent', 74.4, '#2563eb', '74.4')]
hbars('hc-1-ranking.svg', 'Healthcare: the top 10 of 32 agentic ideas', 'Balanced weights, score 0–100. Scores are our judgement; clinical-decision ideas rank low on regulatory safety', rows, 100, '',
      src='From data/code/ns-healthcare/rank_usecases.py.')

W, H = 1200, 420
s = head(W, H, 'How a prior authorization is handled today (typical flow)', 'Meridale Health volumes are hypothetical; the shape of the flow is how industry sources describe it') + ANIM
B = [(20, 140, 180, 90, 'Order placed', ['imaging, surgery,', 'specialty drug'], '#334155'), (240, 140, 190, 90, 'Work queue', ['~20,000 a month 🔶', 'worked in order'], '#c2410c'),
     (470, 140, 210, 90, 'Specialist assembles', ['notes, codes, forms', '~30 min each 🔶'], '#7c3aed'), (720, 70, 200, 70, 'Payer decides', ['72 h urgent / 7 days *'], '#2563eb'),
     (720, 210, 200, 70, 'Pended or denied', ['missing documentation'], '#be123c'), (960, 70, 220, 70, 'Care scheduled', [], '#0f766e')]
for i, b in enumerate(B): s += f'<g class="fd" style="animation-delay:{i*.1}s">' + box(*b[:4], b[4], b[5], b[6], fs=13.5) + '</g>'
s += arr(200, 185, 238, 185) + arr(430, 185, 468, 185) + arr(680, 170, 718, 110) + arr(680, 200, 718, 245) + arr(920, 105, 958, 105) + arr(820, 280, 520, 232)
s += note(20, 330, '* CMS-0057-F decision timeframes for impacted payers (Medicare Advantage, Medicaid, CHIP, marketplace plans); commercial plans vary.', '#0f172a', 12)
s += note(20, 350, 'AMA physician survey ⚠️: about 37 prior authorizations per physician per week, 16.4 hours of physician and staff time. See the article for sources.', '#0f172a', 12)
s += note(20, 400, 'Our drawing. The bottleneck is assembling and chasing paperwork before a payer even looks at the request.', '#64748b', 11.5)
save('hc-2-today.svg', s)

W, H = 1200, 600
s = head(W, H, 'The prior authorization agent: reference architecture', 'Our design for the made-up health system. The agent assembles and checks; a specialist submits every request and clinicians own every clinical judgement') + ANIM
s += band(20, 80, 250, 470, 'INPUTS (read-only)', '#334155') + band(300, 80, 560, 470, 'AGENT LAYER', '#7c3aed') + band(890, 80, 290, 470, 'PEOPLE & CONTROL', '#c2410c')
src = ['Orders (EHR)', 'Clinical notes and results', 'Diagnosis + procedure codes', 'Coverage and eligibility', 'Payer criteria and forms', 'Prior requests and denials', 'Payer APIs / portals']
for i, t in enumerate(src): s += box(36, 112 + i * 60, 218, 46, t, None, '#334155', fs=12.5)
s += box(320, 112, 250, 70, 'Requirement check', ['is a PA needed for this payer?'], '#2563eb', fs=13)
s += box(590, 112, 250, 70, 'Evidence finder', ['minimum necessary excerpts'], '#2563eb', fs=13)
s += box(320, 212, 250, 90, 'Orchestrator', ['fixed plan per order type', '+ bounded follow-ups'], '#7c3aed', fs=13)
s += box(590, 212, 250, 90, 'Completeness check', ['criteria vs evidence,', 'gaps listed'], '#0d9488', fs=13)
s += box(320, 330, 520, 70, 'Packet + evidence links', ['every statement points at a record and line; nothing written that is not in the chart'], '#0f172a', fs=13)
s += box(320, 425, 520, 90, 'Evals & monitoring', ['golden set of past requests with outcomes · completeness · faithfulness', 'denials by reason · PHI access audit · cost'], '#be123c', fs=13)
s += box(910, 112, 250, 90, 'Specialist review', ['checks and submits', 'every packet'], '#c2410c', fs=13)
s += box(910, 232, 250, 70, 'Clinician', ['adds missing notes'], '#c2410c', fs=13)
s += box(910, 330, 250, 70, 'Status tracking', ['payer replies, follow-ups'], '#c2410c', fs=13)
s += box(910, 425, 250, 90, 'Privacy & governance', ['HIPAA, BAA, access', 'review, AI inventory'], '#c2410c', fs=13)
s += arr(254, 300, 318, 147) + arr(570, 147, 588, 147) + arr(445, 182, 445, 210) + arr(570, 257, 588, 257) + arr(840, 257, 908, 157) + arr(580, 302, 580, 328)
s += arr(1035, 202, 1035, 230) + arr(1035, 302, 1035, 328)
s += note(20, 585, 'Our design. Administrative support only: the agent never makes or changes a clinical decision, so it is designed to stay outside FDA device rules.', '#64748b', 11.5)
save('hc-3-architecture.svg', s)

W, H = 1200, 420
s = head(W, H, 'Value tree: from the North Star to money', 'North Star = prior authorizations submitted complete within 1 business day of the order, with no rise in denials') + ANIM
s += box(30, 170, 240, 90, 'North Star', ['complete on first submission,', 'within 1 business day'], '#7c3aed', fs=14)
D = [('Assembly time', ['packet built by the agent'], 90), ('Completeness', ['gaps caught before submission'], 200), ('Tracking', ['payer replies chased daily'], 310)]
for t, sub, y in D: s += box(340, y - 20, 260, 76, t, sub, '#2563eb', fs=13) + arr(270, 215, 338, y + 18)
M = [('Specialist hours freed', ['× loaded cost = $'], 110), ('Fewer documentation denials', ['fewer write-offs 🔶'], 230), ('Care starts sooner', ['not counted in money'], 330)]
for t, sub, y in M: s += box(680, y - 20, 250, 76, t, sub, '#0d9488', fs=13)
s += arr(600, 108, 678, 128) + arr(600, 218, 678, 248) + arr(600, 328, 678, 330)
s += box(960, 140, 220, 100, 'Guardrails', ['denial rate ≤ today', 'no PHI beyond minimum', 'a person submits each one'], '#be123c', fs=13)
s += note(30, 405, 'Values in data/code/ns-healthcare/value_model.py; every input is a hypothetical range for a made-up health system.', '#64748b', 11.5)
save('hc-4-value-tree.svg', s)
print('healthcare diagrams written')

# ---------- pharma (Part 4) ----------
rows = [('S1 Adverse-event case intake', 84.8, '#7c3aed', '84.8'), ('S2 Literature screening (AEs)', 82.4, '#0d9488', '82.4'), ('O1 Staff SOP Q&A', 77.2, '#94a3b8', '77.2 (not agentic enough)'),
        ('D1 Literature + patent monitoring', 75.6, '#2563eb', '75.6'), ('O2 IT service desk', 75.6, '#2563eb', '75.6'), ('C6 Trial master file QC', 73.6, '#2563eb', '73.6'),
        ('O3 Contract review', 73.6, '#2563eb', '73.6'), ('Y2 Serialization exceptions', 73.6, '#2563eb', '73.6'), ('C4 Clinical data queries', 73.2, '#2563eb', '73.2'), ('M1 Deviation investigation', 73.2, '#2563eb', '73.2')]
hbars('ph-1-ranking.svg', 'Pharma: the top 10 of 32 agentic ideas', 'Balanced weights, score 0–100. Ideas replacing a responsible person\u2019s judgement (causality, signals, batch release) rank near the bottom', rows, 100, '',
      src='From data/code/ns-pharma/rank_usecases.py.')

W, H = 1200, 420
s = head(W, H, 'How an adverse-event report is handled today (typical flow)', 'Halvorsen Pharma volumes are hypothetical; the 15-day clock is in FDA and EU rules') + ANIM
B = [(20, 140, 180, 90, 'Report arrives', ['call centre, email,', 'literature, partners'], '#334155'), (240, 140, 190, 90, 'Intake queue', ['~5,000 a month 🔶', 'swells after spikes'], '#c2410c'),
     (470, 140, 210, 90, 'Triage + data entry', ['four criteria, coding', '~50 min each 🔶'], '#7c3aed'), (720, 70, 200, 70, 'Medical review', ['safety physician'], '#2563eb'),
     (720, 210, 200, 70, 'Wrongly rejected', ['found at weekly QC'], '#be123c'), (960, 70, 220, 70, 'Report to regulator', ['15 days if serious *'], '#0f766e')]
for i, b in enumerate(B): s += f'<g class="fd" style="animation-delay:{i*.1}s">' + box(*b[:4], b[4], b[5], b[6], fs=13.5) + '</g>'
s += arr(200, 185, 238, 185) + arr(430, 185, 468, 185) + arr(680, 170, 718, 110) + arr(680, 200, 718, 245) + arr(920, 105, 958, 105) + arr(820, 280, 520, 232)
s += note(20, 330, '* US: serious and unexpected cases within 15 calendar days of first receipt (21 CFR 314.80). EU: serious within 15 days, non-serious within 90 (GVP Module VI).', '#0f172a', 12)
s += note(20, 350, 'FDA\u2019s March 2026 warning letter to a drug company cited cases rejected because the reporter called them unrelated, and missing follow-up.', '#0f172a', 12)
s += note(20, 400, 'Our drawing. Late reports come mostly from triage errors and backlogs after spikes, not from the regulator\u2019s side.', '#64748b', 11.5)
save('ph-2-today.svg', s)

W, H = 1200, 600
s = head(W, H, 'The adverse-event case intake agent: reference architecture', 'Our design for the made-up drug company. The agent reads, checks and drafts; case processors and safety physicians decide and submit') + ANIM
s += band(20, 80, 250, 470, 'INPUTS (read-only)', '#334155') + band(300, 80, 560, 470, 'AGENT LAYER', '#7c3aed') + band(890, 80, 290, 470, 'PEOPLE & CONTROL', '#c2410c')
src = ['Safety mailbox + call notes', 'Partner and licensee reports', 'Literature screening hits', 'Safety database (existing cases)', 'Product labels (expectedness)', 'MedDRA dictionary', 'Case processing SOPs']
for i, t in enumerate(src): s += box(36, 112 + i * 60, 218, 46, t, None, '#334155', fs=12.5)
s += box(320, 112, 250, 70, 'Reader + extractor', ['patient, reporter, drug, event'], '#2563eb', fs=13)
s += box(590, 112, 250, 70, 'Duplicate search', ['against existing cases'], '#2563eb', fs=13)
s += box(320, 212, 250, 90, 'Orchestrator', ['fixed intake plan', '+ bounded follow-ups'], '#7c3aed', fs=13)
s += box(590, 212, 250, 90, 'Checks + coding', ['four criteria, seriousness flags,', 'MedDRA term suggestions'], '#0d9488', fs=13)
s += box(320, 330, 520, 70, 'Draft case + evidence', ['every field links to the source text; draft only, in the validated safety database'], '#0f172a', fs=13)
s += box(320, 425, 520, 90, 'Evals & monitoring (validated)', ['golden set of past cases · extraction and coding accuracy · missed seriousness', 'audit trail (Part 11) · change control · cost'], '#be123c', fs=13)
s += box(910, 112, 250, 90, 'Case processor', ['reviews every draft;', 'decides validity'], '#c2410c', fs=13)
s += box(910, 232, 250, 70, 'Safety physician', ['causality, reportability'], '#c2410c', fs=13)
s += box(910, 330, 250, 70, 'Submission', ['E2B(R3), by people'], '#c2410c', fs=13)
s += box(910, 425, 250, 90, 'Quality + QPPV', ['validation, CAPA,', 'inspection readiness'], '#c2410c', fs=13)
s += arr(254, 300, 318, 147) + arr(570, 147, 588, 147) + arr(445, 182, 445, 210) + arr(570, 257, 588, 257) + arr(840, 257, 908, 157) + arr(580, 302, 580, 328)
s += arr(1035, 202, 1035, 230) + arr(1035, 302, 1035, 328)
s += note(20, 585, 'Our design. The agent never assesses causality, decides reportability, rejects a case or submits; it runs as a validated computerised system.', '#64748b', 11.5)
save('ph-3-architecture.svg', s)

W, H = 1200, 420
s = head(W, H, 'Value tree: from the North Star to money (and to compliance)', 'North Star = valid cases ready for medical review within 2 calendar days of receipt, with no late 15-day reports') + ANIM
s += box(30, 170, 240, 90, 'North Star', ['ready for medical review', 'within 2 days of receipt'], '#7c3aed', fs=14)
D = [('Intake time', ['reading + data entry by the agent'], 90), ('Seriousness first', ['serious cases jump the queue'], 200), ('Rule checks', ['no rejection without a person'], 310)]
for t, sub, y in D: s += box(340, y - 20, 260, 76, t, sub, '#2563eb', fs=13) + arr(270, 215, 338, y + 18)
M = [('Processing hours freed', ['× loaded cost = $'], 110), ('Fewer late reports', ['compliance, not counted in $'], 230), ('Fewer missed duplicates', ['data quality, not counted'], 330)]
for t, sub, y in M: s += box(680, y - 20, 250, 76, t, sub, '#0d9488', fs=13)
s += arr(600, 108, 678, 128) + arr(600, 218, 678, 248) + arr(600, 328, 678, 330)
s += box(960, 140, 220, 100, 'Guardrails', ['zero late 15-day reports', 'no rejection by the agent', 'Part 11 audit trail'], '#be123c', fs=13)
s += note(30, 405, 'Values in data/code/ns-pharma/value_model.py; every input is a hypothetical range for a made-up drug company.', '#64748b', 11.5)
save('ph-4-value-tree.svg', s)
print('pharma diagrams written')
print('north-star diagrams written')
