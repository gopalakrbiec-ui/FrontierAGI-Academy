HERO = ('Insurers have agent ideas in every corner: broker inboxes, submissions, loss runs, claims, subrogation, certificates, renewals. '
        'We map 32 of them, rank them under three buyer profiles, and take the winner, a commercial submission intake and triage agent, '
        'from today\'s overflowing inbox to a funded pilot. Every meeting where someone decides is shown as the deck they would really present.')
CAV = ('Corvane Insurance, its people, its decks and every one of its numbers are made up. Regulations, products and published figures are real and linked; '
       'vendor and survey figures are marked as claims or ⚠️. Ranking scores are our judgement, and the scripts are simulations with stated assumptions. '
       'Nothing here is legal, regulatory or underwriting advice.')

NAICMAP = 'https://content.naic.org/sites/default/files/legal-adoption-map-ai-model-bulletin.pdf'
NAIC = 'https://content.naic.org/insurance-topics/artificial-intelligence'
AIA = 'https://artificialintelligenceact.eu/annex/3/'
CO = 'https://leg.colorado.gov/bills/sb21-169'
CODEL = 'https://www2.deloitte.com/content/dam/Deloitte/us/Documents/Advisory/us-trustworthy-ai-cdoi-grmf-summary.pdf'
SORT = 'https://sortspoke.com/blog/speed-wins-first-responder-advantage'
FURTHER = 'https://www.furtherai.com/blog/broker-submission-prep-checklist'
CANUW = 'https://canadianunderwriter.ca/2026/07/07/handbook-what-makes-a-great-submission/'
BRIGHTS = 'https://brights.io/blog/agentic-ai-in-insurance'
MSFT = 'https://www.microsoft.com/en-us/microsoft-cloud/blog/financial-services/2026/02/18/from-bottlenecks-to-breakthroughs-how-agentic-ai-is-reshaping-insurance/'
BELKA = 'https://www.lukasbelka.com/posts/the-state-of-agentic-ai-in-insurance/'

sec('scenario', 'The client and the consultant',
SCEN(P('<b>Corvane Insurance</b> is a made-up mid-size commercial property and casualty insurer: middle-market and small-commercial business written through about 900 broker firms, '
       'a US book plus a small EU branch, a policy administration system from one vendor and underwriting documents in another. '
       'Every month roughly 3,400 broker submissions arrive by email, each a bundle of application forms, a schedule of values, loss runs and a covering note.',
       'Its chief underwriting officer, <b>Matteo Ricci</b>, has a growth target and no budget for more underwriters. He hires <b>Inês Carvalho</b>, an AI solution architect at a consultancy, '
       'for a five-week discovery and a 90-day build-and-prove phase.',
       'The people Inês will work with: <b>Aisha Bello</b>, head of commercial underwriting operations; <b>Henrik Dahl</b>, CFO; <b>Yuki Tanaka</b>, CISO; '
       '<b>Rafael Ortiz</b>, chief compliance officer; and <b>Grace Mwangi</b>, who manages broker relationships. Each of them, at some point, sits through one of the decks below.'))
+ P('Inês works the method from ' + L('ns-method', 'Part 0') + ': every idea first, ranked in the open, then one taken all the way. What is new in this part is how the work is shown: '
    'wherever a person in the story makes a decision, you see the slides they were shown. Use ‹ › or swipe, open <b>Speaker notes</b> for what was said, and ⛶ for full screen.'))

sec('real', 'What is real in insurance agents, December 2026',
P('Before the long list, Inês separates what insurers have shown from what vendors promise. The evidence is thinner than the marketing and mostly secondary:')
+ TBL(['Who', 'What', 'Source quality'], [
    ['AIG with McGill and Partners', 'Agentic AI and real-time data to underwrite up to $1.6 billion of specialty premium through a digital broking platform (announced March 2026)', '⚠️ secondary (' + A(BRIGHTS, 'industry blog') + ')'],
    ['CFC', '"Lane Assist" agent pilot live with its cyber team, April 2026', '⚠️ secondary (same blog)'],
    ['Covéa with Shift Technology', 'Fraud tools unified across underwriting, claims and mid-term changes', '⚠️ secondary (same blog)'],
    ['Industry tally', 'Of 65 disclosed agentic use cases, 28% in claims and 17% in underwriting and pricing', '⚠️ secondary (' + A(BELKA, 'analyst post') + ')'],
    ['Microsoft', 'Describes agentic AI moving insurers "from bottlenecks to breakthroughs" in intake, underwriting and claims', 'Vendor view (' + A(MSFT, 'Microsoft blog') + ')']])
+ P('<i>Our reading:</i> claims gets the most attention, but underwriting intake is where documents pile up before anyone with authority has looked at the risk, '
    'and where every public example still keeps the underwriter on the decision.'))

IDEAS = [
 ('Distribution', 'D1', 'Broker email and submission inbox triage', 'Sorts the shared inbox: new business, renewals, endorsements, chasers', 'Email systems, broker hierarchies, many formats'),
 ('Distribution', 'D2', 'Broker quoting assistant (personal lines)', 'Answers rating questions and prepares quotes for agents', 'Rating engines, state rules'),
 ('Distribution', 'D3', 'Cross-sell and renewal outreach', 'Finds gaps in a customer\'s cover and drafts outreach', 'Consent and marketing rules'),
 ('Underwriting', 'U1', 'Commercial submission intake and triage', 'Reads the submission, extracts and enriches it, scores appetite and win chance, ranks the queue', 'Messy documents, policy system, appetite rules, governance'),
 ('Underwriting', 'U2', 'Risk summary and referral memo', 'Drafts the underwriter\'s summary and the referral to a senior underwriter', 'Authority levels, house style'),
 ('Underwriting', 'U3', 'Loss-run extraction and normalisation', 'Turns carrier loss runs in dozens of layouts into one table', 'Layouts vary by carrier'),
 ('Underwriting', 'U4', 'Property risk enrichment', 'Adds hazard, geocoding and imagery data to each location', 'Third-party data licences'),
 ('Underwriting', 'U5', 'Life and health automated decisions', 'Decides cover or price for individuals', 'High-risk under EU AI Act; unfair-discrimination rules'),
 ('Underwriting', 'U6', 'Renewal re-underwriting', 'Re-checks a renewing account against changes and losses', 'Policy and claims history joins'),
 ('Claims', 'C1', 'First notice of loss intake', 'Takes the first report by phone, web or email and opens the claim', 'Channels, coverage lookup'),
 ('Claims', 'C2', 'Claims triage and assignment', 'Scores severity and complexity and routes to the right handler', 'Claims system, handler skills'),
 ('Claims', 'C3', 'Coverage verification', 'Compares the loss with the policy wording and endorsements', 'Wording libraries; coverage disputes'),
 ('Claims', 'C4', 'Auto damage estimate review', 'Checks repair estimates against photos and rules', 'Estimating platforms'),
 ('Claims', 'C5', 'Claims correspondence and status', 'Answers "where is my claim" and drafts letters', 'Regulated timelines and wording'),
 ('Claims', 'C6', 'Subrogation opportunity finder', 'Finds paid claims where a third party may be liable', 'Claims notes, recovery workflow'),
 ('Claims', 'C7', 'Medical bill and treatment review', 'Checks bills and treatment against guidelines', 'Health data rules'),
 ('Claims', 'C8', 'Automated low-value settlement', 'Pays small claims end to end', 'Payment controls, fraud, fairness'),
 ('Fraud / SIU', 'F1', 'SIU referral investigation', 'Builds the file on a suspicious claim for investigators', 'Investigative standards'),
 ('Fraud / SIU', 'F2', 'Document and image tampering checks', 'Flags altered documents and reused photos', 'Forensic tools'),
 ('Policy servicing', 'P1', 'Endorsements and mid-term changes', 'Processes requested changes to a live policy', 'Policy system writes'),
 ('Policy servicing', 'P2', 'Certificates of insurance', 'Issues certificates on request from policy data', 'Templates, additional insureds'),
 ('Policy servicing', 'P3', 'Customer service with policy actions', 'Answers and acts for policyholders', 'Authentication, actions on contracts'),
 ('Policy servicing', 'P4', 'Cancellations and premium audit', 'Handles cancellations and audit paperwork', 'State notice rules'),
 ('Actuarial / reinsurance', 'A1', 'Reinsurance bordereaux reconciliation', 'Matches bordereaux to booked premiums and claims', 'Many cedant formats'),
 ('Actuarial / reinsurance', 'A2', 'Treaty wording comparison', 'Compares treaty wordings year on year', 'Legal review'),
 ('Actuarial / reinsurance', 'A3', 'Catastrophe exposure reports', 'Assembles exposure reports after an event', 'Cat models, deadlines'),
 ('Risk / compliance', 'R1', 'Rate and form filing preparation', 'Drafts regulatory filings', 'State-by-state rules'),
 ('Risk / compliance', 'R2', 'Complaints triage and root cause', 'Classifies complaints and finds patterns', 'Regulatory reporting'),
 ('Risk / compliance', 'R3', 'AI model inventory and governance docs', 'Keeps the AI inventory and test records the regulator expects', 'Governance program'),
 ('Operations', 'O1', 'Staff guideline Q&A', 'Answers staff questions from underwriting guidelines', 'Mostly search'),
 ('Operations', 'O2', 'Premium and commission reconciliation', 'Reconciles broker statements', 'Finance systems'),
 ('Operations', 'O3', 'Legacy policy-system code agent', 'Documents and modernises old policy-system code', 'Testing harness')]
sec('ideas', 'Step 1: all 32 agentic ideas, across the value chain',
P('Inês walks the value chain with each department head. Every idea below passes the agentic filter from Part 0: several steps, tools, a decision under rules, and a hand-off.')
+ TBL(['Stage', 'ID', 'Idea', 'What the agent does', 'Why it needs an FDE / architect'], [list(r) for r in IDEAS])
+ P('As in banking, the list is long and the public evidence column would be mostly empty. The ideas cluster where documents are long and varied: submissions, loss runs, claims files.'))

sec('rank', 'Steps 2 and 3: scores, weights and three buyer profiles',
P('The same eight criteria and three buyer profiles as in banking, with scores written for a mid-size commercial insurer. The script ranks all 32:')
+ RUN('rank_usecases.py')
+ FIG('ins-1-ranking.svg', 'Top 10 insurance ideas by balanced score', 'The top 10 under balanced weights. U1 is first under every buyer profile.')
+ UL('<b>U1, "time to proof" = 5.</b> Every past submission has a known outcome (declined, quoted, bound) and a keyed record in the policy system, so extraction and ranking can be tested on history before anyone changes a process.',
     '<b>U1, "regulatory safety" = 4.</b> Commercial lines triage that only orders the queue is lower risk than personal-lines pricing; the NAIC bulletin still expects governance and testing (below).',
     '<b>U5 life and health decisions, "regulatory safety" = 1.</b> Risk assessment and pricing for natural persons in life and health insurance is listed as high-risk in the ' + A(AIA, 'EU AI Act, Annex III point 5(c)') + ', and Colorado\'s rules target unfair discrimination in life insurance (' + A(CO, 'SB21-169') + ').',
     '<b>O1 guideline Q&A</b> scores well and is barely agentic, exactly as in banking.')
+ HYP('scores and weights', 'Balanced weights as in Part 0; scores as listed.', 'Corvane\'s goal is growth without new headcount, which the balanced profile fits.',
      'A carrier with a regulator\'s finding on underwriting fairness would use the risk-averse profile.', 'A change of sponsor from the CUO to the head of claims would move claims ideas up the list.'))

DECK1 = DECK('dk-ins-1', 'Discovery readout: where agents pay back at Corvane', 'Inês Carvalho, consultant', 'steering committee', 'week 3', [
 {'t': 'Discovery readout', 'k': 'title', 'c': 'Five weeks, nine departments, 32 agentic ideas. Today: the shortlist and what we are not recommending.', 'n': 'Open by restating the brief: growth without new underwriters, no regulatory surprises.'},
 {'t': 'Where the hours go', 'k': 'kpis', 'c': [('~3,400', 'broker submissions a month 🔶'), ('~55 min', 'intake per submission 🔶'), ('~8 days', 'industry average to quote ⚠️'), ('2 of 5', 'underwriter days on non-underwriting work 🔶')], 'n': 'Corvane figures are from our timed sample of 120 submissions; the 8-day figure is a vendor study, flagged as secondary.', 'tag': '🔶 client sample · ⚠️ industry figure'},
 {'t': 'The long list, by stage', 'k': 'table', 'c': (['Stage', 'Ideas', 'Example'], [['Distribution', '3', 'broker inbox triage'], ['Underwriting', '6', 'submission intake and triage'], ['Claims', '8', 'triage, subrogation'], ['Fraud, servicing', '6', 'certificates, endorsements'], ['Actuarial, risk, ops', '9', 'bordereaux, complaints']]), 'n': 'Every idea passed the four-part agentic filter. Full table in the appendix.'},
 {'t': 'Top 5 after three re-rankings', 'k': 'bars', 'c': [('U1 Submission intake + triage', 84.8, 100, '84.8 · #1 in all three profiles'), ('D1 Broker inbox triage', 77.6, 100, '77.6'), ('O1 Guideline Q&A', 77.2, 100, '77.2 · barely agentic'), ('P2 Certificates', 77.2, 100, '77.2'), ('U3 Loss-run extraction', 75.2, 100, '75.2')], 'n': 'Stress that U1 wins under balanced, risk-averse and speed-to-value weights alike.'},
 {'t': 'Tempting, but not first', 'k': 'two', 'c': ('Not now', ['C8 automated settlement: payments and fairness', 'P3 service agent with policy actions', 'U5 life and health decisions: high-risk under the EU AI Act'], 'Later, on the same platform', ['U3 loss runs (part of U1)', 'C2 claims triage', 'C6 subrogation finder']), 'n': 'Ask the committee to agree the "not now" list so it is not re-opened every month.'},
 {'t': 'The ask', 'k': 'bullets', 'c': ['Approve a deep dive on U1 (two weeks)', 'Read-only access to the submission inbox, policy system and appetite guide', 'Name a business owner: Aisha Bello'], 'n': 'Close on the decision you need today.'}])

sec('discovery', 'Discovery: the inbox that decides the book',
P('Inês spends two days with Aisha\'s team. A submission arrives as an email with five to fifteen attachments. An underwriting assistant opens each one, keys the insured\'s details, locations and values from the schedule, '
  'reads the loss runs, checks the appetite guide and only then passes the file to an underwriter. Submissions are worked roughly in the order they arrived; good risks that arrive on a busy Monday wait behind poor ones.')
+ FIG('ins-2-today.svg', 'How a commercial submission is handled today', 'The typical flow. Corvane\'s volumes are made up; the shape matches how industry sources describe it.')
+ FACT('How long quoting takes.', 'A vendor study, relayed in a vendor blog, puts the average submission-to-quote time at 8 days (' + A(SORT, 'source') + '). ⚠️ Secondary; use it as a rough benchmark only.')
+ FACT('Where underwriters\' time goes.', 'A 2021 consultancy survey of underwriters, as cited by a vendor, put about 13% of underwriter time on data entry and gathering for submissions and renewals (' + A(FURTHER, 'source') + '). ⚠️ Secondary.')
+ FACT('The "most submissions are never quoted" claim.', 'Trade press repeats that around 60% of commercial submissions go unquoted (' + A(CANUW, 'example') + '), but one vendor that looked for the underlying study found none with a disclosed method (' + A(FURTHER, 'same source as above') + '). ⚠️ We do not use the figure in the business case.')
+ DECK1
+ P('The committee approves the deep dive on U1. Matteo asks one question that shapes everything after: "Will this decline business without an underwriter seeing it?" The answer becomes a design rule: <b>the agent never declines; it only orders the queue and drafts.</b>'))

DECK2 = DECK('dk-ins-2', 'The pick and the North Star', 'Inês Carvalho, consultant', 'Matteo Ricci, CUO (sponsor)', 'week 4', [
 {'t': 'Why U1, and why not the runners-up', 'k': 'table', 'c': (['Idea', 'Verdict', 'Reason'], [['U1 Submission intake + triage', 'Build first', 'Biggest bottleneck, labelled history, top in every profile'], ['D1 Broker inbox triage', 'Fold into U1', 'Same inbox, smaller value on its own'], ['O1 Guideline Q&A', 'Not first', 'Useful but barely agentic; value hard to measure']]), 'n': 'D1 is a sub-step of U1, so the comparison is really U1 against a chatbot.', 'tag': '🔶 our judgement'},
 {'t': 'Baseline, measured', 'k': 'kpis', 'c': [('55 min', 'median intake (p90 95)'), ('6.2 days', 'median to first quote'), ('38%', 'of in-appetite submissions quoted within 48 h'), ('3.1%', 'declines later overturned on review')], 'n': 'All from the policy and email systems for the last 12 months, plus the timed sample.', 'tag': '🔶 made-up client figures'},
 {'t': 'North Star and guardrails', 'k': 'bullets', 'c': ['<b>North Star:</b> share of in-appetite submissions quoted within 48 hours', '<b>Guardrail 1:</b> wrongly declined risks no higher than today', '<b>Guardrail 2:</b> extraction error rate on key fields ≤ 2%', '<b>Guardrail 3:</b> every decline made by a person, with a reason'], 'n': 'Matteo wanted "premium written" as the North Star; we agreed it lags by months and is moved by pricing too, so it is a result, not the steering number.'},
 {'t': 'Decision needed', 'k': 'quote', 'c': ('If the agent can get every good risk in front of an underwriter within two days, I have my growth without hiring.', 'Matteo Ricci, CUO (made up)'), 'n': 'Matteo signed off the North Star in the meeting.'}], color='#7c3aed')

sec('northstar', 'Steps 4 to 6: the pick, the baseline and the North Star',
P('U1 is first under every buyer profile, so the pick is not contested. The runner-up, broker inbox triage, turns out to be the first step of U1 itself, and the third, guideline Q&A, fails the agentic test in spirit. '
  'The baseline comes from twelve months of email and policy-system timestamps plus a timed sample.')
+ DECK2
+ HYP('North Star', 'Share of in-appetite submissions quoted within 48 hours, with three guardrails.', 'It moves within weeks, is measurable from existing systems and drives growth directly.',
      '"Premium written" or "hit ratio"; both lag and are moved by pricing as well as speed.', 'If brokers report that speed is not why Corvane loses business, the North Star moves to hit ratio.'))

sec('options', 'Options: no AI, buy, configure or build',
TBL(['Option', 'What it means here', 'For', 'Against'], [
    ['No AI first', 'A submission template for brokers, better inbox rules, more assistants', 'Cheap; helps a little', 'Brokers will not change formats for one carrier; does not fix the order of work'],
    ['Buy an intake product', 'One of the specialist submission-ingestion vendors', 'Fast start; pre-trained on common forms', 'Fit with Corvane\'s appetite rules and policy system; limited control of evals and data'],
    ['Configure the policy-admin vendor\'s new agent features', 'Several platform vendors have announced agentic tools (for example Duck Creek in April 2026 ⚠️)', 'Native to the system of record', 'Early; roadmap risk; may not cover email intake'],
    ['Build on Corvane\'s cloud', 'Thin orchestration over the inbox, document store and policy system', 'Full control of evidence, scoring and governance records', 'Needs an FDE team and a running team']])
+ HYP('buy extraction, build the triage', 'Buy a document-extraction service for forms and loss runs; build the orchestration, enrichment, scoring and workbench on Corvane\'s cloud.',
      'Extraction is a commodity that vendors do well; the appetite logic and queue order are Corvane\'s competitive edge and need its own governance.',
      'Buy the whole intake product end to end and accept its scoring.', 'A vendor that exposes its scoring and lets Corvane own the evaluation data would make full buy competitive.'))

DECK3 = DECK('dk-ins-3', 'Business case: submission intake and triage agent', 'Inês Carvalho + Corvane finance', 'Henrik Dahl, CFO', 'week 5', [
 {'t': 'What we count, and what we don\'t', 'k': 'two', 'c': ('Counted', ['Underwriter and assistant hours freed', 'Margin on extra premium bound because more good risks are quoted in time'], 'Not counted', ['Better loss ratio from better risk selection', 'Broker goodwill', 'The "60% never quoted" claim (no source)']), 'n': 'Henrik asked for the conservative version first.'},
 {'t': 'Three-year view (likely case)', 'k': 'kpis', 'c': [('$7.6M', 'benefit over 3 years'), ('$5.2M', 'cost over 3 years'), ('$2.3M', 'net'), ('4%', 'chance of losing money (Monte Carlo)')], 'n': 'Every input is a range; see the appendix for the model.', 'tag': '🔶 hypothetical inputs'},
 {'t': 'The range, not one number', 'k': 'bars', 'c': [('P10', 0.63, 5.2, '$0.6M net'), ('P50', 2.65, 5.2, '$2.7M net'), ('P90', 5.19, 5.2, '$5.2M net')], 'n': 'Even P10 is positive with these inputs, because the time saving alone roughly pays for itself.'},
 {'t': 'Time savings alone', 'k': 'kpis', 'c': [('$0.4M', 'net over 3 years with zero extra premium'), ('$1.6M', 'build in year 1'), ('$1.2M', 'run cost per year'), ('$16k', 'model inference per year')], 'n': 'This is the answer to "what if the growth never comes": it still roughly breaks even.'},
 {'t': 'Kill criteria', 'k': 'bullets', 'c': ['Month 1: extraction accuracy below 95% on key fields after two rounds', 'Month 2: ranking does not beat today\'s order on held-out history', 'Month 3: North Star not up 15 points in pilot pods vs control, or a guardrail breached'], 'n': 'Henrik approved on condition that the kill criteria are reported monthly to him directly.'}], color='#0f766e')

sec('value', 'Step 7: the business case, with ranges',
FIG('ins-4-value-tree.svg', 'Value tree from North Star to money', 'Two benefits are counted in money: hours freed and margin on extra premium. Risk selection is left out.')
+ RUN('value_model.py')
+ P('Two numbers carry the case. With likely inputs the agent nets about $2.3M over three years, and only one Monte Carlo draw in twenty-five loses money. '
    'With no extra premium at all, the time saving alone still nets about $0.4M, which is what makes the CFO comfortable. As in banking, inference is a rounding error; people and governance are the cost.')
+ DECK3)

DECK4 = DECK('dk-ins-4', 'Risk and controls review', 'Inês Carvalho, architect', 'Yuki Tanaka (CISO), Rafael Ortiz (compliance), model risk', 'week 6', [
 {'t': 'What the agent may never do', 'k': 'bullets', 'c': ['Decline, quote or bind', 'Send anything to a broker without a person', 'Write to the policy system except a draft record', 'Use protected characteristics or proxies in the score'], 'n': 'Enforced by permissions, not prompts.'},
 {'t': 'Regulation map', 'k': 'table', 'c': (['Rule', 'What it means for U1'], [['NAIC AI model bulletin (adopted in about half of US states)', 'Written AI program, governance, testing and vendor oversight'], ['EU AI Act Annex III 5(c)', 'Life and health pricing is high-risk; commercial triage is not, but we apply the same controls'], ['Colorado SB21-169 and rules', 'Unfair-discrimination testing culture; life insurance today'], ['Unfair trade practice laws', 'Decisions must be explainable to the broker and regulator']]), 'n': 'Rafael confirmed the EU branch only writes commercial lines.'},
 {'t': 'Top risks and controls', 'k': 'table', 'c': (['Risk', 'Control'], [['Good risk ranked low and never reviewed', 'Floor: every in-appetite submission reviewed within 5 days; weekly audit of the bottom of the queue'], ['Wrong data keyed from a document', 'Field-level evidence links; confidence threshold; assistant confirms low-confidence fields'], ['Bias via proxies (location, industry)', 'Feature review; outcome testing by segment; documented in the AI inventory'], ['Injection through broker emails', 'Email text is data only; tools are read-only']]), 'n': 'Yuki asked for the injection test results before go-live.'},
 {'t': 'Proof plan', 'k': 'bullets', 'c': ['Offline: 12 months of submissions with keyed records and outcomes', 'Shadow: 4 weeks, ranking shown to nobody', 'Pilot: 2 underwriting pods vs 2 control pods for 8 weeks'], 'n': 'Model risk signs off the offline results before shadow starts.'}], color='#be123c')

sec('risk', 'Steps 8 and 9: regulation, risk and the proof plan',
P('Three bodies of rules shape the design:')
+ UL('<b>US: the NAIC AI model bulletin.</b> It asks insurers to keep a written program for AI systems, with governance, risk controls, testing and oversight of third-party vendors. The NAIC\'s own map lists 23 states plus D.C. as having adopted or issued it as of May 2026 (' + A(NAICMAP, 'NAIC adoption map') + '; ' + A(NAIC, 'NAIC AI topic page') + '); later secondary counts are slightly higher.',
     '<b>EU: the AI Act.</b> Annex III lists AI for risk assessment and pricing of natural persons in life and health insurance as high-risk (' + A(AIA, 'Annex III') + '). Commercial-lines triage is outside that point, but Corvane\'s EU branch adopts the same documentation and human-oversight controls.',
     '<b>Colorado.</b> SB21-169 bars unfairly discriminatory use of external consumer data and models (' + A(CO, 'SB21-169') + '); the Division of Insurance\'s governance regulation for life insurers took effect in November 2023 (' + A(CODEL, 'summary') + ' ⚠️ secondary). Not binding on Corvane\'s commercial book, but the testing approach is the reference point.')
+ DECK4
+ P('Rafael\'s condition: an <b>outcome test by segment</b> every quarter, so that if the ranking systematically pushes some industries or locations to the bottom, someone sees it. That test is in Part 2b.'))

sec('arch', 'The design in one picture',
FIG('ins-3-architecture.svg', 'Reference architecture for the submission intake and triage agent', 'Inputs on the left, the agent in the middle, people on the right. Part 2b takes every box apart.')
+ LES('How it is built: Part 2b', 'The companion article, ' + L('ns-insurance-build', 'Part 2b: how it is built') + ', explains every component technically without code: one submission hop by hop, the data contracts, tools and permissions, model choices, the scoring, the guardrails, evaluation and operations, with the architecture review and the operations handover as decks.'))

sec('queue', 'Will ranking the queue really help?',
P('The CFO\'s sharpest question was whether ranking beats what experienced assistants already do by eye. Inês answered with a simulation: a month of synthetic submissions, a fixed number of full reviews, and three ways of choosing which ones get reviewed.')
+ RUN('queue_sim.py')
+ P('Against strict first-in, first-out the gain is enormous, but that is a straw man. Against <b>today\'s quick human skim</b>, ranking binds about 14% to 26% more expected premium, depending on how accurate the scores are, and leaves far fewer strong risks unreviewed. '
    'The last line is the reason for the design rule: even a good "out of appetite" flag is wrong for dozens of submissions a month, so a person confirms every decline.')
+ HYP('what the score is allowed to do', 'Order the queue and flag; never decline.', 'The flags are wrong often enough that automatic declines would breach the guardrail.',
      'Auto-decline only the clearest out-of-appetite classes (for example, excluded industries) after a year of evidence.', 'Twelve months of flags with near-zero overturned declines in a class.'))

DECK5 = DECK('dk-ins-5', 'Pilot results: go / no-go', 'Matteo Ricci, CUO', 'board risk committee', 'day 90', [
 {'t': 'Pilot results vs control pods', 'k': 'table', 'c': (['Measure', 'Pilot pods', 'Control pods', 'Gate'], [['In-appetite quoted within 48 h', '61%', '39%', '+15 pts ✓'], ['Key-field extraction error', '1.4%', 'n/a', '≤ 2% ✓'], ['Declines overturned on review', '2.9%', '3.2%', 'no worse ✓'], ['Underwriter hours on intake', '-58%', '0%', 'n/a']]), 'n': 'All four gates met. The overturned-decline figure is within noise of control.', 'tag': '🔶 made-up pilot results'},
 {'t': 'What surprised us', 'k': 'bullets', 'c': ['Brokers noticed faster follow-ups before they noticed faster quotes', 'Loss runs from three carriers needed custom handling', 'Assistants moved to checking flagged fields and broker follow-up, not data entry'], 'n': 'Grace Mwangi reported broker feedback from 40 firms.'},
 {'t': 'Decision', 'k': 'bullets', 'c': ['<b>Go:</b> roll out to all commercial pods over two quarters', 'Next on the same platform: U3 loss-run extraction as a product line, then C2 claims triage', 'Keep the quarterly outcome test by segment'], 'n': 'The board approved with the condition that the segment test results come to the risk committee.'}], color='#16a34a')

sec('roadmap', 'Step 10: the 90 days, and the decision',
TBL(['Days', 'Work', 'Exit check'], [
    ['1–30', 'Access to inbox, document store and policy system; buy and test extraction; 12-month golden set; governance entry in the AI inventory', 'Extraction ≥ 95% on key fields'],
    ['31–60', 'Enrichment, scoring and the workbench; offline ranking test on held-out history; shadow mode', 'Ranking beats today\'s order offline; model risk sign-off'],
    ['61–90', 'Pilot: two pods with the agent, two without, eight weeks', 'North Star +15 pts vs control; guardrails held']])
+ DECK5
+ P('<b>Decision log</b>, every 🔶 in one place:')
+ TBL(['#', 'Decision', 'Owner', 'Reversal trigger'], [
    ['1', 'Rank 32 ideas with balanced weights', 'Inês, Matteo', 'New sponsor or regulator finding'],
    ['2', 'Pick U1; fold D1 into it', 'Steering committee', 'Brokers say speed is not the issue'],
    ['3', 'North Star = in-appetite quoted within 48 h', 'Matteo', 'Hit ratio proves a better lead indicator'],
    ['4', 'Buy extraction, build triage', 'CIO, Inês', 'Vendor exposes scoring and eval data'],
    ['5', 'Agent never declines or contacts brokers', 'Rafael (non-negotiable)', 'None in year 1'],
    ['6', '5-day review floor for every in-appetite submission', 'Aisha', 'Capacity data shows it is not needed'],
    ['7', 'Quarterly outcome test by segment', 'Rafael, model risk', 'None']]))

sec('canvas', 'The completed North Star canvas',
CODE('north-star-canvas.md (Corvane, submission intake)', '''# North Star canvas: Corvane Insurance (made up) / submission intake and triage agent
Field mapped:      Insurance value chain, 32 ideas (balanced; re-ranked risk-averse and speed)
Pick and why:      U1, #1 in all three profiles; D1 folded in; O1 barely agentic
Tempting but no:   C8 auto settlement; P3 service with policy actions; U5 life & health decisions (EU high-risk)
Baseline:          ~3,400 submissions/month, intake 55 min (p90 95), 38% in-appetite quoted within 48 h
North Star:        share of in-appetite submissions quoted within 48 hours
Guardrails:        wrong declines <= today; key-field errors <= 2%; every decline by a person
Value (3 yrs):     P10 $0.6M  P50 $2.7M  P90 $5.2M; time savings alone net ~$0.4M
Options weighed:   no AI / buy intake product / platform vendor features / build -> buy extraction, build triage
Architecture:      blueprint on Corvane's cloud; fixed intake plan; calibrated appetite x win score; evidence per field
Proof:             12 months offline; 4 weeks shadow; 2 pods vs 2 control for 8 weeks
Kill criteria:     extraction < 95%; ranking no better than today offline; North Star < +15 pts or guardrail breached'''))

sec('next', 'What comes next',
P('Part 2b, ' + L('ns-insurance-build', 'how it is built') + ', takes the architecture apart component by component. After that: healthcare.'))

sec('sources', 'Sources',
UL('Regulation: ' + A(NAICMAP, 'NAIC AI model bulletin adoption map (May 2026)') + '; ' + A(NAIC, 'NAIC artificial intelligence topic page') + '; ' + A(AIA, 'EU AI Act Annex III') + '; ' + A(CO, 'Colorado SB21-169') + '; ' + A(CODEL, 'summary of Colorado\'s life-insurer governance regulation') + ' ⚠️.',
   'Industry figures, all ⚠️ secondary: ' + A(SORT, 'submission-to-quote time') + '; ' + A(FURTHER, 'underwriter time on data entry, and the missing source behind "60% unquoted"') + '; ' + A(CANUW, 'trade-press example of the 60% claim') + '.',
   'Deployments, ⚠️ secondary: ' + A(BRIGHTS, 'AIG and McGill, CFC, Covéa, Duck Creek') + '; ' + A(BELKA, 'tally of disclosed use cases') + '; vendor view: ' + A(MSFT, 'Microsoft') + '.',
   'Scripts (simulations, made-up inputs): <code>data/code/ns-insurance/rank_usecases.py</code>, <code>value_model.py</code>, <code>queue_sim.py</code>. Decks and figures are generated by <code>scripts/generators/north-star/</code> and <code>scripts/diagrams/diagrams_north_star.py</code>.'))

ORDER = ['scenario', 'real', 'ideas', 'rank', 'discovery', 'northstar', 'options', 'value', 'risk', 'arch', 'queue', 'roadmap', 'canvas', 'next', 'sources']
SEC[:] = sorted(SEC, key=lambda x: ORDER.index(x[0]))
