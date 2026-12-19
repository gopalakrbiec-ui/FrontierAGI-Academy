HERO = ('Drug companies have agent ideas across discovery, trials, regulatory work, drug safety, manufacturing and medical affairs. '
        'We map 32, rank them under three buyer profiles, and take the winner, an adverse-event case intake agent, to a decision. '
        'This part has a twist the ranking did not predict: at a mid-size company the agent does not pay for itself in staff time, and the case for it is compliance. Every decision meeting is shown as a deck.')
CAV = ('Halvorsen Pharma, its people, its decks and every one of its numbers are made up. Laws, guidance and the FDA warning letter are real and linked; '
       'vendor and survey figures are marked as claims or ⚠️. Ranking scores are our judgement, and the scripts are simulations with stated assumptions. '
       'Nothing here is legal, regulatory, pharmacovigilance or medical advice.')

CFR = 'https://www.ecfr.gov/current/title-21/chapter-I/subchapter-D/part-314/subpart-B/section-314.80'
WL = 'https://www.fda.gov/inspections-compliance-enforcement-and-criminal-investigations/warning-letters/novo-nordisk-inc-717576-03052026'
GVP = 'https://www.ema.europa.eu/en/human-regulatory-overview/post-authorisation/pharmacovigilance-post-authorisation/good-pharmacovigilance-practices-gvp'
E2B = 'https://www.ich.org/page/e2br3-individual-case-safety-report-icsr-specification-and-related-files'
P11 = 'https://www.fda.gov/regulatory-information/search-fda-guidance-documents/part-11-electronic-records-electronic-signatures-scope-and-application'
FDAAI = 'https://www.fda.gov/regulatory-information/search-fda-guidance-documents/considerations-use-artificial-intelligence-support-regulatory-decision-making-drug-and-biological'
EMARP = 'https://www.ema.europa.eu/en/use-artificial-intelligence-ai-medicinal-product-lifecycle-scientific-guideline'
ANX22 = 'https://health.ec.europa.eu/consultations/stakeholders-consultation-eudralex-volume-4-good-manufacturing-practice-guidelines-chapter-4-annex_en'
ANX22W = 'https://www.ema.europa.eu/en/events/good-manufacturing-practice-multistakeholder-workshop-expert-contributions-artificial-intelligence-guidance-development-annex-22'

sec('scenario', 'The client and the consultant',
SCEN(P('<b>Halvorsen Pharma</b> is a made-up mid-size innovator drug company: about a dozen marketed products in the US and EU, a late-stage pipeline, two manufacturing sites of its own and several contract manufacturers. '
       'Its drug safety department receives about 60,000 individual case safety reports a year, partly processed by an outsourcing partner.',
       'Its chief operating officer, <b>Andreas Krüger</b>, wants "one agent that matters in a GxP area within a year". He hires <b>Mei Lin Tan</b>, an AI solution architect at a consultancy, for a five-week discovery and a 90-day build-and-prove phase.',
       'The people Mei Lin works with: <b>Dr. Ingrid Solberg</b>, head of drug safety and the EU qualified person for pharmacovigilance (QPPV); <b>Tunde Bakare</b>, head of regulatory affairs; '
       '<b>Claire Dubois</b>, head of quality; <b>Raj Patel</b>, chief information officer; and <b>Elena Vasquez</b>, chief financial officer.'))
+ P('Mei Lin works the method from ' + L('ns-method', 'Part 0') + '. In a GxP company, one more rule applies from day one: <b>anything the agent touches must run as a validated computerised system, with an audit trail, and a named, qualified person stays responsible for every decision.</b>'))

sec('real', 'What is real in pharma agents, December 2026',
P('Regulators are ahead of most companies in writing down expectations, and behind them in finalising rules:')
+ TBL(['What', 'Status', 'Source'], [
    ['FDA, AI to support regulatory decision-making for drugs', 'Draft guidance, January 2025; a risk-based credibility framework for a model\'s "context of use"', A(FDAAI, 'FDA')],
    ['EMA reflection paper on AI in the medicine lifecycle', 'Adopted; published 30 September 2024', A(EMARP, 'EMA')],
    ['EU GMP Annex 22 (AI in manufacturing)', 'Consultation 7 July to 7 October 2025; final text not confirmed by us ⚠️', A(ANX22, 'European Commission') + '; ' + A(ANX22W, 'EMA workshop')],
    ['FDA warning letter on adverse-event reporting', 'March 2026: cases rejected because the reporter called them unrelated; follow-up skipped without consent', A(WL, 'FDA')]])
+ P('<i>Our reading:</i> the warning letter is the most useful document on the list. It shows where real safety processes fail: not in exotic AI, but in triage rules and follow-up, which is exactly where an intake agent can help or hurt.'))

IDEAS = [
 ('Discovery', 'D1', 'Literature and patent monitoring', 'Watches new papers and patents and summarises what matters', 'Sources, licences'),
 ('Discovery', 'D2', 'Experiment planning assistant', 'Proposes experiments from prior results', 'Scientific judgement; long proof'),
 ('Discovery', 'D3', 'Assay data curation', 'Cleans and annotates assay results', 'Lab system integration'),
 ('Clinical', 'C1', 'Protocol drafting', 'Drafts trial protocols from templates and prior studies', 'Scientific and regulatory review'),
 ('Clinical', 'C2', 'Site feasibility', 'Ranks trial sites from past performance', 'Data from partners'),
 ('Clinical', 'C3', 'Patient pre-screening', 'Finds patients who may fit a trial', 'Health data rules; consent'),
 ('Clinical', 'C4', 'Clinical data queries', 'Finds inconsistencies and drafts queries to sites', 'EDC integration'),
 ('Clinical', 'C5', 'Clinical study report drafting', 'Drafts reports from tables and the protocol', 'Medical writing review'),
 ('Clinical', 'C6', 'Trial master file QC', 'Checks the trial master file for missing or misfiled documents', 'Inspection readiness'),
 ('Regulatory', 'R1', 'Submission assembly (eCTD)', 'Assembles documents into submission structure', 'Validated publishing tools'),
 ('Regulatory', 'R2', 'Health-authority responses', 'Drafts answers to agency questions', 'Expert review'),
 ('Regulatory', 'R3', 'Label change tracking', 'Tracks label changes across markets', 'Many markets'),
 ('Regulatory', 'R4', 'Regulatory intelligence', 'Monitors agency publications', 'Mostly search'),
 ('Drug safety', 'S1', 'Adverse-event case intake', 'Reads reports, checks the four criteria, searches duplicates, flags seriousness, suggests coding, drafts the case', 'GxP validation; 15-day clock'),
 ('Drug safety', 'S2', 'Literature screening for adverse events', 'Screens articles for reportable cases', 'Validated search strategy'),
 ('Drug safety', 'S3', 'Signal detection decisions', 'Decides which safety signals to act on', 'Responsible-person judgement'),
 ('Drug safety', 'S4', 'Aggregate report drafting', 'Drafts periodic safety reports', 'Medical review'),
 ('Drug safety', 'S5', 'Causality assessment', 'Judges whether a drug caused an event', 'Medical judgement'),
 ('Manufacturing / quality', 'M1', 'Deviation investigation', 'Gathers evidence and drafts root-cause analysis', 'GMP data, quality review'),
 ('Manufacturing / quality', 'M2', 'Batch record review', 'Checks executed batch records for errors', 'Paper and electronic records'),
 ('Manufacturing / quality', 'M3', 'Change control impact', 'Assesses which documents and validations a change affects', 'Document links'),
 ('Manufacturing / quality', 'M4', 'Supplier quality', 'Prepares supplier audits and tracks findings', 'Supplier data'),
 ('Manufacturing / quality', 'M5', 'Automated batch release', 'Releases batches', 'The qualified person\'s legal duty'),
 ('Supply chain', 'Y1', 'Shortage risk', 'Watches supply and demand for shortage risk', 'Partner data'),
 ('Supply chain', 'Y2', 'Serialization exceptions', 'Resolves serialization mismatches', 'Track-and-trace systems'),
 ('Medical / commercial', 'A1', 'Medical information enquiries', 'Answers questions from healthcare professionals', 'Off-label risk; accuracy'),
 ('Medical / commercial', 'A2', 'Promotional review (MLR)', 'Pre-checks promotional material against claims', 'Legal and medical review'),
 ('Medical / commercial', 'A3', 'Market access dossiers', 'Drafts payer dossiers', 'Health economics review'),
 ('Medical / commercial', 'A4', 'Field call planning', 'Plans representative visits', 'Compliance rules'),
 ('Operations', 'O1', 'Staff SOP Q&A', 'Answers questions from procedures', 'Mostly search'),
 ('Operations', 'O2', 'IT service desk', 'Resolves routine tickets', 'Generic'),
 ('Operations', 'O3', 'Contract review', 'Reviews confidentiality agreements and contracts', 'Legal review')]
sec('ideas', 'Step 1: all 32 agentic ideas, across the company',
P('Mei Lin walks each function. Three ideas would replace the judgement of a legally responsible person (causality, signal decisions, batch release); they stay on the list so the ranking can show why they are not first.')
+ TBL(['Area', 'ID', 'Idea', 'What the agent does', 'Why it needs an FDE / architect'], [list(r) for r in IDEAS]))

sec('rank', 'Steps 2 and 3: scores, weights and three buyer profiles',
P('Same criteria and buyer profiles as every part so far, scored for a mid-size innovator:')
+ RUN('rank_usecases.py')
+ FIG('ph-1-ranking.svg', 'Top 10 pharma ideas by balanced score', 'The top 10 under balanced weights. S1 is first under every buyer profile; causality, signal decisions and batch release are at the bottom.')
+ UL('<b>S1 adverse-event intake, "time to proof" = 5.</b> Every past case has its source documents and the final coded case in the safety database, so extraction can be tested on history.',
     '<b>S5 causality, S3 signal decisions, M5 batch release: "regulatory safety" = 1.</b> Each is a named person\'s responsibility in law or guidance; an agent can prepare evidence, not decide.',
     '<b>O1 staff SOP Q&A</b> is third and, as in every industry, barely an agent.')
+ HYP('scores and weights', 'Balanced weights; scores as listed.', 'The COO wants one agent in a GxP area; balanced weights keep regulatory risk in view.',
      'A company under an inspection finding would use the risk-averse profile (S1 still wins).', 'A sponsor in manufacturing would push M1 deviation investigation up.'))

DECK1 = DECK('dk-ph-1', 'Discovery readout: where agents pay back at Halvorsen', 'Mei Lin Tan, consultant', 'executive committee', 'week 3', [
 {'t': 'Discovery readout', 'k': 'title', 'c': 'Five weeks, nine functions, 32 agentic ideas. Today: the shortlist, and the three we will never automate.', 'n': 'Restate Andreas\'s brief: one agent that matters in a GxP area.'},
 {'t': 'Top 5 after three re-rankings', 'k': 'bars', 'c': [('S1 Adverse-event intake', 84.8, 100, '84.8 · #1 in all three profiles'), ('S2 Literature screening (AEs)', 82.4, 100, '82.4'), ('O1 Staff SOP Q&A', 77.2, 100, '77.2 · barely agentic'), ('D1 Literature + patents', 75.6, 100, '75.6'), ('O2 IT service desk', 75.6, 100, '75.6')], 'n': 'S1 and S2 share sources and a platform.', 'tag': '🔶 our scores'},
 {'t': 'Never the agent\'s decision', 'k': 'two', 'c': ('Not automated', ['S5 causality assessment', 'S3 signal decisions', 'M5 batch release'], 'Who decides', ['Safety physician', 'Safety committee / QPPV', 'Qualified person']), 'n': 'Dr. Solberg asked for this slide to go into the charter.'},
 {'t': 'The ask', 'k': 'bullets', 'c': ['Approve S1 for a deep dive', 'Read-only access to the safety mailbox and database under quality oversight', 'Name a business owner: Dr. Ingrid Solberg'], 'n': 'Claire Dubois required a validation plan before any production use.'}])

sec('discovery', 'Discovery: where cases go wrong',
P('Mei Lin sits with the case processors for two days. A report arrives by email, phone note, a partner\'s file or a literature hit. A processor checks the four minimum criteria (an identifiable reporter, an identifiable patient, a suspected drug and an adverse event), '
  'searches for duplicates, codes the event in the MedDRA dictionary, judges seriousness and expectedness against the label, and passes serious cases to a safety physician. Reports arrive unevenly: a literature batch or a news story can bring hundreds in a day.')
+ FIG('ph-2-today.svg', 'How an adverse-event report is handled today', 'The typical flow. Halvorsen\'s volumes are made up; the deadlines are in FDA and EU rules.')
+ FACT('The clock.', 'In the US, a serious and unexpected adverse experience must be reported within 15 calendar days of first receipt (21 CFR 314.80(c)(1)(i), as quoted in ' + A(WL, 'FDA\'s warning letter') + '; ' + A(CFR, 'regulation') + '). '
       'In the EU, serious valid cases within 15 days and non-serious within 90 days of receipt, and a case is only valid with all four minimum criteria (' + A(GVP, 'GVP Module VI, Rev. 2') + '). Cases are exchanged in the ICH E2B(R3) format (' + A(E2B, 'ICH') + ').')
+ FACT('Where it fails in practice.', 'FDA\'s March 2026 warning letter to a large drug company cited a written procedure that let reports be rejected when the reporter considered the event unrelated, and one that skipped follow-up without the reporter\'s consent; FDA said neither is consistent with the regulations (' + A(WL, 'FDA') + ').')
+ DECK1
+ P('The committee approves the deep dive with one rule from Dr. Solberg: <b>the agent never rejects a case and never decides causality or reportability.</b> It reads, checks, flags and drafts; people decide.'))

DECK2 = DECK('dk-ph-2', 'The pick and the North Star', 'Mei Lin Tan, consultant', 'Dr. Ingrid Solberg, head of drug safety and QPPV', 'week 4', [
 {'t': 'Baseline, measured', 'k': 'kpis', 'c': [('~60k', 'cases a year'), ('~50 min', 'intake per case'), ('~6 days', 'median to medical review'), ('~5%', 'serious cases late after triage errors (sim)')], 'n': 'From the safety database for 12 months and our simulation of triage errors.', 'tag': '🔶 made-up client figures'},
 {'t': 'North Star and guardrails', 'k': 'bullets', 'c': ['<b>North Star:</b> share of valid cases ready for medical review within 2 calendar days of receipt', '<b>Guardrail 1:</b> zero late 15-day reports caused by intake', '<b>Guardrail 2:</b> no case rejected without a person\'s decision', '<b>Guardrail 3:</b> coding accuracy at least today\'s; full Part 11 audit trail'], 'n': 'Ingrid wanted guardrail 2 worded exactly as the warning letter\'s lesson.'},
 {'t': 'Decision needed', 'k': 'quote', 'c': ('If every serious case reaches a physician within two days, the clock stops being the thing I worry about.', 'Dr. Ingrid Solberg, QPPV (made up)'), 'n': 'Signed off in the meeting.'}], color='#7c3aed')

sec('northstar', 'Steps 4 to 6: the pick, the baseline and the North Star',
P('S1 is first under every buyer profile; S2, literature screening, feeds the same intake and joins the platform later. The baseline comes from twelve months of the safety database, plus a simulation of triage errors.')
+ DECK2
+ HYP('North Star', 'Share of valid cases ready for medical review within two calendar days, with three guardrails.', 'It is under Halvorsen\'s control, moves within weeks and protects the legal clock.',
      '"Cases processed per FTE" (a cost measure) or "late reports" (too rare to steer by).', 'If late reports remain zero for a year, the North Star moves to coding and data quality.'))

DECK3 = DECK('dk-ph-3', 'Business case: an honest answer', 'Mei Lin Tan + Halvorsen finance', 'Elena Vasquez, CFO, and Andreas Krüger, COO', 'week 5', [
 {'t': 'On staff time alone, building does not pay', 'k': 'kpis', 'c': [('−$3.5M', 'build: likely 3-year net'), ('−$0.2M', 'configure: likely 3-year net'), ('52%', 'configure: draws that lose money'), ('49%', 'time saved needed to break even (configure)')], 'n': 'Validation and a running team are fixed costs; 60,000 cases a year is not enough volume to cover a custom build.', 'tag': '🔶 hypothetical inputs'},
 {'t': 'What the money leaves out', 'k': 'two', 'c': ('Not priced', ['Late 15-day reports: ~5% → ~1% of serious cases (sim)', 'Missed duplicates: 304 → 49 a quarter (sim)', 'Surge capacity after spikes'], 'Why not priced', ['Inspection findings cannot be valued honestly', 'Data quality has no clean price', 'Avoided outsourcing surges vary']), 'n': 'Elena agreed these are real but asked us not to invent a number.'},
 {'t': 'Recommendation', 'k': 'bullets', 'c': ['Configure the safety database vendor\'s intake features; build only the gaps', 'Treat it as a compliance investment that roughly pays for itself', 'Do not build a custom platform at this volume'], 'n': 'The COO accepted the reframing.', 'tag': '🔶 hypothetical decision'},
 {'t': 'Kill criteria', 'k': 'bullets', 'c': ['Month 1: extraction below 95% on key fields in a 300-case sample', 'Month 2: missed seriousness flags above today\'s on held-out history', 'Month 3: North Star not up 25 points, or any late report caused by intake'], 'n': 'Reported monthly to the COO and QPPV.'}], color='#0f766e')

sec('value', 'Step 7: the business case, and why it is not a cost case',
FIG('ph-4-value-tree.svg', 'Value tree from North Star to money and compliance', 'Only processing hours are counted in money; fewer late reports and missed duplicates are real but not priced.')
+ RUN('value_model.py')
+ P('This is the first part in the series where the winner of the ranking does not pay for itself in staff time. At about 60,000 cases a year, the fixed costs of a validated system and a running team outweigh the hours saved: '
    'a custom build loses about $3.5M over three years in the likely case, and never breaks even. Configuring the safety database vendor\'s intake features roughly breaks even, a coin flip in the Monte Carlo.',
    'Mei Lin does not tune the inputs until the answer changes. She changes the question: the reason to do this is the 15-day clock and data quality, so the decision is framed as a compliance investment delivered at the lowest cost, which means configuring, not building.')
+ DECK3
+ HYP('configure, not build', 'Configure the safety database vendor\'s intake features; build only the duplicate search tuning, rule checks and evaluation harness.', 'The cost case only works at low fixed cost; validation of a vendor feature is cheaper than validating a custom platform.',
      'Build anyway for strategic control; or leave intake to the outsourcing partner with tighter service levels.', 'Case volume growing past ~120,000 a year, or the vendor\'s features failing the evaluation.'))

DECK4 = DECK('dk-ph-4', 'Validation, quality and compliance review', 'Mei Lin Tan, architect', 'Claire Dubois (quality), Dr. Ingrid Solberg (QPPV), Tunde Bakare (regulatory), IT validation', 'week 6', [
 {'t': 'What the agent may never do', 'k': 'bullets', 'c': ['Reject or invalidate a case', 'Assess causality or decide reportability', 'Submit to a regulator', 'Change a case after a person has approved it'], 'n': 'Enforced by roles in the safety database, not by instructions.'},
 {'t': 'Rule map', 'k': 'table', 'c': (['Rule', 'What it means for S1'], [['21 CFR 314.80', '15 calendar days for serious, unexpected cases; prompt follow-up'], ['GVP Module VI (EU)', '15 / 90 days; four minimum criteria; duplicate management'], ['21 CFR Part 11', 'Audit trails, electronic records and signatures'], ['FDA draft AI guidance (2025)', 'Credibility of the model for its context of use'], ['EMA reflection paper (2024)', 'AI in pharmacovigilance sits in the PV system; validate and monitor']]), 'n': 'Tunde confirmed none of this needs prior approval, but inspectors will ask for the evidence.'},
 {'t': 'Validation approach', 'k': 'bullets', 'c': ['Intended use and risk assessment written first', 'Golden set of 2,000 past cases with source documents', 'Acceptance criteria per field, seriousness flag and code', 'Change control: every model or prompt change re-runs the golden set'], 'n': 'Claire signed the validation plan.'}], color='#be123c')

sec('risk', 'Steps 8 and 9: validation, compliance and the proof plan',
P('Five documents shape the design:')
+ UL('<b>21 CFR 314.80</b> (US postmarketing reporting) and <b>GVP Module VI</b> (EU) set the clocks, the validity criteria and the duty to follow up (' + A(WL, 'FDA letter quoting 314.80') + '; ' + A(GVP, 'EMA GVP') + ').',
     '<b>21 CFR Part 11</b> covers electronic records and signatures; FDA\'s guidance on its scope dates from 2003 and still applies (' + A(P11, 'FDA') + ').',
     '<b>FDA\'s draft guidance on AI for regulatory decision-making</b> (January 2025) proposes judging a model\'s credibility for a defined context of use (' + A(FDAAI, 'FDA') + '); it is a draft, and it excludes some purely operational uses, but its framework is a sensible way to structure the validation.',
     '<b>EMA\'s reflection paper</b> (2024) expects AI used in pharmacovigilance to be part of the company\'s pharmacovigilance system, validated and monitored (' + A(EMARP, 'EMA') + ').',
     '<b>EU GMP Annex 22</b> on AI applies to manufacturing, not safety, but its draft position that probabilistic models should not be used in critical GMP applications shows how cautious inspectors are (' + A(ANX22, 'consultation') + ' ⚠️ final text not confirmed).')
+ DECK4)

sec('arch', 'The design in one picture',
FIG('ph-3-architecture.svg', 'Reference architecture for the adverse-event case intake agent', 'Inputs on the left, the agent in the middle, people on the right. Part 4b takes every box apart.')
+ LES('How it is built: Part 4b', 'The companion article, ' + L('ns-pharma-build', 'Part 4b: how it is built') + ', explains every component without code: one report hop by hop (animated), data contracts, tools and permissions, model choices, validation and the audit trail, with the architecture review and the operations handover as decks.'))

sec('clock', 'Does it protect the 15-day clock?',
P('Andreas asked the question that decides the case: does faster intake actually reduce late reports? Mei Lin simulated a quarter with two report spikes:')
+ RUN('case_clock_sim.py')
+ P('In the simulation, late serious cases fall from about 5% to about 1%. Most of the gain is not speed but two rules: serious cases are flagged at intake and jump the queue, and a check runs on every case that a reporter\'s opinion of causality is never a reason to reject it, the lesson of the 2026 warning letter. '
    'Missed duplicates also fall sharply. The agent decides none of this; it makes sure a person sees the right case first.')
+ HYP('what the agent is allowed to do', 'Read, check, flag, suggest codes and draft; people validate, assess, decide and submit.', 'Every decision in this process belongs to a named, qualified person in law.',
      'Let the agent close obviously invalid cases (no patient, no drug) after a year of evidence.', 'Twelve months in which no invalid-case suggestion was overturned by a processor.'))

DECK5 = DECK('dk-ph-5', 'Pilot results: go / no-go', 'Dr. Ingrid Solberg, head of drug safety', 'executive committee and quality council', 'day 90', [
 {'t': 'Pilot vs control', 'k': 'table', 'c': (['Measure', 'Pilot', 'Control', 'Gate'], [['Ready for medical review within 2 days', '88%', '52%', '+25 pts ✓'], ['Late 15-day reports caused by intake', '0', '2', 'zero ✓'], ['Coding accuracy (MedDRA, golden-set method)', '96.8%', '96.1%', '≥ today ✓'], ['Cases rejected by the agent', '0', 'n/a', 'zero ✓']]), 'n': 'All gates met.', 'tag': '🔶 made-up pilot results'},
 {'t': 'What surprised us', 'k': 'bullets', 'c': ['Most time saved was in duplicate search, not data entry', 'Partner files in three formats needed separate templates', 'Processors used freed time for follow-up, which the warning letter shows matters'], 'n': 'Ingrid presented processor feedback.'},
 {'t': 'Decision', 'k': 'bullets', 'c': ['<b>Go:</b> roll out on the configured vendor features to all intake', 'Next: S2 literature screening on the same intake', 'Revisit a custom build only above ~120,000 cases a year'], 'n': 'Approved as a compliance investment.'}], color='#16a34a')

sec('roadmap', 'Step 10: the 90 days, and the decision',
TBL(['Days', 'Work', 'Exit check'], [
    ['1–30', 'Validation plan and risk assessment; configure vendor intake features; 2,000-case golden set; rule checks', 'Extraction ≥ 95% on key fields'],
    ['31–60', 'Duplicate tuning, seriousness flags, coding suggestions; offline test on held-out history; validation execution', 'No more missed seriousness than today; validation report signed'],
    ['61–90', 'Pilot on one intake stream alongside the outsourcing partner\'s control stream, eight weeks', 'North Star +25 pts; zero late reports from intake']])
+ DECK5
+ P('<b>Decision log</b>, every 🔶 in one place:')
+ TBL(['#', 'Decision', 'Owner', 'Reversal trigger'], [
    ['1', 'Rank 32 ideas with balanced weights', 'Mei Lin, COO', 'Sponsor in manufacturing'],
    ['2', 'Pick S1; S2 next on the same intake', 'Executive committee', 'Volumes shift to literature'],
    ['3', 'North Star = ready for medical review within 2 days', 'QPPV', 'A year of zero late reports'],
    ['4', 'Configure, do not build', 'CFO, CIO', 'Volume above ~120,000 cases a year'],
    ['5', 'Agent never rejects, assesses causality or submits', 'QPPV (non-negotiable)', 'None'],
    ['6', 'Every model or prompt change re-runs the golden set', 'Head of quality', 'None'],
    ['7', 'Frame as a compliance investment', 'COO, CFO', 'A priced view of compliance risk']]))

sec('canvas', 'The completed North Star canvas',
CODE('north-star-canvas.md (Halvorsen, adverse-event intake)', '''# North Star canvas: Halvorsen Pharma (made up) / adverse-event case intake agent
Field mapped:      Innovator drug company, 32 ideas (balanced; re-ranked risk-averse and speed)
Pick and why:      S1, #1 in all three profiles; S2 literature screening next on the same intake
Never automated:   S5 causality; S3 signal decisions; M5 batch release (responsible persons)
Baseline:          ~60k cases/year, ~50 min intake, ~6 days to medical review, ~5% late after triage errors (sim)
North Star:        valid cases ready for medical review within 2 calendar days of receipt
Guardrails:        zero late 15-day reports from intake; no rejection without a person; coding >= today; Part 11 trail
Value (3 yrs):     build: likely -$3.5M; configure: likely -$0.2M (break-even at 49% time saved)
The real case:     compliance: late serious cases ~5% -> ~1%, missed duplicates 304 -> 49 a quarter (sim)
Options weighed:   build / configure vendor intake / outsource harder -> configure, build only the gaps
Proof:             golden set of 2,000 cases; validation; 8-week pilot vs outsourced control stream
Kill criteria:     extraction < 95%; more missed seriousness than today; North Star < +25 pts or any late report'''))

sec('next', 'What comes next',
P('Part 4b, ' + L('ns-pharma-build', 'how it is built') + ', takes the architecture apart. After that: manufacturing.'))

sec('sources', 'Sources',
UL('Rules and guidance: ' + A(CFR, '21 CFR 314.80') + ' (quoted in ' + A(WL, 'FDA warning letter, March 2026') + '); ' + A(GVP, 'EMA GVP Module VI, Rev. 2') + '; ' + A(E2B, 'ICH E2B(R3)') + '; ' + A(P11, 'FDA Part 11 guidance') + '; '
   + A(FDAAI, 'FDA draft AI guidance (January 2025)') + '; ' + A(EMARP, 'EMA reflection paper on AI (2024)') + '; ' + A(ANX22, 'EU GMP Annex 22 consultation') + ' and ' + A(ANX22W, 'EMA workshop') + '.',
   'Scripts (simulations, made-up inputs): <code>data/code/ns-pharma/rank_usecases.py</code>, <code>value_model.py</code>, <code>case_clock_sim.py</code>.'))

ORDER = ['scenario', 'real', 'ideas', 'rank', 'discovery', 'northstar', 'value', 'risk', 'arch', 'clock', 'roadmap', 'canvas', 'next', 'sources']
SEC[:] = sorted(SEC, key=lambda x: ORDER.index(x[0]))
