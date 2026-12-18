HERO = ('Banks have no shortage of agent ideas: onboarding, sanctions, credit memos, payment repair, complaints, regulatory change. '
        'We map 32 of them across the value chain, rank them in the open under three buyer profiles, and take the winner, an anti-money-laundering '
        'alert investigation agent, all the way from today\'s alert queue to a business case, an architecture on the bank\'s own cloud and a 90-day plan, '
        'with every made-up choice flagged.')
CAV = ('Harbourline Bank, its people and every one of its numbers are made up. Regulations, products and published results are real and linked; '
       'vendor results are the vendors\' claims. The ranking scores are our judgement, and the scripts are simulations with stated assumptions. '
       'Nothing here is legal or compliance advice.')

FT = 'https://www.fisglobal.com/about-us/media-room/press-release/2026/fis-brings-agentic-ai-to-banking-with-anthropic-starting-with-financial-crimes'
HS = 'https://www.hsbc.com/news-and-views/views/hsbc-views/harnessing-the-power-of-ai-to-fight-financial-crime'
GB = 'https://cloud.google.com/blog/topics/financial-services/how-hsbc-fights-money-launderers-with-artificial-intelligence'
GL = 'https://www.googlecloudpresscorner.com/2023-06-21-Google-Cloud-Launches-AI-Powered-Anti-Money-Laundering-Product-for-Financial-Institutions'
SUB = 'https://alanparis.substack.com/p/ai-in-fincrime-who-signs-for-the'
SIB = 'https://www.beri.net/article/sibos-2026-recap-ai-agents-payment-repair-trade-exceptions-iso-20022-human-release'
SAR = 'https://www.ecfr.gov/current/title-31/subtitle-B/chapter-X/part-1020/subpart-C/section-1020.320'
FDIC = 'https://fdic.gov/frequently-asked-questions-regarding-suspicious-activity-reporting-requirements.pdf'
TD = 'https://www.justice.gov/opa/pr/td-bank-pleads-guilty-bank-secrecy-act-and-money-laundering-conspiracy-violations-18b'
LN = 'https://risk.lexisnexis.com/about-us/press-room/press-release/20230926-global-financial-crime-compliance-costs'
CU = 'https://www.sipa.columbia.edu/detecting-financial-crimes-evaluating-efficacy-automated-transaction-monitoring'
AIA = 'https://artificialintelligenceact.eu/annex/3/'
AMLA = 'https://www.amla.europa.eu/amla-takes-next-step-toward-2027-selection-entities-direct-supervision_en'
JD = 'https://www.jonesday.com/en/insights/2025/07/direct-supervisory-powers-of-the-new-european-antimoney-laundering-authority'
WG = 'https://wolfsberg-group.org/resources/168'
WG2 = 'https://www.learnsignal.com/blog/wolfsberg-group-effective-monitoring-suspicious-activity-part-ii-transitioning-to-innovation-2025-ai-models-guide/'
SR117 = 'https://www.federalreserve.gov/supervisionreg/srletters/sr1107.htm'
SR218 = 'https://www.federalreserve.gov/supervisionreg/srletters/SR2108.htm'
CFPB = 'https://www.consumerfinance.gov/compliance/circulars/circular-2022-03-adverse-action-notification-requirements-in-connection-with-credit-decisions-based-on-complex-algorithms/'

sec('scenario', 'The client and the consultant',
SCEN(P('<b>Harbourline Bank</b> is a made-up mid-size universal bank: about 2.4 million retail and business customers, a commercial lending book, a correspondent banking desk, '
       'a US banking licence and a growing EU subsidiary. It runs a mainstream transaction monitoring system, a separate case manager, and its main workloads on one public cloud.',
       'Its new chief operating officer, <b>Dana Whitfield</b>, has a board mandate: "show us where agents pay back in the next 12 months, and do not create a regulatory problem doing it". '
       'She hires <b>Amaru Quispe</b>, an AI solution architect at a consultancy, for a six-week discovery followed by a 90-day build-and-prove phase.',
       'The people Amaru will work with: <b>Ravi Menon</b>, who runs the 60-person level-1 (L1) financial crime operations team; <b>Sofia Brandt</b>, head of model risk; '
       '<b>Kenji Arai</b>, chief information officer; <b>Lucía Romero</b>, head of internal audit; and the bank\'s BSA/AML officer, <b>Chidi Okonkwo</b>.'))
+ P('Amaru\'s first rule, written on the first slide: <i>"We will look at everything before we pick anything, and we will write down every choice we make so you can challenge it."</i> '
    'That is the method from ' + L('ns-method', 'Part 0') + ', applied to a bank.'))

sec('real', 'What is real in banking agents, December 2026',
P('Before listing ideas, Amaru separates what banks have actually shipped from what vendors say is possible. The evidence is thinner and more specific than the marketing suggests:')
+ TBL(['Who', 'What', 'Result reported', 'Source quality'], [
    ['HSBC with Google Cloud', 'Dynamic Risk Assessment: machine learning replacing parts of rules-based transaction monitoring (not an LLM agent)', 'Two to four times more suspicious activity found, about 60% fewer alerts, analysis of billions of transactions in days instead of weeks', 'Company claims (' + A(HS, 'HSBC') + ', ' + A(GB, 'Google Cloud') + '); no independent audit found'],
    ['Google Cloud', 'AML AI, sold to other banks after the HSBC work', 'Launched June 2023', A(GL, 'Google Cloud press release')],
    ['FIS with Anthropic', 'Financial Crimes AI Agent for AML investigations; BMO and Amalgamated Bank among the first in development', '"Hours to minutes" per investigation', 'Company claim (' + A(FT, 'FIS press release, May 2026') + ')'],
    ['First National Bank of Omaha', 'Agents in AML investigations', 'Investigator time per case roughly halved', '⚠️ secondary (' + A(SUB, 'industry newsletter') + ')'],
    ['Deutsche Bank Private Bank and others', 'Source-of-wealth KYC agent; onboarding agents at several banks', 'Not quantified', '⚠️ secondary (' + A(SUB, 'same newsletter') + ')'],
    ['BNY, BNP Paribas, Deutsche Bank, HSBC, Citi', 'Agents for payment repair and trade exceptions shown at Sibos 2026, with a person releasing the payment', 'Not quantified', '⚠️ secondary (' + A(SIB, 'conference recap') + ')']])
+ P('<i>Our reading:</i> two patterns repeat. First, financial crime operations is where banks are spending first, because the work is high-volume, document-heavy and already measured. '
    'Second, every production example keeps a person on the decision: the agent gathers, drafts and scores; a human releases, files or closes. Any plan that removes that person in year one '
    'is ahead of what banks and their supervisors have shown they accept.'))

IDEAS = [
 ('Onboarding/KYC', 'K1', 'Retail and SME onboarding document agent', 'Collects ID and business documents, checks them against registries, chases what is missing', 'Many channels and registries; KYC rules differ by country', 'Onboarding agents reported at several banks ⚠️'),
 ('Onboarding/KYC', 'K2', 'Corporate KYC and beneficial-ownership research', 'Builds the ownership tree from registries and filings, flags gaps', 'Registry APIs, entity resolution, judgement on control', 'Vendor products exist; few public bank results'),
 ('Onboarding/KYC', 'K3', 'Periodic KYC refresh agent', 'Re-checks existing customers on schedule or trigger, drafts the refresh', 'Back-book data quality; outreach workflows', 'Commonly piloted; little published'),
 ('Onboarding/KYC', 'K4', 'Source-of-wealth narrative (private bank)', 'Assembles evidence and drafts the source-of-wealth story', 'Sensitive data; relationship-manager workflows', 'Deutsche Bank Private Bank ⚠️'),
 ('Financial crime', 'F1', 'AML alert investigation agent', 'Builds the case file for each alert, scores it, drafts the disposition note', 'Many internal systems; model risk; regulator scrutiny', 'FIS/Anthropic (claim), FNBO ⚠️'),
 ('Financial crime', 'F2', 'SAR narrative drafting assistant', 'Drafts the suspicious activity report narrative from the L2 case', 'Quality bar set by FinCEN guidance; legal review', 'Vendors offer it; little public data'),
 ('Financial crime', 'F3', 'Sanctions screening hit disposition', 'Resolves name-screening hits against lists and customer data', 'Strict liability for misses; list nuances', 'Widely piloted'),
 ('Financial crime', 'F4', 'Adverse media screening agent', 'Searches news, filters noise, links articles to the right person', 'Entity resolution across languages', 'Vendor products exist'),
 ('Financial crime', 'F5', 'Scam / authorised push-payment fraud claims', 'Gathers evidence on a scam claim, applies reimbursement rules', 'Rules differ by country (e.g. UK reimbursement)', 'Some bank pilots reported'),
 ('Financial crime', 'F6', 'Mule-network follow-up investigator', 'Takes a network flagged by analytics, works through linked accounts', 'Graph data, cross-team handoffs', 'HSBC work focused on mule networks (Celent) ⚠️'),
 ('Lending', 'L1', 'Commercial credit memo drafting', 'Pulls financials, peers and covenants, drafts the memo for the credit officer', 'Spreading tools, policy, credit committee format', 'Vendor and consultancy claims ⚠️'),
 ('Lending', 'L2', 'Covenant monitoring', 'Reads borrower financial statements, tests covenants, flags breaches', 'Messy PDFs; loan-system integration', 'Commonly piloted'),
 ('Lending', 'L3', 'SME loan pre-underwriting', 'Assembles and assesses an SME application before a credit decision', 'Fair-lending and adverse-action rules', 'Some fintech lenders; regulatory caution'),
 ('Lending', 'L4', 'Mortgage document verification', 'Checks income, assets and property documents against the application', 'Many document types; investor rules', 'Vendor products exist'),
 ('Lending', 'L5', 'Collections and hardship conversations', 'Talks to customers in arrears and proposes options', 'Consumer-protection rules; vulnerable customers', 'Some deployments; high scrutiny'),
 ('Payments & ops', 'P1', 'Payment repair / exception agent', 'Fixes malformed or rejected payments (ISO 20022 fields), a person releases', 'Payment engines, cut-off times, counterpart banks', 'Shown at Sibos 2026 by several large banks ⚠️'),
 ('Payments & ops', 'P2', 'Trade-finance document checking', 'Checks letters of credit and documents against the rules', 'Paper-heavy; specialist rules (UCP 600)', 'Long-running automation efforts'),
 ('Payments & ops', 'P3', 'Reconciliation break investigation', 'Explains why two ledgers disagree and proposes the fix', 'Many source systems', 'Commonly piloted'),
 ('Payments & ops', 'P4', 'Corporate actions processing', 'Reads announcements, updates positions and elections', 'Market data feeds; custody systems', 'Custody banks investing'),
 ('Payments & ops', 'P5', 'Card dispute / chargeback agent', 'Gathers evidence, applies scheme rules, drafts the response', 'Card-scheme rules; consumer-protection timelines', 'Vendor products exist'),
 ('Servicing', 'S1', 'Retail service agent with account actions', 'Answers and acts (freeze card, change limits) for customers', 'Authentication; actions on money', 'Many chat deployments; fewer with actions'),
 ('Servicing', 'S2', 'Relationship-manager meeting prep', 'Briefs the RM on a client: holdings, news, open issues, next steps', 'CRM and data entitlements', 'Common at large banks'),
 ('Servicing', 'S3', 'Complaint triage and root cause', 'Classifies complaints, finds patterns, drafts responses', 'Consumer-duty style obligations', 'Commonly piloted'),
 ('Servicing', 'S4', 'Wealth adviser research assistant', 'Prepares research and suitability notes for advisers', 'Suitability rules; market data licences', 'Large wealth managers have shipped assistants'),
 ('Risk/finance/reg', 'R1', 'Regulatory change mapping', 'Maps new rules to policies, controls and owners', 'Policy libraries are messy', 'Vendor products exist'),
 ('Risk/finance/reg', 'R2', 'Regulatory reporting QA and lineage', 'Traces report figures to source data and flags breaks', 'Data lineage is often missing', 'Hard; few results'),
 ('Risk/finance/reg', 'R3', 'Model validation documentation', 'Drafts validation reports from model artefacts and tests', 'Model risk standards', 'Some pilots'),
 ('Risk/finance/reg', 'R4', 'Internal audit testing agent', 'Pulls samples and evidence, drafts test results', 'Audit methodology; independence', 'Big-four firms investing'),
 ('Risk/finance/reg', 'R5', 'Staff policy and procedure Q&A', 'Answers staff questions from the policy library', 'Mostly search; low integration', 'Very common'),
 ('Risk/finance/reg', 'R6', 'Stress-test / ICAAP narrative drafting', 'Drafts narrative sections from model outputs', 'Annual cycle; senior review', 'Some pilots'),
 ('Technology', 'T1', 'Legacy COBOL modernisation agent', 'Reads, documents and translates core-banking code', 'Huge codebases; testing harness needed', 'Active vendor and bank programmes'),
 ('Technology', 'T2', 'IT incident triage agent', 'Correlates alerts and logs, proposes the likely cause', 'Observability stack access', 'Common across industries')]
sec('ideas', 'Step 1: all 32 agentic ideas, across the value chain',
P('Amaru spends the first two weeks walking the value chain with each department head. Every idea below passed the agentic filter from Part 0 (several steps, tools, a decision under rules, a hand-off). '
  'The "why an FDE" column is the reason a product alone usually does not land without someone who can work inside the bank\'s systems and controls.')
+ TBL(['Stage', 'ID', 'Idea', 'What the agent does', 'Why it needs an FDE / architect', 'Public evidence'], [list(r) for r in IDEAS])
+ P('Two observations from the list. Almost a third of the ideas sit in financial crime and onboarding, which matches where banks report spending. '
    'And the evidence column is mostly empty or secondary: outside a handful of named programmes, banks publish very little about what agents actually achieved.'))

sec('rank', 'Steps 2 and 3: scores, weights and three buyer profiles',
P('Each idea is scored 1–5 on the eight criteria from Part 0. The scores are Amaru\'s judgement after the interviews, and the reasoning for the contested ones is below. '
  'The script ranks all 32 under the balanced weights, then shows where each lands for a risk-averse buyer and a speed-to-value buyer.')
+ HYP('the scores and weights', 'Scores as listed in the script; balanced weights with value at 22%, data readiness and regulatory safety at 14% each.',
      'Harbourline\'s board asked for payback within a year without regulatory trouble, so value, data and regulation dominate.',
      'Run a scoring workshop with the department heads and average their scores, or weight value higher for a growth-focused bank.',
      'A bank under a consent order would weight regulatory safety far higher; a digital bank with clean data would score data readiness higher across the board.')
+ RUN('rank_usecases.py')
+ FIG('2-banking-ranking.svg', 'Top 10 banking ideas by balanced score', 'The top 10 under balanced weights. Only three ideas stay in the top 5 under every buyer profile: F1, P1 and R5.')
+ P('The contested scores, and why:')
+ UL('<b>F1 AML alert investigation, "time to proof" = 5.</b> Banks keep every alert\'s disposition for years. That is a ready-made labelled test set, so the agent can be judged offline on thousands of past alerts before it touches a live case.',
     '<b>F1, "error tolerance" = 3, not 1.</b> A missed suspicious alert is serious, but in this design the agent never closes an alert alone; a person decides every one, so an agent error is caught or diluted by the existing process. Score it 1 if the plan were to auto-close.',
     '<b>F3 sanctions disposition, "error tolerance" = 1.</b> US civil sanctions liability does not depend on intent, so a wrongly cleared true match is costly even once. High value, low tolerance: a second-wave idea.',
     '<b>L3 SME pre-underwriting, "regulatory safety" = 1.</b> Credit decisions trigger adverse-action notice duties in the US (' + A(CFPB, 'CFPB Circular 2022-03') + ' says complex algorithms do not excuse them) and creditworthiness assessment of natural persons is listed as high-risk in the ' + A(AIA, 'EU AI Act, Annex III') + '.',
     '<b>R5 staff policy Q&A, high everywhere.</b> Cheap, safe and quick to prove, so it scores well, which is exactly the trap Part 0 warned about.'))

sec('shortlist', 'Step 4: the shortlist, the pick and the "tempting but no" list',
P('The five ideas Amaru takes to the steering committee:')
+ TBL(['Rank', 'Idea', 'Why it is on the list', 'What worries us'], [
    ['1', 'F1 AML alert investigation agent', 'Biggest operational cost in financial crime; labelled history; strong external evidence', 'Model risk validation; analyst trust; regulator expectations'],
    ['2', 'R5 Staff policy Q&A', 'Cheap, safe, popular', 'Barely agentic; value is diffuse and hard to measure'],
    ['3', 'P1 Payment repair agent', 'High volume, measurable, robust under every profile; peers have shown it', 'Value per case lower than F1; payments team already partly automated'],
    ['4', 'P3 Reconciliation breaks', 'Low risk, clear measure', 'Value depends on how bad today\'s breaks are; needs data plumbing first'],
    ['5', 'T2 IT incident triage', 'Generic and proven across industries', 'Not banking-specific; a platform vendor may solve it for Harbourline anyway']])
+ HYP('pick F1 over R5 and P1', 'Build the AML alert investigation agent first.',
      'It is #1 on the balanced score and in the top 5 for every buyer; R5 fails the agentic filter in spirit (one step, mostly search); P1 has lower value per case and the payments team already automates part of repair.',
      'Start with P1 if the board wants the lowest-risk first win, or with R5 as a cheap warm-up while F1\'s data access is negotiated.',
      'If model risk says validation will take more than six months, P1 becomes the better first build.')
+ P('<b>Tempting but no (for now):</b>')
+ UL('<b>S1 retail service agent with account actions:</b> highest customer visibility, but authentication and actions on money make it a second-year project.',
     '<b>F3 sanctions auto-disposition:</b> strict liability for misses; start with assisted review only, after F1 has proved the bank can validate an agent.',
     '<b>L3 SME pre-underwriting:</b> fair-lending and adverse-action duties, and high-risk under the EU AI Act for natural persons; not a first project.',
     '<b>L5 collections conversations:</b> vulnerable-customer rules and reputational risk outweigh the savings.'))

sec('discovery', 'Discovery: what the alert queue really looks like',
SCEN(P('Week 3. Amaru sits with Ravi\'s L1 team for two days with a stopwatch and a spreadsheet. An analyst opens an alert from the monitoring system, then opens the core banking screen for the account\'s transactions, '
       'the KYC file in a document store, the case manager for prior alerts, a counterparty lookup, an adverse-media tool and a notes field. Most of the 30-odd minutes go on gathering and copying, not on judgement.',
       'Ravi\'s numbers, from the case manager: about 180,000 L1 alerts last year, a median of roughly 35 minutes each, and a backlog that grows every quarter-end. Most alerts are closed as not suspicious; a few percent go to L2 investigation, and some of those become suspicious activity reports (SARs).',
       'Chidi, the BSA officer, adds the constraint that frames everything: "Whatever you build, I sign the SARs and I answer to the examiners. I need to be able to explain every closed alert."'))
+ FIG('3-aml-today.svg', 'How an AML alert is worked today', 'The typical flow. Harbourline\'s volumes are made up; the shape, and the time spent gathering data, match how industry sources describe L1 work.')
+ FACT('The false-positive problem.', 'Industry sources commonly put the share of transaction-monitoring alerts that turn out not to be suspicious at roughly 90–95% or more (for example ' + A(CU, 'Columbia SIPA') + '). ⚠️ We could not trace this figure to a primary measurement; treat it as a widely repeated estimate.')
+ FACT('The deadline.', 'In the US, a bank generally must file a SAR within 30 calendar days of initial detection of facts that may justify one, extendable to a maximum of 60 days if no suspect is identified (' + A(SAR, '31 CFR 1020.320') + '; ' + A(FDIC, 'FDIC FAQ') + '). Backlogs are not just costly; they put that clock at risk.')
+ FACT('The cost of getting monitoring wrong.', 'In October 2024 TD Bank pleaded guilty to Bank Secrecy Act violations; the DOJ said its monitoring left about 92% of transaction volume unmonitored from 2018 to 2024, and the US penalties totalled about $3 billion (' + A(TD, 'US Department of Justice') + '). The lesson for an agent project: reducing work must never quietly reduce coverage.')
+ FACT('The size of the spend.', 'LexisNexis Risk Solutions estimated global financial crime compliance costs at about $206 billion in 2023, mostly people (' + A(LN, 'press release') + '; vendor survey estimate).'))

sec('northstar', 'Steps 5 and 6: the baseline and the North Star',
P('Amaru turns the discovery into a baseline the bank can re-measure at any time from its own case manager:')
+ TBL(['Baseline measure', 'Harbourline (made up)', 'How it is measured'], [
    ['L1 alerts per year', '~180,000, growing ~10% a year', 'Case manager counts'],
    ['Median handling time', '~35 min (p90 ~70 min)', 'Case open-to-close timestamps, cleaned for breaks'],
    ['Escalation to L2', 'a few percent', 'Disposition codes'],
    ['QA disagreement', '~4% of sampled closures', 'Existing QA programme'],
    ['Alerts older than policy target', 'rises every quarter-end', 'Ageing report']])
+ P('The <b>North Star</b>: <b>alerts cleared per L1 analyst-day</b>, measured exactly as today. The <b>guardrails</b>: (1) no increase in missed true positives, measured on a weekly QA re-review sample and on the offline test set; '
    '(2) QA disagreement no higher than today; (3) 100% of closed alerts carry an evidence-linked rationale an examiner can read.')
+ HYP('the North Star and guardrails', 'Alerts cleared per analyst-day, with misses ≤ today, QA disagreement ≤ today and a full audit trail.',
      'It is measurable today, it is the number Ravi already manages, and it converts directly into capacity.',
      'Some banks would choose "SAR quality" or "time from alert to SAR" instead, especially if the regulator has criticised filing timeliness.',
      'An examination finding on SAR timeliness would move the North Star to cycle time.'))

sec('options', 'Options: no AI, buy, configure or build',
P('Before designing anything, Amaru puts four options on one page. This is where clients most often skip a step, and where an FDE most often earns trust by recommending less AI, not more.')
+ TBL(['Option', 'What it means here', 'For', 'Against'], [
    ['No AI first', 'Tune monitoring scenarios and thresholds, segment customers better, fix the case manager\'s screens', 'Cheapest; reduces alerts at source', 'Tuning is slow and needs validation too; does not cut time per alert'],
    ['Replace detection', 'Adopt a machine-learning monitoring product (Google Cloud\'s AML AI is one example)', 'Attacks the false positives directly; HSBC reports fewer alerts (company claim)', 'A detection-model replacement is a long, heavily validated programme; does not help the alerts still produced'],
    ['Buy an investigation agent', 'An investigation agent from the bank\'s core or case-management vendor (FIS announced one)', 'Pre-built integrations if the bank already runs that vendor', 'Fit with Harbourline\'s own case manager; vendor lock-in; limited control over evaluation'],
    ['Build on the bank\'s cloud', 'A thin orchestration layer over the existing monitoring and case systems', 'Full control of evidence, evals and audit trail; reuses the bank\'s platform', 'Needs an FDE team and a running team; the bank owns the model risk']])
+ HYP('build, alongside a tuning workstream', 'Build a thin investigation agent on the bank\'s cloud, and in parallel start a scenario-tuning workstream (no AI).',
      'Harbourline does not run FIS as its core, so a vendor agent would need custom integration anyway; detection replacement is a multi-year programme that does not help this year\'s queue.',
      'A bank already on FIS would likely pilot the vendor agent first; a bank with a weak monitoring system might replace detection before anything else.',
      'A vendor offering native integration with Harbourline\'s case manager and full access to traces and evals would make "buy" competitive.'))

sec('value', 'Step 7: the business case, with ranges',
FIG('5-value-tree.svg', 'Value tree from North Star to money', 'Three drivers move the North Star; three outcomes turn it into money. The guardrails sit beside it, not below it.')
+ P('Amaru\'s model counts only one benefit in money: analyst time freed, valued at loaded cost. Backlog reduction and the ability to absorb alert growth without hiring are real but are left out of the money, '
    'and fine avoidance is not counted at all because it cannot be estimated honestly. Every input is a range, and the model is run three ways plus a Monte Carlo.')
+ RUN('value_model.py')
+ P('How to read it. In the likely case the agent pays back within the three years (net about $2.0M) and year 1 is negative because of the build. The low case loses money, and about one draw in eight of the Monte Carlo is negative, '
    'which Amaru tells the board plainly. The single number that matters most is <b>time saved per alert</b>: break-even needs about 29% with the likely inputs, so the proof plan is designed to measure exactly that.',
    'Inference is small: tens of thousands of dollars a year even at 80,000 tokens per case file. The real costs are people: the build team, the running team and independent validation. '
    'That pattern repeats in almost every regulated use case.')
+ HYP('the cost and benefit inputs', 'Ranges as listed in the script, for example $95k loaded analyst cost, 40% time saved, $1.4M build, $300k a year validation.',
      'Plausible for a mid-size bank in a high-cost market; the time-saved range brackets the vendor claims (much higher) and a cautious internal estimate.',
      'Use the bank\'s own HR costs and a timed sample of 100 alerts with the agent prototype before committing.',
      'A timed prototype sample below 29% time saved stops the build at the end of month one.')
+ YT('which input would you challenge first in front of a CFO?', ['Time saved per alert. It drives most of the variance, and the vendor figures are claims for different banks and processes. Measure it on Harbourline\'s own alerts in shadow mode before you promise anything.']))

sec('buyers', 'Who funds it, who signs and who can stop it',
TBL(['Person (made up)', 'Role in the decision', 'What they need to see'], [
    ['Dana Whitfield, COO', 'Sponsor and budget owner', 'The North Star moving in a controlled pilot; payback range'],
    ['Chidi Okonkwo, BSA/AML officer', 'Can stop it; signs SARs', 'No loss of coverage; explainable closures; no change to SAR ownership'],
    ['Sofia Brandt, model risk', 'Must validate it before production', 'Documentation, testing, ongoing monitoring under the bank\'s model risk policy'],
    ['Ravi Menon, L1 operations', 'Owns the users', 'Less copying, fair targets, no hidden productivity quotas'],
    ['Kenji Arai, CIO', 'Owns the platform', 'Read-only access, security review, cost controls'],
    ['Lucía Romero, internal audit', 'Independent assurance', 'An audit trail and the ability to re-perform a sample']])
+ P('Two regulatory documents shape the conversation in a US bank. The Federal Reserve\'s ' + A(SR117, 'SR 11-7 guidance on model risk management') + ' is the reference for validating models, and the 2021 '
    + A(SR218, 'interagency statement on model risk management for systems supporting BSA/AML compliance') + ' says how that guidance applies to AML systems. '
    '<i>Our reading:</i> both allow risk-based, proportionate validation; neither forbids an LLM-based assistant, but both expect the bank to show how it was tested and how it is monitored.'))

sec('risk', 'Regulation and the risk register',
P('Harbourline operates in the US and the EU, so Amaru maps both:')
+ UL('<b>US, BSA/AML.</b> SAR filing duties and deadlines are unchanged by the agent (' + A(SAR, '31 CFR 1020.320') + '). The bank, not the vendor or the model, is responsible for its programme; TD Bank\'s case shows how supervisors treat monitoring gaps (' + A(TD, 'DOJ') + ').',
     '<b>EU AI Act.</b> Annex III lists creditworthiness assessment of natural persons as high-risk but excludes AI used to detect financial fraud (' + A(AIA, 'Annex III, point 5(b)') + '). Whether AML transaction monitoring falls inside that exclusion is debated by practitioners ⚠️; Amaru advises treating the agent with high-risk-style controls (documentation, logging, human oversight) regardless.',
     '<b>EU AMLA.</b> The new EU Anti-Money Laundering Authority plans to select about 40 high-risk cross-border institutions in 2027 and supervise them directly from 1 January 2028 (' + A(AMLA, 'AMLA') + '; ' + A(JD, 'Jones Day') + '). Harbourline\'s EU subsidiary is unlikely to be selected, but AMLA\'s standards will shape national supervisors\' expectations.',
     '<b>Industry guidance.</b> The Wolfsberg Group\'s 2024 statement on effective monitoring and its 2025 Part II on AI and models support moving beyond rules-only monitoring, with validation and explainability as conditions (' + A(WG, 'Wolfsberg resources') + '; ' + A(WG2, 'summary') + ' ⚠️).')
+ TBL(['Risk', 'How it could happen', 'Control in the design'], [
    ['Missed suspicious activity', 'Analysts trust a low score and skim the fast lane', 'Threshold set by simulation (below); 10% QA re-review of the fast lane; misses tracked weekly'],
    ['Unexplainable closures', 'The narrative states facts not in the evidence', 'Every sentence links to a source record; unsupported sentences blocked; examiners see the links'],
    ['Prompt injection', 'Adverse-media text or payment references contain instructions', 'Tools are read-only; untrusted text never reaches tool selection; see ' + L('agent-failures-injection', 'prompt injection in the wild')],
    ['Tipping off', 'A summary leaks into a customer-facing channel', 'The agent has no customer-facing outputs; network and identity controls'],
    ['Model drift', 'New typologies or products change alert mix', 'Monthly calibration check; re-baseline on new scenarios; validation refresh'],
    ['Cost overrun', 'Very large accounts produce huge case files', 'Token budget per case through the gateway; truncate by rule, never silently']]))

sec('architecture', 'Step 8: the architecture, mapped to the blueprints',
LES('Build it: run this agent', 'The companion notebook, ' + L('ns-banking-lab', 'Part 1b') + ', builds this exact design in 21 cells you can run in your browser: tools behind a gateway, the fixed plan, evidence-linked case files, calibration, the fast lane, an injection test and the release gates.') + 
FIG('4-aml-architecture.svg', 'Reference architecture for the AML alert investigation agent', 'Read-only sources on the left, the agent layer in the middle, people and control on the right. The agent never closes, files or contacts anyone.')
+ P('The design is <b>workflow-first</b>. Every alert gets the same investigation plan (pull the scenario, transactions, KYC file, prior alerts, counterparties, sanctions and media), and the model is allowed a small, bounded number of follow-up lookups when something is unusual. '
    'Two models do different jobs: a <b>decision model</b> returns a calibrated probability that the alert deserves escalation (see ' + L('decision-models-explained', 'decision models explained') + '), '
    'and an <b>LLM</b> writes the case summary, constrained to cite a source record for every factual sentence.')
+ HYP('workflow-first with two models', 'A fixed plan with bounded follow-ups; a decision model for the score and an LLM for the narrative.',
      'Easier to validate and explain than an open-ended agent; the decision model gives a probability the bank can threshold and monitor; the LLM is kept to writing.',
      'Use one frontier LLM for both, accepting harder calibration; or skip the score entirely in phase 1 and only build case files.',
      'If validation finds the decision model\'s calibration unstable across segments, phase 1 ships case files only, with no fast lane.')
+ P('Mapped to the four blueprints, using the components each blueprint article names (Harbourline runs on one of them; the others show the equivalent):')
+ TBL(['Block', 'Google Cloud', 'AWS', 'Azure', 'Open source'], [
    ['Orchestration', 'Vertex AI Agent Engine', 'Strands agents on AgentCore Runtime', 'Agent Framework in Foundry Agent Service', 'LangGraph on Kubernetes'],
    ['Models', 'Vertex AI models or your own', 'Bedrock or SageMaker AI', 'Foundry Models', 'vLLM behind LiteLLM'],
    ['Tool gateway', 'Apigee + MCP servers', 'AgentCore Gateway / API Gateway + MCP', 'API Management + MCP', 'Envoy + MCP servers'],
    ['Evidence and memory', 'Cloud SQL / Firestore, Vertex AI Search', 'DynamoDB, OpenSearch', 'Cosmos DB, Azure AI Search', 'Postgres + pgvector / Qdrant'],
    ['Guardrails', 'Model Armor + own checks', 'Bedrock Guardrails + own checks', 'Content Safety + own checks', 'NeMo Guardrails / Guardrails AI'],
    ['Observability and evals', 'Cloud Trace, OpenTelemetry, eval pipeline', 'CloudWatch, OpenTelemetry', 'Azure Monitor, Foundry evaluations', 'OpenTelemetry + Langfuse']])
+ P('Details for each block are in the ' + L('agentic-blueprint-gcp', 'Google Cloud') + ', ' + L('agentic-blueprint-aws', 'AWS') + ', ' + L('agentic-blueprint-azure', 'Azure') + ' and ' + L('agentic-blueprint-oss', 'open-source') + ' blueprints. '
    'Product names change quickly; check the blueprint articles\' own sources before committing.')
+ HYP('the stack', 'Build on the cloud Harbourline already runs, with the bank\'s existing identity, logging and key management.',
      'Reuses approved controls; security review is faster; no new data-residency questions.',
      'A bank with strict data-sovereignty rules might self-host the open-source stack on its own GPUs.',
      'If the bank\'s chosen cloud cannot keep EU subsidiary data in the EU for the models needed, the EU queue runs on a separate deployment.'))

sec('design', 'Agent design: tools, case file and what it may never do',
P('The tools are all <b>read-only</b> and exposed through one gateway, each with its own scope and logging (see ' + L('agent-protocols-mcp', 'MCP in depth') + '):')
+ TBL(['Tool', 'Reads', 'Limits'], [
    ['get_alert', 'Alert, scenario, triggering transactions', 'One alert per call'],
    ['get_transactions', 'Account transactions for a window', 'Max 180 days; aggregated beyond 5,000 rows'],
    ['get_kyc_profile', 'KYC/CDD file, risk rating, expected activity', 'Masked fields for data not needed'],
    ['get_prior_cases', 'Previous alerts, dispositions, SAR flags', 'Same customer and linked parties only'],
    ['get_counterparties', 'Top counterparties and their own risk flags', 'Two hops maximum'],
    ['screen_names', 'Sanctions and PEP lists (existing screening service)', 'No list editing'],
    ['search_media', 'Adverse-media service results', 'Returned text treated as untrusted']])
+ CODE('case_file.json (shape)', '''{
  "alert_id": "A-2026-118204",
  "escalate_probability": 0.031,
  "lane": "fast",                       // fast if probability < threshold, else full
  "summary": [
    {"text": "Inbound wires from 3 new counterparties in 9 days, total 84,200 USD.",
     "evidence": ["txn:7781023", "txn:7781690", "txn:7783377"]},
    {"text": "Activity is within the expected range on the KYC profile (import business).",
     "evidence": ["kyc:C-55120#expected_activity"]}
  ],
  "checks": {"sanctions": "no match", "adverse_media": "1 article, unrelated namesake"},
  "suggested_disposition": "close - consistent with profile",   // a suggestion; the analyst decides
  "model_versions": {"decision": "dm-2026-11", "writer": "llm-2026-10"},
  "cost_tokens": 61240
}''')
+ P('What the agent may never do: close an alert, change a risk rating, file or edit a SAR, contact a customer, write to any system other than its own evidence store, or follow instructions found inside retrieved text. '
    'These are enforced by the gateway and identity permissions, not by the prompt, following the lesson from ' + L('agent-failures-destructive', 'agents that delete things') + '.'))

sec('evals', 'Step 9: evaluation, the fast lane and where to set the threshold',
P('The offline evaluation uses 24 months of closed alerts with known outcomes. Three things are measured: whether the case file is <b>complete</b> (every required source pulled), whether it is <b>faithful</b> (every sentence supported by its cited record, checked by code and a reviewer sample), '
  'and whether the decision model is <b>calibrated</b> (alerts scored 5% turn out to be escalated about 5% of the time). The release gates follow the ' + L('eval-agent-gates', 'gating article') + '.',
  'The hardest question is the fast lane: below which score can an analyst do a shorter review? The simulation below answers it on synthetic data with the trade-off made explicit. '
  'People reviewing low-score alerts quickly catch fewer true positives (80% in this simulation, against 95% today and 97% with a full case file), and a 10% QA re-review catches some of those.')
+ RUN('triage_sim.py')
+ P('Two results matter. First, even with no fast lane at all, the case file alone cuts analyst hours by about a third in this simulation, because gathering is most of the work. '
    'Second, the fast lane adds more, but only up to a point: above a threshold of about 0.02 the expected misses rise above today\'s. Amaru recommends starting lower, at 0.005, and raising it only with live QA evidence.')
+ HYP('the fast-lane threshold and QA rate', 'Start the fast lane at a score below 0.005, with 10% QA re-review; raise the threshold only after two months of QA data.',
      'The simulation says up to 0.02 is safe on synthetic data, but real calibration drifts; a cautious start protects the guardrail and the BSA officer\'s confidence.',
      'Some banks would run phase 1 with no fast lane at all and bank only the case-file savings.',
      'Live QA showing fast-lane misses above the full-review rate would close the fast lane immediately.')
+ YT('why does the simulation assume people catch fewer true positives in the fast lane?', ['Because they will: a short review of a low-scored alert invites trust in the score. Modelling that honestly is what makes the threshold defensible to a regulator, and it is why the QA re-review exists.']))

sec('run', 'Running it: monitoring, cost and incidents',
UL('<b>Daily:</b> cost per case and tokens per case through the ' + PG('llm-gateway', 'gateway') + '; tool failures; share of case files with missing sources.',
   '<b>Weekly:</b> QA re-review results for both lanes; misses found by L2 or QA; analyst feedback on wrong or useless summaries.',
   '<b>Monthly:</b> calibration by customer segment and scenario; drift in alert mix; a report to model risk.',
   '<b>On incident:</b> any closed alert later found suspicious is replayed through the agent with its exact versions, and the root cause goes to the eval set, as in the ' + L('agent-failures-playbook', 'incident playbook') + '.')
+ P('Who runs it: a product owner in financial crime operations, two ML/LLM engineers, and QA reviewers drawn from senior L1 analysts. That is the "running team" line in the business case.'))

sec('roadmap', 'Step 10: the 90-day plan, the pilot and the kill criteria',
TBL(['Days', 'Work', 'Exit check'], [
    ['1–30', 'Baseline from the case manager; read-only access to the seven sources; build the 24-month eval set; architecture and security sign-off; model risk agrees the validation plan', 'Timed sample of 100 alerts with a prototype case file shows ≥ 29% time saved'],
    ['31–60', 'Build the case file and decision model; offline evaluation; shadow mode on live alerts (analysts work as today)', 'Offline gates met: completeness ≥ 98%, faithfulness ≥ 99% of sampled sentences, calibration within agreed bands'],
    ['61–90', 'Controlled pilot: two L1 pods use the agent, two comparable pods do not; fast lane at 0.005 with 10% QA', 'North Star up ≥ 25% vs control pods; misses and QA disagreement no worse; audit can re-perform a sample']])
+ P('<b>Kill criteria</b>, agreed in week 1: the timed sample shows less than 29% time saved; offline faithfulness stays below 99% after two improvement rounds; model risk cannot agree a validation approach within 60 days; '
    'or pilot misses exceed the control pods\'. Any one of these stops the build or shrinks it to case files only.')
+ P('<b>People:</b> Dana and Ravi agree in advance that freed capacity first absorbs alert growth and clears the backlog, and that no roles are cut during the pilot. '
    'This is a hypothetical decision, but it is also the most common reason pilots fail: analysts will not help improve a tool they think will replace them. See ' + L('ent-agents-jobs', 'agents and jobs') + '.'))

sec('log', 'Decision log',
TBL(['#', 'Decision', 'Type', 'Owner', 'Reversal trigger'], [
    ['1', 'Score and weight 32 ideas; balanced weights', '🔶', 'Amaru, COO', 'New board priority'],
    ['2', 'Pick F1 over R5 and P1', '🔶', 'Steering committee', 'Validation longer than 6 months → P1 first'],
    ['3', 'North Star = alerts per analyst-day, with three guardrails', '🔶', 'COO, BSA officer', 'Exam finding on SAR timeliness'],
    ['4', 'Build on the bank\'s cloud + parallel tuning workstream', '🔶', 'CIO', 'Vendor with native case-manager integration and full eval access'],
    ['5', 'Workflow-first design, decision model + LLM writer', '🔶', 'Amaru, model risk', 'Unstable calibration → case files only'],
    ['6', 'Read-only tools; agent never closes or files', 'Policy (non-negotiable)', 'BSA officer', 'None in year 1'],
    ['7', 'Fast lane starts at 0.005 with 10% QA', '🔶', 'L1 head, model risk', 'Fast-lane misses above full review'],
    ['8', 'Capacity absorbs growth; no role cuts in pilot', '🔶', 'COO, HR', 'Board decision after 12 months']]))

sec('canvas', 'The completed North Star canvas',
CODE('north-star-canvas.md (Harbourline, AML alerts)', '''# North Star canvas: Harbourline Bank (made up) / AML alert investigation agent
Field mapped:      Banking value chain, 32 ideas, ranked (balanced weights; re-ranked risk-averse and speed)
Pick and why:      F1 AML alert investigation; beat R5 (not really agentic) and P1 (lower value per case)
Tempting but no:   S1 account actions (auth + money); F3 sanctions auto-clear (strict liability);
                   L3 SME pre-underwriting (fair lending, EU AI Act high-risk); L5 collections (vulnerability)
Baseline:          ~180k alerts/yr (+10%/yr), median ~35 min (p90 ~70), QA disagreement ~4%
North Star:        alerts cleared per L1 analyst-day
Guardrails:        misses <= today; QA disagreement <= today; 100% evidence-linked rationales
Value (3 yrs):     P10 -$0.2M  P50 $1.8M  P90 $4.1M; break-even needs 29% time saved per alert
Options weighed:   tune rules (parallel) / replace detection (later) / buy vendor agent / build -> build
Architecture:      bank's cloud blueprint; fixed plan + bounded follow-ups; decision model + LLM writer;
                   7 read-only tools via MCP gateway; evidence store with per-sentence links
Proof:             offline on 24 months of alerts; shadow 4 weeks; pilot 2 pods vs 2 control pods
Gates:             >=29% time saved (sample); completeness >=98%; faithfulness >=99%; North Star +25% vs control
Kill criteria:     any gate missed after two rounds; validation not agreed in 60 days; pilot misses > control
Decision log:      8 decisions, 7 hypothetical (above)'''))

sec('next', 'What comes next',
P('The same method on <b>insurance</b> next: the long list of agentic ideas across underwriting, claims, distribution and operations, ranked, and a deep dive on whichever wins. '
  'If you want to try the banking ranking with your own weights, change the numbers in <code>rank_usecases.py</code> and run it; the scripts use only the Python standard library.'))

sec('sources', 'Sources',
UL('HSBC: ' + A(HS, 'Harnessing the power of AI to fight financial crime') + '; Google Cloud: ' + A(GB, 'How HSBC fights money launderers with AI') + ', ' + A(GL, 'AML AI launch (June 2023)') + '. Company claims.',
   'FIS: ' + A(FT, 'FIS brings agentic AI to banking with Anthropic, starting with financial crimes') + ' (May 2026). Company claims.',
   '⚠️ Secondary: ' + A(SUB, 'AI in FinCrime: who signs for the KYC agent?') + ' (bank deployments named there); ' + A(SIB, 'Sibos 2026 recap on payment-repair agents') + '.',
   'US rules: ' + A(SAR, '31 CFR 1020.320 (SAR filing)') + '; ' + A(FDIC, 'FDIC SAR FAQ') + '; ' + A(SR117, 'Federal Reserve SR 11-7') + '; ' + A(SR218, 'SR 21-8 interagency statement on model risk for BSA/AML systems') + '; ' + A(CFPB, 'CFPB Circular 2022-03') + '.',
   'Enforcement: ' + A(TD, 'US DOJ, TD Bank guilty plea (October 2024)') + '.',
   'EU: ' + A(AIA, 'AI Act Annex III') + '; ' + A(AMLA, 'AMLA, toward the 2027 selection for direct supervision') + '; ' + A(JD, 'Jones Day on AMLA\'s direct supervisory powers') + '.',
   'Industry: ' + A(WG, 'Wolfsberg Group resources') + '; ' + A(WG2, 'summary of Wolfsberg Part II (2025)') + ' ⚠️; ' + A(LN, 'LexisNexis Risk Solutions, True Cost of Financial Crime Compliance (2023)') + '; ' + A(CU, 'Columbia SIPA on transaction monitoring') + ' ⚠️.',
   'Scripts (simulations, made-up inputs): <code>data/code/ns-banking/rank_usecases.py</code>, <code>value_model.py</code>, <code>triage_sim.py</code>. Diagrams: <code>scripts/diagrams/diagrams_north_star.py</code>.'))

sec('hop', 'One alert, hop by hop',
SCEN(P('Alert A-2026-118204 fires at 02:14 on a Tuesday: a small import business received wires from three new counterparties in nine days, tripping the "new counterparty velocity" scenario.'))
+ TBL(['Step', 'What happens', 'Time (simulated)', 'Who'], [
    ['1', 'The monitoring system writes the alert to the case manager; an event reaches the agent\'s queue', 'seconds', 'Systems'],
    ['2', 'The orchestrator runs the fixed plan: get_alert, get_transactions (90 days), get_kyc_profile, get_prior_cases', '~20 s', 'Agent'],
    ['3', 'Counterparty lookup finds one counterparty with a prior alert at another customer; the plan allows one follow-up: get_prior_cases on that counterparty', '~8 s', 'Agent'],
    ['4', 'screen_names and search_media: no sanctions match; one article about a different person with the same name', '~10 s', 'Agent'],
    ['5', 'The decision model scores the assembled features: 0.031 (above the 0.005 fast-lane threshold, so full review)', '< 1 s', 'Agent'],
    ['6', 'The LLM writes the summary; a checker drops any sentence without a source link; the case file is attached to the alert', '~15 s', 'Agent'],
    ['7', 'At 09:05 an analyst opens the alert with the case file already there, checks the counterparty link, notes the namesake, and closes it with the agent\'s rationale edited', '~14 min instead of ~35', 'Analyst'],
    ['8', 'The closure, the edits and every model and tool version are kept for QA, audit and examiners', 'automatic', 'Systems']])
+ P('The analyst\'s 14 minutes are spent on the one thing that needed judgement: whether the counterparty with a prior alert matters here. Everything else was gathering, and the agent did it overnight.'))

sec('data', 'The data plan: access, quality and entity resolution',
P('Most of the first month goes on data, not models. Amaru\'s team needs read access to seven systems owned by four teams, and each one has its own approval path. Three problems come up, as they do in most banks:')
+ UL('<b>Identity across systems.</b> The same customer has different identifiers in core banking, the KYC store and the case manager. The agent needs a reliable join, so the first deliverable is a small entity-resolution service with tested matching rules, not a model.',
     '<b>Stale KYC.</b> Some KYC files are years old. The agent must say so ("profile last refreshed 2019") rather than treat old expected-activity figures as current. That observation later feeds idea K3, periodic KYC refresh.',
     '<b>History for the eval set.</b> Old alerts were closed with free-text notes of uneven quality. The eval set uses the disposition code (closed or escalated) as ground truth and only uses the notes to understand edge cases.')
+ HYP('masking and minimisation', 'The agent sees only fields its tools need; national ID numbers and full card numbers are masked before reaching any model.',
      'Data minimisation under privacy law and the bank\'s own policy; it also lowers the impact of a leak.',
      'Some banks would run the models inside their own network on open-weight models to avoid sending any customer data to a provider.',
      'A privacy assessment finding that even masked case files are too sensitive for a hosted model would move inference to the bank\'s own GPUs.'))

sec('security', 'Security and privacy review',
TBL(['Question the CISO asks', 'Answer in the design'], [
    ['Can the agent change anything?', 'No. Every tool is read-only; the only write is to its own evidence store, under a separate identity.'],
    ['What if retrieved text contains instructions?', 'Media and payment-reference text is passed as quoted data to the writer only; it never selects tools. Red-team cases with injected instructions are in the eval set.'],
    ['Where does customer data go?', 'To the model endpoint in the bank\'s cloud region, under the bank\'s keys; prompts and outputs are logged in the bank\'s own store with the same retention as case records.'],
    ['Who can see the case files?', 'The same entitlements as the case manager; no new access paths.'],
    ['How is cost bounded?', 'A per-case token budget and a daily budget at the gateway; overruns alert the run team and fall back to "case file incomplete, review manually".']])
+ P('These answers come from the guardrail and tool chapters of the blueprint articles; the point of mapping to a blueprint is that most of the security review has been done before, on the platform, not invented for this agent.'))

sec('premortem', 'Pre-mortem: it is a year later and the project failed. Why?',
P('Amaru runs this exercise with the steering committee in week 2. Each person writes the most likely reason the project failed; the team then designs against the top answers.')
+ TBL(['Imagined failure', 'Likelihood (our reading)', 'Design response'], [
    ['Analysts did not trust the summaries and re-gathered everything anyway', 'High', 'Evidence links on every sentence; analysts in the design loop from week 3; time measured, not surveyed'],
    ['Model risk validation took nine months', 'Medium–high', 'Validation plan agreed in month 1; case-file-only release possible without the score'],
    ['A missed case reached an examiner', 'Low–medium', 'Cautious threshold, QA re-review, misses tracked weekly, kill criterion'],
    ['Costs grew with alert volume and long case files', 'Low', 'Token budgets; inference is small relative to people costs anyway'],
    ['The sponsor left and the programme lost air cover', 'Medium', 'Second sponsor (BSA officer) named; monthly results to the board risk committee']]))

sec('change', 'Change management: the analysts\' side of the story',
P('An investigation agent changes the L1 job from gatherer to reviewer. That is a real change, and Ravi\'s team will judge the project by how it feels on a Tuesday afternoon, not by the business case.')
+ UL('<b>Co-design:</b> four analysts join the build as paid design partners; they write the first version of what a "good case file" contains.',
     '<b>Training:</b> two half-days: how the case file is built, how to challenge it, and how the score is calibrated (with examples where it is wrong).',
     '<b>Targets:</b> productivity targets are not raised during the pilot; the pilot measures, it does not squeeze.',
     '<b>Career path:</b> QA reviewer and "agent trainer" roles for senior analysts, so expertise moves up rather than out.',
     '<b>Feedback button:</b> every case file has "wrong", "missing" and "useless" buttons; the run team reviews them weekly.')
+ P('<i>Our reading:</i> the evidence across industries (see ' + L('ent-agents-jobs', 'agents and jobs') + ') is that augmentation programmes that skip this step see the tool quietly ignored.'))

sec('commercial', 'How the consultancy gets paid',
P('A detail clients ask about and articles usually skip. Amaru\'s firm proposes three commercial models:')
+ TBL(['Model', 'How it works', 'Good for', 'Risk'], [
    ['Fixed fee per phase', 'Discovery, build-and-prove, scale priced separately', 'Clear budget; easy procurement', 'The consultancy is paid even if the pilot fails'],
    ['Time and materials', 'Pay for people-days used', 'Uncertain scope', 'Open-ended cost'],
    ['Fee plus outcome bonus', 'Lower fixed fee, bonus if the pilot gate (North Star +25% with guardrails met) is passed', 'Aligns incentives', 'Disputes over measurement unless the North Star is defined up front']])
+ HYP('fee plus outcome bonus', 'Fixed fee for discovery; build-and-prove at a reduced fee plus a bonus tied to the pilot gate.',
      'The North Star and guardrails are measured from the bank\'s own case manager, so the bonus is auditable.',
      'Many banks\' procurement rules only allow fixed fees; then the gate is written into the statement of work as an acceptance criterion instead.',
      'If the bank cannot share the case-manager data needed to measure the gate, the bonus model is dropped.')
+ P('See ' + L('ent-agents-consulting', 'is there room for AI consulting?') + ' for how firms buy this work more broadly.'))

sec('outcomes', 'What success looks like at 6 and 12 months',
TBL(['When', 'If it is working', 'If it is not'], [
    ['Month 3 (end of pilot)', 'Pilot pods clear ≥ 25% more alerts per analyst-day; misses no worse; model risk validation signed for production', 'Gate missed: case files only, or stop'],
    ['Month 6', 'All L1 pods on the agent; fast lane threshold reviewed with live QA data; backlog back inside policy', 'Adoption below 70% of alerts: find out why before scaling further'],
    ['Month 12', 'Alert growth absorbed without new L1 hires; second use case (P1 payment repair) in pilot on the same platform', 'Re-run the ranking with what was learned; the platform still serves the next use case']])
+ P('The second-year benefit is often bigger than the first use case: the gateway, evidence store, eval pipeline and validation approach are reused, so the next agent costs a fraction of the first. '
    'That is why the ranking is kept and re-run, not thrown away after the first pick.'))

sec('wave2', 'After F1: sequencing the next three',
TBL(['Order', 'Idea', 'Why then', 'What it reuses'], [
    ['2', 'P1 Payment repair', 'Robust under every profile; peers have shown it; lower risk', 'Gateway, evals, run team'],
    ['3', 'K3 Periodic KYC refresh', 'F1 exposes stale KYC files; refresh fixes the input F1 depends on', 'Entity resolution, KYC tools, evidence store'],
    ['4', 'F2 SAR narrative drafting', 'Once case files are trusted, L2 can start from them', 'Case files, faithfulness checks, model risk approach']])
+ HYP('the sequence', 'P1, then K3, then F2.', 'Each reuses most of the platform and the trust built by the one before.',
      'A bank with a KYC remediation order would put K3 first.', 'A regulator\'s finding on KYC quality moves K3 ahead of P1.'))

ORDER = ['scenario', 'real', 'ideas', 'rank', 'shortlist', 'discovery', 'northstar', 'options', 'value', 'buyers', 'risk', 'architecture', 'hop', 'design', 'data', 'security',
         'evals', 'run', 'premortem', 'change', 'commercial', 'roadmap', 'outcomes', 'wave2', 'log', 'canvas', 'next', 'sources']
SEC[:] = sorted(SEC, key=lambda x: ORDER.index(x[0]))

# ---- Decision decks (added 18 Dec 2026): the slides each party would present, attached to the section where the decision is made
_BD = {
 'shortlist': DECK('dk-bank-1', 'Discovery readout: where agents pay back at Harbourline', 'Amaru Quispe, consultant', 'steering committee', 'week 4', [
  {'t': 'Discovery readout', 'k': 'title', 'c': 'Six weeks, eleven departments, 32 agentic ideas. Today: the five we would build, and the four we would not.', 'n': 'Restate Dana\'s mandate: payback in 12 months, no regulatory problem.'},
  {'t': 'Top 5 after three re-rankings', 'k': 'bars', 'c': [('F1 AML alert investigation', 80.4, 100, '80.4 · top 5 in every profile'), ('R5 Staff policy Q&A', 77.2, 100, '77.2 · barely agentic'), ('P1 Payment repair', 73.6, 100, '73.6 · top 5 in every profile'), ('P3 Reconciliation breaks', 73.6, 100, '73.6'), ('T2 IT incident triage', 73.6, 100, '73.6 · not banking-specific')], 'n': 'Only F1, P1 and R5 stay in the top 5 under balanced, risk-averse and speed-to-value weights.', 'tag': '🔶 our scores'},
  {'t': 'Tempting, but not first', 'k': 'two', 'c': ('Not now', ['S1 retail service agent with account actions', 'F3 sanctions auto-disposition', 'L3 SME pre-underwriting (EU high-risk)', 'L5 collections conversations'], 'Why', ['Actions on money and authentication', 'Strict liability for misses', 'Fair-lending and adverse-action duties', 'Vulnerable-customer and reputational risk']), 'n': 'Ask the committee to agree the "not now" list so it is not re-opened monthly.'},
  {'t': 'The ask', 'k': 'bullets', 'c': ['Approve F1 for a deep dive', 'Read-only access to the case manager and the seven evidence sources', 'Model risk to nominate a validator now, not at the end'], 'n': 'Sofia Brandt agreed to assign a validator in week 5.'}]),
 'northstar': DECK('dk-bank-2', 'The pick and the North Star', 'Amaru Quispe, consultant', 'Dana Whitfield, COO (sponsor)', 'week 5', [
  {'t': 'Baseline, measured', 'k': 'kpis', 'c': [('~180k', 'L1 alerts a year, +10%/yr'), ('~35 min', 'median handling (p90 ~70)'), ('~4%', 'QA disagreement'), ('rising', 'alerts past target at quarter-end')], 'n': 'All from the case manager; re-measurable at any time.', 'tag': '🔶 made-up client figures'},
  {'t': 'North Star and guardrails', 'k': 'bullets', 'c': ['<b>North Star:</b> alerts cleared per L1 analyst-day', '<b>Guardrail 1:</b> no increase in missed true positives', '<b>Guardrail 2:</b> QA disagreement no higher than today', '<b>Guardrail 3:</b> 100% of closures carry an evidence-linked rationale'], 'n': 'Chidi Okonkwo asked for guardrail 3 to be non-negotiable.'},
  {'t': 'What the agent will never do', 'k': 'bullets', 'c': ['Close an alert', 'File or draft-and-send a SAR', 'Contact a customer', 'Write to any system except its own case-file store'], 'n': 'Read-only tools; enforced by identity and network, not prompts.'},
  {'t': 'Decision needed', 'k': 'quote', 'c': ('If L1 can clear more alerts without missing more, I can absorb next year\'s growth without hiring.', 'Dana Whitfield, COO (made up)'), 'n': 'Dana signed off the North Star in the meeting.'}], color='#7c3aed'),
 'value': DECK('dk-bank-3', 'Business case: AML alert investigation agent', 'Amaru Quispe + Harbourline finance', 'Dana Whitfield, COO, and the CFO\'s office', 'week 6', [
  {'t': 'What we count, and what we don\'t', 'k': 'two', 'c': ('Counted', ['Analyst time freed, at loaded cost'], 'Not counted', ['Backlog reduction', 'Absorbing growth without hiring', 'Fines avoided (cannot be estimated honestly)']), 'n': 'Finance asked for the conservative version first.'},
  {'t': 'Three-year view (likely case)', 'k': 'kpis', 'c': [('$7.0M', 'benefit over 3 years'), ('$5.0M', 'cost over 3 years'), ('$2.0M', 'net'), ('13%', 'chance of losing money (Monte Carlo)')], 'n': 'Year 1 is negative because of the build.', 'tag': '🔶 hypothetical inputs'},
  {'t': 'The range, not one number', 'k': 'bars', 'c': [('P10', 0.1, 4.2, '−$0.2M net'), ('P50', 1.76, 4.2, '$1.8M net'), ('P90', 4.12, 4.2, '$4.1M net')], 'n': 'P10 is slightly negative; say so plainly.'},
  {'t': 'The one number to prove', 'k': 'kpis', 'c': [('29%', 'time saved per alert to break even'), ('40%', 'our likely assumption'), ('$22–52k', 'inference per year'), ('people', 'are the real cost')], 'n': 'Month 1 measures time saved on 100 real alerts before anything else is built.'}], color='#0f766e'),
 'risk': DECK('dk-bank-4', 'Risk and controls review', 'Amaru Quispe, architect', 'Chidi Okonkwo (BSA/AML), Sofia Brandt (model risk), Lucía Romero (audit)', 'week 7', [
  {'t': 'Regulation map', 'k': 'table', 'c': (['Rule', 'What it means for F1'], [['31 CFR 1020.320 (SAR rule)', 'Filing duties and deadlines unchanged; the bank owns the programme'], ['SR 11-7 + 2021 BSA/AML interagency statement', 'Risk-based validation, documentation and monitoring'], ['EU AI Act Annex III 5(b)', 'Fraud detection excluded; AML scope debated ⚠️ → high-risk-style controls anyway'], ['AMLA (direct supervision from 2028)', 'Sets expectations for national supervisors']]), 'n': 'Chidi confirmed SAR ownership stays with his team.'},
  {'t': 'Top risks and controls', 'k': 'table', 'c': (['Risk', 'Control'], [['Missed suspicious activity in the fast lane', 'Threshold from simulation; 10% QA re-review; weekly misses'], ['Unexplainable closures', 'Every sentence linked to a source record; unsupported sentences blocked'], ['Prompt injection via adverse media or payment text', 'Read-only tools; untrusted text never selects tools'], ['Drift as typologies change', 'Monthly calibration check; validation refresh']]), 'n': 'Lucía asked to re-perform a sample of closures from the audit trail alone.'},
  {'t': 'Validation plan (model risk)', 'k': 'bullets', 'c': ['Offline: 24 months of alerts with known outcomes', 'Shadow: live alerts, analysts work as today', 'Pilot: 2 pods vs 2 control pods', 'Ongoing: monthly calibration, quarterly QA review'], 'n': 'Sofia agreed the plan within the 60-day kill criterion.'}], color='#be123c'),
 'roadmap': DECK('dk-bank-5', 'Pilot results: go / no-go', 'Dana Whitfield, COO', 'board risk committee', 'day 90', [
  {'t': 'Pilot pods vs control pods', 'k': 'table', 'c': (['Measure', 'Pilot', 'Control', 'Gate'], [['Alerts cleared per analyst-day', '+31%', '0%', '≥ +25% ✓'], ['Missed true positives (QA re-review)', '0.17%', '0.18%', 'no worse ✓'], ['QA disagreement', '3.8%', '4.1%', 'no worse ✓'], ['Closures with evidence-linked rationale', '100%', 'n/a', '100% ✓']]), 'n': 'All gates met; miss rates are within noise of each other.', 'tag': '🔶 made-up pilot results'},
  {'t': 'What surprised us', 'k': 'bullets', 'c': ['Analysts used the case file even on alerts they escalated', 'Correspondent-banking alerts needed a separate evidence source', 'The fast lane at 0.005 was conservative; simulation supports up to 0.02'], 'n': 'Threshold changes go back through model risk.'},
  {'t': 'Decision', 'k': 'bullets', 'c': ['<b>Go:</b> roll out to all L1 pods over two quarters', 'Keep the fast lane at 0.005 until 6 months of QA data', 'Next on the same platform: P1 payment repair'], 'n': 'Approved, with quarterly reporting of misses to the committee.'}], color='#16a34a')}
SEC[:] = [(i, t, b + _BD.get(i, '')) for i, t, b in SEC]
_BD2 = {'architecture': LES('How it is built: Part 1c', 'The companion article, ' + L('ns-banking-build', 'Part 1c: how it is built') + ', explains every component without code: one alert hop by hop (animated), the data contracts, tools and permissions, model choices, guardrails, validation and operations, with the architecture review and the operations handover as decks.')}
SEC[:] = [(i, t, b + _BD2.get(i, '')) for i, t, b in SEC]
