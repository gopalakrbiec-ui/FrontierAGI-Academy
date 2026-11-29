HERO = 'The same agent technology lands very differently in a bank, a hospital, a telecom operator or a government office. This part goes industry by industry: the workflows agents are taking first, who is deploying, what the companies themselves have said, and what holds each industry back, from regulation to old systems to the cost of a mistake.'
CAV = 'Industry readiness scores are our reading (Part 1’s four tests). Company examples are their own statements as reported in the press, marked ⚠️ where we could not read a primary source. This is a snapshot as of 29 Nov 2026; deployments change monthly.'

sec('grid', 'The industry grid',
fig('5-heatmap.svg', 'Heatmap of ten industries by eight workflows', 'Our reading.') + MAP +
tbl(['Industry', 'First workflows', 'Main brake'], [
['Banking', 'Servicing, KYC, fraud operations, IT', 'Regulation, model-risk rules, legacy cores'],
['Insurance', 'Claims intake, policy servicing, underwriting support', 'Accountability for denials'],
['Healthcare', 'Notes, prior authorisation, billing, patient messages', 'Patient safety, privacy, clinician sign-off'],
['Retail & e-commerce', 'Support, product content, merchandising, returns', 'Thin margins demand cheap agents'],
['Telecoms', 'Support, billing queries, network operations', 'Old billing systems'],
['Manufacturing & logistics', 'Supplier email, order exceptions, documentation', 'Data spread across ERP and partners'],
['Public sector', 'Citizen questions, casework triage', 'Accountability, procurement, old systems'],
['Legal & professional services', 'Research, review, drafting', 'Billable-hour model, accuracy'],
['IT services & BPO', 'Their own delivery, plus clients’ back offices', 'Agents cannibalise per-person revenue'],
['Software & tech', 'Coding, support, sales operations', 'Least held back; fastest adopters']]))

sec('bank', 'Banking',
pts(('What is happening.', ['JPMorgan plans longer-running agents that can work for hours without human input, after security and governance checks, and blocks outside AI agents from operating customers’ accounts (2026, press reports ⚠️).', 'JPMorgan says its EVEE assistant cut servicing calls per account by nearly 30% and processing costs by 15% in consumer banking (company claim ⚠️; an assistant rather than an agent).', 'KYC onboarding at JPMorgan, ING, Standard Chartered and Bank of Singapore (Risk.net ⚠️).']),
('What holds it back.', ['Model-risk management rules, explainability, and the cost of a wrong payment. Banks start with internal operations before customer-facing agents (our reading).']),
('Opportunity.', ['KYC refresh, disputes and chargebacks, regulatory reporting drafts.'])))

sec('ins', 'Insurance',
pts(('What is happening.', ['Claims processing is the leading target (65% of insurers in an Accenture survey, via Banking Dive ⚠️).']),
('What holds it back.', ['Customers and regulators expect a person to own denials; fraud models can be biased.']),
('Opportunity.', ['First notice of loss, document collection, subrogation, broker email.'])))

sec('health', 'Healthcare',
pts(('What is happening.', ['Ambient clinical notes (Abridge, valued at $5.3B in 2025 ⚠️) and clinician answer tools (OpenEvidence) are the fastest-growing products (see <a href="vertical-agents-legal-code.html">legal and code agents</a> for the healthcare note).']),
('What holds it back.', ['Patient safety, privacy law, and the need for a clinician to sign every note and decision.']),
('Opportunity.', ['Prior authorisation and billing appeals: high labour cost, rule-heavy, with payers and providers both automating (our reading).'])))

sec('retail', 'Retail and e-commerce',
pts(('What is happening.', ['Support agents at high volume; product descriptions and catalogue clean-up; returns. Klarna, a payments company serving retail, is the best-known case of going AI-first in support and then rehiring people (Part 4).']),
('What holds it back.', ['Thin margins: agents must be cheap per conversation. Agentic commerce (agents shopping for customers) is new; see <a href="agent-protocols-payments.html">agent payments</a>.'])))

sec('telco', 'Telecoms',
pts('Very high support volumes, many billing questions, and long-standing contact-centre outsourcing make telecoms a natural early adopter of voice agents (see <a href="voice-agents-map.html">voice agents</a>).', 'Network operations (fault triage, ticket correlation) is a second, more technical opportunity.', 'Old billing systems are the main brake (our reading).'))

sec('mfg', 'Manufacturing and logistics',
pts('Supplier and customer email, order exceptions, customs and shipping paperwork, maintenance documentation.', 'Data sits in ERP systems, spreadsheets and partners’ portals, so agents need many integrations; fewer proven products exist (our reading).', 'Physical work is outside this series; see the robotics section of the homepage.'))

sec('pub', 'Public sector',
pts('Citizen questions, benefits casework triage, document processing, permit applications.', 'New York City’s MyCity chatbot gave businesses illegal advice in 2024 and stayed online with disclaimers (see <a href="agent-failures-wrong-answers.html">wrong answers</a>).', 'Accountability, procurement rules and old systems slow adoption; grounding and human sign-off are essential.'))

sec('prof', 'Legal and professional services',
pts('Legal research, contract review, due diligence (Harvey, Legora); audit and tax document work.', 'The billable-hour model is the main tension: faster work means fewer billed hours (see <a href="vertical-agents-legal-code.html">legal and code agents</a>).'))

sec('itsvc', 'IT services and BPO',
pts(('The industry agents hit hardest.', ['Indian IT firms reported AI-related deals as most of their new wins (HCLTech 139 AI deals, about 72% of wins; TCS 81, about 76%) while headcount stayed flat or fell; TCS reported its first annual revenue decline in more than two decades and HCLTech warned of “AI deflation” of 3–5% (2026, press reports ⚠️).']),
('Why.', ['Their revenue is often billed per person; agents do the same work with fewer people, so clients expect lower prices.']),
('Response.', ['Outcome-based pricing, platforms of their own, and building agents for clients (Part 6; see <a href="tech-jobs-offshoring-ai.html">offshoring and AI</a>).'])))

sec('soft', 'Software and tech',
pts('The fastest adopters: coding agents (see the <a href="sf-what-is-a-software-factory.html">Software Factory</a>), support, and sales operations.', 'They also build the agents everyone else buys, so their own use doubles as product testing (our reading).'))

sec('compare', 'What decides the pace',
tbl(['Factor', 'Speeds adoption', 'Slows it'], [
['Volume of similar work', 'Contact centres, back offices', 'Bespoke, low-volume work'],
['Systems', 'Modern cloud software with APIs', 'Mainframes, paper, partner portals'],
['Regulation', 'Rules that reward audit trails', 'Rules that require a person for each decision'],
['Error cost', 'Reversible actions', 'Payments, health, legal rights'],
['Business model', 'Cost centres', 'Revenue billed per person or per hour']]))

sec('sources', 'Sources',
pts(A('https://www.risk.net/risk-management/7963378/banks-eye-agentic-ai-to-streamline-kyc-workflows', 'Risk.net: agentic KYC ⚠️'), A('https://www.investmentnews.com/transformation/jpmorgans-new-ai-agents-can-work-for-hours-without-human-input/266944', 'InvestmentNews: JPMorgan’s long-running agents ⚠️'), A('https://thepaypers.com/fintech/news/jpmorgan-chase-blocks-external-ai-agents-from-customer-accounts', 'The Paypers: JPMorgan blocks external agents ⚠️'), A('https://www.bankingdive.com/news/banks-agentic-ai-scale-2026-accenture/809585/', 'Banking Dive: Accenture survey ⚠️'), A('https://www.theregister.com/2026/04/28/tcs_infosys_wipro_hcl_fy26/', 'The Register: Indian IT FY26 results'), A('https://www.businesstoday.in/technology/artificial-intelligence/story/ai-deals-grow-but-indias-it-services-revenue-model-faces-a-reset-544547-2026-07-23', 'Business Today: AI deals and the revenue model ⚠️'), A('https://themarkup.org/news/2024/03/29/nycs-ai-chatbot-tells-businesses-to-break-the-law', 'The Markup: NYC MyCity')))
JS = ''
