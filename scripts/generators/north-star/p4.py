HERO = ('Health systems have agent ideas everywhere: referrals, scheduling, documentation, coding, prior authorization, denials, discharge, staffing. '
        'We map 32 of them, rank them under three buyer profiles, and take the winner, a prior authorization agent, from today\'s work queue to a funded pilot. '
        'One rule runs through the whole part: the agent does administrative work and never makes a clinical decision. Every decision meeting is shown as the deck its presenter would use.')
CAV = ('Meridale Health, its people, its decks and every one of its numbers are made up. Laws, rules and published studies are real and linked; '
       'vendor and survey figures are marked as claims or ⚠️. Ranking scores are our judgement, and the scripts are simulations with stated assumptions. '
       'Nothing here is legal, regulatory, compliance or medical advice.')

CMS = 'https://www.cms.gov/newsroom/fact-sheets/cms-interoperability-and-prior-authorization-final-rule-cms-0057-f'
FDA = 'https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-decision-support-software'
AIA6 = 'https://artificialintelligenceact.eu/article/6/'
MINNEC = 'https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.502'
BAA = 'https://www.ecfr.gov/current/title-45/subtitle-A/subchapter-C/part-164/subpart-E/section-164.504'
HIPAA26 = 'https://www.federalregister.gov/documents/2026/11/19/2026-23429/hipaa-privacy-rule-changes-to-support-coordinated-care-and-individual-engagement-and-reduce'
ONC26 = 'https://www.federalregister.gov/documents/2026/10/28/2026-21943/health-data-technology-and-interoperability-onc-deregulatory-actions-to-unleash-prosperity'
AMA = 'https://www.ama-assn.org/practice-management/prior-authorization/prior-authorization-major-practice-burden-how-do-you'
MGB = 'https://www.massgeneralbrigham.org/en/about/newsroom/press-releases/ai-scribes-linked-to-modest-reductions-in-ehr-documentation-time'
AHA = 'https://www.aha.org/aha-center-health-innovation-market-scan/2026-04-14-6-health-systems-enhancing-care-delivery-ambient-ai-scribes'
BB = 'https://www.babybots.ai/blog/healthcare-ai-agents-enterprise'

sec('scenario', 'The client and the consultant',
SCEN(P('<b>Meridale Health</b> is a made-up US health system: six hospitals, about 120 clinics and 1,400 employed physicians, with patients covered by Medicare Advantage, Medicaid and a dozen commercial plans. '
       'Its revenue cycle runs on one electronic health record (EHR) vendor and a separate prior authorization work queue staffed by about 90 specialists.',
       'Its CFO, <b>Robert Lindqvist</b>, has a target: take cost out of the revenue cycle without touching clinical care. He hires <b>Nadia Haddad</b>, an AI solution architect at a consultancy, for a five-week discovery and a 90-day build-and-prove phase.',
       'The people Nadia will work with: <b>Priya Natarajan</b>, vice president of revenue cycle; <b>Dr. Helen Okafor</b>, chief medical officer; <b>Ana Sousa</b>, chief privacy officer; '
       '<b>Marcus Webb</b>, chief information officer; and <b>Keisha Brown</b>, who runs the prior authorization team. Each of them sits through one of the decks below.'))
+ P('Nadia works the method from ' + L('ns-method', 'Part 0') + ': every idea first, ranked in the open, then one taken all the way. Health care adds one line she draws on day one and never crosses: '
    '<b>agents may do the paperwork around care, but every clinical judgement stays with a clinician.</b>'))

sec('real', 'What is real in healthcare agents, December 2026',
P('The evidence is uneven. The best-studied tool, the ambient scribe, shows real but modest gains; agent claims elsewhere are mostly vendors\' own:')
+ TBL(['What', 'Finding', 'Source quality'], [
    ['Ambient scribes, five academic medical centres', 'About 16 minutes less documentation time per clinician per day (roughly 10%), larger for heavy users; only about a third of users adopted heavily', '⚠️ press release on a JAMA study (' + A(MGB, 'Mass General Brigham') + ')'],
    ['Health-system scribe rollouts', 'Six systems\' programmes summarised by the American Hospital Association', 'Industry summary (' + A(AHA, 'AHA market scan') + ')'],
    ['Prior authorization agents', 'Vendors report large volumes and high first-pass approval rates; several products launched in 2026', '⚠️ vendor claims via an industry blog (' + A(BB, 'example') + ')'],
    ['Physician burden', 'About 37 prior authorizations per physician per week, 16.4 hours of physician and staff time', '⚠️ AMA survey (' + A(AMA, 'AMA') + ')']])
+ P('<i>Our reading:</i> where agents touch clinical judgement, the evidence and the regulation both say "slowly". Where they touch paperwork with clear rules and measurable outcomes, the case is easier to make and to test.'))

IDEAS = [
 ('Access', 'A1', 'Referral and order intake', 'Reads faxed and portal referrals, creates the order, finds missing items', 'Fax quality, many formats, EHR write access'),
 ('Access', 'A2', 'Scheduling and waitlist', 'Fills cancelled slots from the waitlist and books follow-ups', 'Scheduling rules per department'),
 ('Access', 'A3', 'Portal message triage and drafts', 'Sorts patient messages and drafts replies for clinicians', 'Clinical content; safety of advice'),
 ('Access', 'A4', 'No-show outreach', 'Predicts no-shows and reminds or reschedules', 'Consent, communication rules'),
 ('Documentation', 'D1', 'Ambient documentation (scribe)', 'Drafts the visit note from the conversation', 'Mostly bought; clinician sign-off'),
 ('Documentation', 'D2', 'Discharge summary drafting', 'Drafts the summary from the stay', 'Clinical accuracy'),
 ('Documentation', 'D3', 'CDI query agent', 'Finds documentation gaps and drafts queries to physicians', 'Query compliance rules'),
 ('Clinical decisions', 'K1', 'Sepsis and deterioration alerts', 'Watches vitals and labs and alerts teams', 'Device rules; alert fatigue; patient safety'),
 ('Clinical decisions', 'K2', 'Differential diagnosis suggestions', 'Suggests diagnoses to consider', 'Device rules; liability'),
 ('Clinical decisions', 'K3', 'Medication dosing recommendations', 'Recommends doses', 'Device rules; patient safety'),
 ('Clinical decisions', 'K4', 'Radiology worklist prioritisation', 'Moves likely urgent studies up the list', 'Often a cleared device'),
 ('Revenue cycle', 'R1', 'Prior authorization agent', 'Checks whether a request is needed, assembles evidence, checks completeness, tracks the payer', 'Payer rules, EHR data, PHI'),
 ('Revenue cycle', 'R2', 'Denials and appeals', 'Classifies denials and drafts appeals with evidence', 'Payer contracts, clinical evidence'),
 ('Revenue cycle', 'R3', 'Coding suggestions', 'Suggests diagnosis and procedure codes', 'Compliance; coder oversight'),
 ('Revenue cycle', 'R4', 'Eligibility and benefits', 'Verifies coverage before visits', 'Payer connections'),
 ('Revenue cycle', 'R5', 'Charge capture reconciliation', 'Finds missed charges', 'Charge master complexity'),
 ('Revenue cycle', 'R6', 'Patient billing questions', 'Answers bill questions and sets up plans', 'Authentication, payments'),
 ('Revenue cycle', 'R7', 'Price estimates', 'Prepares good-faith estimates', 'Rules on estimates'),
 ('Care management', 'C1', 'Care-gap outreach', 'Finds overdue screenings and contacts patients', 'Consent, clinical protocols'),
 ('Care management', 'C2', 'Post-discharge follow-up calls', 'Calls patients after discharge and escalates', 'Clinical escalation'),
 ('Care management', 'C3', 'Post-acute placement', 'Finds and contacts skilled nursing and rehab beds', 'Many outside parties'),
 ('Pharmacy', 'P1', 'Medication prior authorization', 'Prepares drug authorization requests', 'Pharmacy benefit rules'),
 ('Pharmacy', 'P2', 'Drug shortage substitution', 'Proposes alternatives during shortages', 'Clinical judgement'),
 ('Operations', 'O1', 'Supply par levels', 'Watches stock and backorders', 'Supplier data'),
 ('Operations', 'O2', 'Nurse staffing and shift fill', 'Fills open shifts', 'Labour agreements'),
 ('Operations', 'O3', 'IT service desk', 'Resolves routine tickets', 'Generic'),
 ('Operations', 'O4', 'Staff policy Q&A', 'Answers policy questions', 'Mostly search'),
 ('Quality / compliance', 'Q1', 'Registry abstraction', 'Abstracts quality-measure data from charts', 'Registry definitions'),
 ('Quality / compliance', 'Q2', 'Incident report triage', 'Sorts safety reports', 'Patient-safety process'),
 ('Quality / compliance', 'Q3', 'Credentialing packets', 'Assembles credentialing files', 'Primary-source verification'),
 ('Quality / compliance', 'Q4', 'Trial pre-screening', 'Finds patients who may fit trials', 'Research consent rules'),
 ('Research', 'T1', 'Research data requests', 'Prepares data extracts', 'Privacy board approvals')]
sec('ideas', 'Step 1: all 32 agentic ideas, across the system',
P('Nadia walks every department with its leader. Every idea passes the agentic filter from Part 0: several steps, tools, a decision under rules, a hand-off. Four are clinical decisions; they stay on the list so the ranking can show, in the open, why they are not first.')
+ TBL(['Area', 'ID', 'Idea', 'What the agent does', 'Why it needs an FDE / architect'], [list(r) for r in IDEAS]))

sec('rank', 'Steps 2 and 3: scores, weights and three buyer profiles',
P('Same eight criteria and three buyer profiles as in banking and insurance, scored for a mid-size US health system:')
+ RUN('rank_usecases.py')
+ FIG('hc-1-ranking.svg', 'Top 10 healthcare ideas by balanced score', 'The top 10 under balanced weights. R1 is first under every buyer profile; the four clinical-decision ideas are near the bottom.')
+ UL('<b>R1 prior authorization, "regulatory safety" = 4.</b> Assembling and tracking paperwork is administrative; the clinical decision (is this test needed?) was made by the ordering clinician, and the coverage decision is the payer\'s.',
     '<b>K1–K3 clinical decisions, "regulatory safety" = 1.</b> Software that drives clinical decisions can be a medical device. FDA\'s clinical decision support guidance, updated in January 2026, sets out when such software stays outside device rules (' + A(FDA, 'FDA') + '); in the EU, AI that is a safety component of a medical device is high-risk under the AI Act (' + A(AIA6, 'Article 6') + ').',
     '<b>O4 staff policy Q&A</b> scores well and barely qualifies as an agent, as in every industry so far.')
+ HYP('scores and weights', 'Balanced weights as in Part 0; scores as listed.', 'The CFO wants savings without clinical risk, which the balanced profile with a high regulatory weight fits.',
      'A system with a strong clinical-AI programme might weight value higher and pilot K4 (often a cleared product).', 'A sponsor change from the CFO to the chief medical officer would move documentation and clinical ideas up.'))

DECK1 = DECK('dk-hc-1', 'Discovery readout: where agents pay back at Meridale', 'Nadia Haddad, consultant', 'executive steering committee', 'week 3', [
 {'t': 'Discovery readout', 'k': 'title', 'c': 'Five weeks, 14 departments, 32 agentic ideas. Today: the shortlist, and why no clinical-decision agent is on it.', 'n': 'Restate the brief: revenue-cycle savings, no clinical risk.'},
 {'t': 'Top 5 after three re-rankings', 'k': 'bars', 'c': [('R1 Prior authorization', 86.8, 100, '86.8 · #1 in all three profiles'), ('R2 Denials and appeals', 82.4, 100, '82.4'), ('R4 Eligibility and benefits', 80.0, 100, '80.0'), ('O4 Staff policy Q&A', 77.2, 100, '77.2 · barely agentic'), ('A1 Referral intake', 77.2, 100, '77.2')], 'n': 'R1, R2 and R4 stay in the top 5 under every profile.', 'tag': '🔶 our scores'},
 {'t': 'Not now, and why', 'k': 'two', 'c': ('Not now', ['K1–K3 clinical decision agents', 'A3 portal message replies', 'R6 billing agent with payments'], 'Why', ['Device rules and patient safety', 'Clinical advice in drafts', 'Authentication and money']), 'n': 'Dr. Okafor asked that the clinical line be written into the charter.'},
 {'t': 'The ask', 'k': 'bullets', 'c': ['Approve R1 for a deep dive (two weeks)', 'Read-only EHR and work-queue access under a privacy review', 'Name a business owner: Priya Natarajan'], 'n': 'Ana Sousa required a privacy impact assessment before any access.'}])

sec('discovery', 'Discovery: the work queue between an order and care',
P('Nadia spends two days with Keisha\'s team. When a clinician orders an MRI, a procedure or a specialty drug, a request lands in the work queue. A specialist checks whether the payer needs prior authorization, '
  'reads the chart for the notes and results the payer\'s criteria ask for, fills the payer\'s form or portal, submits, and then chases the answer. Requests are worked roughly in order; '
  'incomplete ones come back pended or denied and go round again, while the patient waits for a date.')
+ FIG('hc-2-today.svg', 'How a prior authorization is handled today', 'The typical flow. Meridale\'s volumes are made up; the shape follows industry descriptions and the CMS rule.')
+ FACT('Physician burden.', 'The AMA\'s physician survey reports about 37 prior authorizations per physician per week and 16.4 hours of physician and staff time (' + A(AMA, 'AMA') + '). ⚠️ Survey of physicians; use it as context, not as Meridale\'s baseline.')
+ FACT('The rules are changing.', 'CMS\'s Interoperability and Prior Authorization final rule (CMS-0057-F) requires impacted payers (Medicare Advantage, Medicaid, CHIP and marketplace plans) to decide within 72 hours for expedited and seven calendar days for standard requests, '
       'to give a specific reason for denials from 2026, and to offer FHIR-based prior authorization APIs generally from 1 January 2027 (' + A(CMS, 'CMS fact sheet') + '). Commercial plans outside the rule set their own timelines.')
+ DECK1
+ P('The committee approves the deep dive. Dr. Okafor\'s question sets the design rule: "Will this agent ever decide that a patient does not need something?" The answer: <b>no. It assembles evidence for a decision a clinician already made, and a specialist submits every request.</b>'))

DECK2 = DECK('dk-hc-2', 'The pick and the North Star', 'Nadia Haddad, consultant', 'Priya Natarajan, VP revenue cycle (owner) and Robert Lindqvist, CFO (sponsor)', 'week 4', [
 {'t': 'Why R1, and why not the runners-up', 'k': 'table', 'c': (['Idea', 'Verdict', 'Reason'], [['R1 Prior authorization', 'Build first', 'Biggest queue, clear rules, outcomes recorded'], ['R2 Denials and appeals', 'Second, same platform', 'Fewer denials from R1 shrinks its volume first'], ['R4 Eligibility', 'Buy or configure', 'Mature vendor and EHR features']]), 'n': 'R1 prevents the work R2 would otherwise fix.', 'tag': '🔶 our judgement'},
 {'t': 'Baseline, measured', 'k': 'kpis', 'c': [('~240k', 'requests a year'), ('~30 min', 'specialist time each'), ('~7 days', 'median order to decision'), ('~9%', 'initial denials; ~40% of them documentation')], 'n': 'From the work queue and remittance data for 12 months, plus a timed sample.', 'tag': '🔶 made-up client figures'},
 {'t': 'North Star and guardrails', 'k': 'bullets', 'c': ['<b>North Star:</b> share of requests submitted complete within 1 business day of the order', '<b>Guardrail 1:</b> denial rate no higher than today', '<b>Guardrail 2:</b> no PHI beyond the minimum the payer\'s criteria need', '<b>Guardrail 3:</b> a specialist submits every request; no clinical judgement by the agent'], 'n': 'Priya wanted "days to decision"; that depends on payers, so it is a result, not the steering number.'},
 {'t': 'Decision needed', 'k': 'quote', 'c': ('If every request leaves here complete on day one, my team stops chasing paperwork and starts fixing the hard cases.', 'Priya Natarajan, VP revenue cycle (made up)'), 'n': 'Signed off in the meeting.'}], color='#7c3aed')

sec('northstar', 'Steps 4 to 6: the pick, the baseline and the North Star',
P('R1 is first under every buyer profile. The runner-up, denials and appeals, is mostly the downstream cost of incomplete requests, so R1 shrinks it first; eligibility checks are a mature product category Meridale can buy.')
+ DECK2
+ HYP('North Star', 'Share of requests submitted complete within one business day of the order, with three guardrails.', 'It is under Meridale\'s control, moves within weeks and drives both cost and time to care.',
      '"Days from order to decision" or "denial rate"; both depend on payers as much as on Meridale.', 'If payers\' APIs make submission instant, the North Star moves to first-pass approval rate.'))

sec('options', 'Options: no AI, buy, configure or build',
TBL(['Option', 'What it means here', 'For', 'Against'], [
    ['No AI first', 'Payer rule library, templates, more specialists', 'Helps a little', 'Rules change constantly; does not remove reading the chart'],
    ['Buy a prior authorization product', 'One of several vendor agents (2026 launches ⚠️)', 'Fast start; payer connections', 'Fit with Meridale\'s EHR and payer mix; control of PHI and evaluation'],
    ['Configure EHR vendor features', 'Built-in prior authorization tools and payer APIs as they arrive', 'Native to the record', 'Coverage of commercial payers; roadmap timing'],
    ['Build on Meridale\'s cloud', 'Thin orchestration over the EHR, work queue and payer channels', 'Control of evidence, PHI and evaluation', 'Needs an FDE team and a running team']])
+ HYP('configure, then build the gaps', 'Use the EHR\'s prior authorization features and payer APIs where they exist; build the evidence finder, completeness check and tracking on Meridale\'s cloud for the rest.',
      'Payer APIs required from 2027 will cover part of the volume; commercial payers and portals will not be covered for years.', 'Buy one vendor product end to end.', 'A vendor that lets Meridale own the evaluation set and keeps PHI in its environment.'))

DECK3 = DECK('dk-hc-3', 'Business case: prior authorization agent', 'Nadia Haddad + Meridale finance', 'Robert Lindqvist, CFO', 'week 5', [
 {'t': 'What we count, and what we don\'t', 'k': 'two', 'c': ('Counted', ['Specialist time freed', 'Write-offs avoided on documentation denials'], 'Not counted', ['Patients starting care sooner', 'Physician time saved', 'Fewer appeals for R2']), 'n': 'The patient benefit is real but not money in this model.'},
 {'t': 'Three-year view (likely case)', 'k': 'kpis', 'c': [('$10.1M', 'benefit over 3 years'), ('$5.0M', 'cost over 3 years'), ('$5.1M', 'net'), ('$1.8M', 'net from staff time alone')], 'n': 'Every input is a range; the model is in the appendix.', 'tag': '🔶 hypothetical inputs'},
 {'t': 'The range, not one number', 'k': 'bars', 'c': [('P10', 2.04, 7.6, '$2.0M net'), ('P50', 4.44, 7.6, '$4.4M net'), ('P90', 7.42, 7.6, '$7.4M net')], 'n': 'The low case loses $3.2M if every input is at its worst at once; the Monte Carlo rarely draws that.'},
 {'t': 'Kill criteria', 'k': 'bullets', 'c': ['Month 1: evidence finder misses required items in more than 5% of a 200-request sample', 'Month 2: completeness check no better than today on held-out history', 'Month 3: North Star not up 20 points in pilot pods, or any guardrail breached'], 'n': 'Robert asked for these to be reported to him monthly.'}], color='#0f766e')

sec('value', 'Step 7: the business case, with ranges',
FIG('hc-4-value-tree.svg', 'Value tree from North Star to money', 'Two benefits are counted in money: specialist time and avoided write-offs. Faster care is real and left out.')
+ RUN('value_model.py')
+ P('With likely inputs the agent nets about $5.1M over three years; staff time alone nets about $1.8M, which is the number that convinces the CFO. The low case loses money, and we say so; the Monte Carlo shows no losing draws only because all inputs rarely sit at their worst together. '
    'As in every part, model inference is a rounding error. People, privacy and governance are the cost.')
+ DECK3)

DECK4 = DECK('dk-hc-4', 'Privacy, safety and compliance review', 'Nadia Haddad, architect', 'Ana Sousa (privacy), Dr. Helen Okafor (CMO), compliance and the CISO', 'week 6', [
 {'t': 'What the agent may never do', 'k': 'bullets', 'c': ['Decide or suggest whether care is needed', 'Submit a request without a specialist', 'Write clinical notes or change orders', 'Read more of the chart than the payer\'s criteria need'], 'n': 'Enforced by tools and permissions, not by instructions.'},
 {'t': 'Rule map', 'k': 'table', 'c': (['Rule', 'What it means for R1'], [['HIPAA Privacy Rule', 'Minimum necessary use; business associate agreements with every vendor touching PHI'], ['HIPAA changes (final rule, effective 19 Jan 2027)', 'Check what changes for care coordination ⚠️'], ['FDA CDS guidance (Jan 2026)', 'Administrative support is designed to stay outside device rules'], ['CMS-0057-F', 'Payer timelines and denial reasons; APIs from 2027'], ['EU AI Act Art. 6', 'Not relevant to Meridale\'s US-only operations']]), 'n': 'Ana requires a BAA with the model provider and no training on Meridale data.'},
 {'t': 'Top risks and controls', 'k': 'table', 'c': (['Risk', 'Control'], [['Wrong patient\'s document attached', 'Patient match on every excerpt; specialist review'], ['Over-sharing PHI with payers', 'Criteria-driven excerpts only; privacy audit sample'], ['Agent text treated as clinical advice', 'No clinical wording generated; facts quoted from the chart'], ['Injection through faxed documents', 'Document text is data only; tools are read-only']]), 'n': 'Dr. Okafor asked for a monthly sample reviewed by a clinician.'}], color='#be123c')

sec('risk', 'Steps 8 and 9: privacy, safety and the proof plan',
P('Four bodies of rules shape the design:')
+ UL('<b>HIPAA.</b> The Privacy Rule\'s minimum necessary standard limits what is used and disclosed to what the purpose needs (' + A(MINNEC, '45 CFR 164.502(b)') + '), and vendors handling PHI need business associate agreements (' + A(BAA, '45 CFR 164.504(e)') + '). '
     'HHS published a final rule changing the Privacy Rule on 19 November 2026, effective 19 January 2027, aimed at care coordination and individual access (' + A(HIPAA26, 'Federal Register') + '); we could not read its full text, so check what it changes for your use ⚠️.',
     '<b>FDA.</b> The 21st Century Cures Act excludes some clinical decision support software from the device definition; FDA\'s guidance, issued in final form in January 2026, explains the criteria (' + A(FDA, 'FDA') + '). Meridale\'s agent is designed to stay clearly administrative.',
     '<b>CMS.</b> CMS-0057-F sets payer decision timeframes and API requirements (' + A(CMS, 'CMS') + '), which change what the agent will connect to over 2027.',
     '<b>Health IT certification.</b> ONC published a deregulatory final rule on 28 October 2026, effective 28 December 2026, removing and revising certification criteria (' + A(ONC26, 'Federal Register') + '). Check its effect on decision-support transparency requirements in your EHR ⚠️.')
+ DECK4
+ P('Dr. Okafor\'s condition: a clinician reviews a monthly sample of packets for anything that reads like clinical judgement. That review is in Part 3b.'))

sec('arch', 'The design in one picture',
FIG('hc-3-architecture.svg', 'Reference architecture for the prior authorization agent', 'Inputs on the left, the agent in the middle, people on the right. Part 3b takes every box apart.')
+ LES('How it is built: Part 3b', 'The companion article, ' + L('ns-healthcare-build', 'Part 3b: how it is built') + ', explains every component without code: one request hop by hop (animated), data contracts, tools and permissions, model choices, guardrails, evaluation and operations, with the architecture review and the operations handover as decks.'))

sec('queue', 'Will a completeness check really help?',
P('The CFO asked whether checking requests before they go out changes anything, given payers take days anyway. Nadia answered with a simulation of 20,000 standard requests:')
+ RUN('pa_queue_sim.py')
+ P('In this simulation the median time from order to decision falls from about 7 to about 4.5 days, mostly because packets are ready within hours instead of waiting in a queue, and documentation denials fall from about 3.8% to about 1.4%. '
    'The last line is why a specialist reviews every packet: even a 1% rate of wrong attachments would send dozens of wrong documents, some containing another patient\'s information, to payers every month.')
+ HYP('what the agent is allowed to do', 'Assemble, check and track; a specialist submits.', 'Wrong attachments are rare but serious, and payers see every submission.',
      'Auto-submit for simple, high-volume request types after a year of evidence.', 'Twelve months with no wrong attachment reaching review in a request type.'))

DECK5 = DECK('dk-hc-5', 'Pilot results: go / no-go', 'Priya Natarajan, VP revenue cycle', 'board finance and quality committee', 'day 90', [
 {'t': 'Pilot pods vs control pods', 'k': 'table', 'c': (['Measure', 'Pilot', 'Control', 'Gate'], [['Complete within 1 business day', '74%', '41%', '+20 pts ✓'], ['Initial denial rate', '8.1%', '9.0%', 'no worse ✓'], ['PHI excerpts beyond criteria (audit)', '0.3%', 'n/a', '< 1% ✓'], ['Specialist minutes per request', '-46%', '0%', 'n/a']]), 'n': 'All gates met.', 'tag': '🔶 made-up pilot results'},
 {'t': 'What surprised us', 'k': 'bullets', 'c': ['Most gaps were missing clinician notes, not missing forms', 'Three payers\' portals changed layout during the pilot', 'Specialists spent freed time on peer-to-peer scheduling'], 'n': 'Keisha Brown reported specialist feedback from both pods.'},
 {'t': 'Decision', 'k': 'bullets', 'c': ['<b>Go:</b> roll out to all specialists over two quarters', 'Next on the platform: R2 denials and appeals', 'Keep the monthly clinician sample and privacy audit'], 'n': 'Approved, with quarterly reporting to the quality committee.'}], color='#16a34a')

sec('roadmap', 'Step 10: the 90 days, and the decision',
TBL(['Days', 'Work', 'Exit check'], [
    ['1–30', 'Privacy impact assessment and BAAs; read-only EHR and work-queue access; payer rule library for the top 20 request types; 12-month golden set', 'Evidence finder ≥ 95% on a 200-request sample'],
    ['31–60', 'Completeness check, packet builder, tracking; offline test on held-out history; shadow mode', 'Completeness check beats today offline; privacy sign-off'],
    ['61–90', 'Pilot: three specialist pods with the agent, three without, eight weeks', 'North Star +20 pts vs control; guardrails held']])
+ DECK5
+ P('<b>Decision log</b>, every 🔶 in one place:')
+ TBL(['#', 'Decision', 'Owner', 'Reversal trigger'], [
    ['1', 'Rank 32 ideas with balanced weights', 'Nadia, CFO', 'Sponsor change to the CMO'],
    ['2', 'Pick R1; R2 next on the same platform', 'Steering committee', 'Denials are not mostly documentation-related'],
    ['3', 'North Star = complete within 1 business day', 'Priya', 'Payer APIs make submission instant'],
    ['4', 'Configure EHR features, build the gaps', 'CIO, Nadia', 'Vendor offers evaluation and PHI control'],
    ['5', 'No clinical judgement; a specialist submits every request', 'CMO (non-negotiable)', 'None'],
    ['6', 'Criteria-driven excerpts only', 'Chief privacy officer', 'None'],
    ['7', 'Monthly clinician sample review', 'CMO', 'None in year 1']]))

sec('canvas', 'The completed North Star canvas',
CODE('north-star-canvas.md (Meridale, prior authorization)', '''# North Star canvas: Meridale Health (made up) / prior authorization agent
Field mapped:      Health system, 32 ideas (balanced; re-ranked risk-averse and speed)
Pick and why:      R1, #1 in all three profiles; R2 next on the same platform; O4 barely agentic
Tempting but no:   K1-K3 clinical decision agents (device rules, safety); A3 portal replies; R6 billing with payments
Baseline:          ~240k requests/year, ~30 min each, ~7 days order to decision, ~9% initial denials
North Star:        share of requests submitted complete within 1 business day of the order
Guardrails:        denials <= today; minimum necessary PHI; a specialist submits every request; no clinical judgement
Value (3 yrs):     P10 $2.0M  P50 $4.4M  P90 $7.4M; staff time alone nets ~$1.8M
Options weighed:   no AI / buy / EHR features / build -> configure EHR features, build the gaps
Architecture:      fixed plan per order type; criteria-driven evidence finder; completeness check; tracking
Proof:             12 months offline; shadow; 3 pods vs 3 control for 8 weeks
Kill criteria:     evidence finder misses > 5%; no better than today offline; North Star < +20 pts or guardrail breached'''))

sec('next', 'What comes next',
P('Part 3b, ' + L('ns-healthcare-build', 'how it is built') + ', takes the architecture apart component by component. After that: pharma.'))

sec('sources', 'Sources',
UL('Rules: ' + A(CMS, 'CMS-0057-F fact sheet') + '; ' + A(FDA, 'FDA clinical decision support guidance (January 2026)') + '; ' + A(MINNEC, '45 CFR 164.502 (minimum necessary)') + '; ' + A(BAA, '45 CFR 164.504 (business associates)') + '; '
   + A(HIPAA26, 'HIPAA Privacy Rule final rule, 19 Nov 2026') + '; ' + A(ONC26, 'ONC deregulatory final rule, 28 Oct 2026') + '; ' + A(AIA6, 'EU AI Act Article 6') + '.',
   'Evidence, ⚠️ secondary or survey: ' + A(AMA, 'AMA prior authorization survey') + '; ' + A(MGB, 'ambient scribe study (press release)') + '; ' + A(AHA, 'AHA scribe market scan') + '; ' + A(BB, 'vendor prior authorization claims') + '.',
   'Scripts (simulations, made-up inputs): <code>data/code/ns-healthcare/rank_usecases.py</code>, <code>value_model.py</code>, <code>pa_queue_sim.py</code>.'))

ORDER = ['scenario', 'real', 'ideas', 'rank', 'discovery', 'northstar', 'options', 'value', 'risk', 'arch', 'queue', 'roadmap', 'canvas', 'next', 'sources']
SEC[:] = sorted(SEC, key=lambda x: ORDER.index(x[0]))
