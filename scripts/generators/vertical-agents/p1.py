HERO = 'The money from AI agents is not only going to the labs. A set of companies sell agents for one industry: support, legal work, code and healthcare. This opening part maps them, explains why narrow agents found paying customers before general ones, sets out the funding and revenue figures that have been reported, and introduces the questions the rest of the series answers: how they charge, what their margins look like, and what happens when the labs build the same thing.'
CAV = 'Company figures come from press reports and private-market trackers (Sacra, Dealroom and others) found by search on 29 Nov 2026; company websites could not be opened from our sandbox. Private companies do not publish audited accounts, so valuations and annualised revenue (ARR) are as reported and marked ⚠️. The autonomy grouping is our reading.'

sec('what', 'What a vertical agent company is',
pts(('Our definition.', ['A company that sells an AI agent for one industry or one job, priced and sold to the people who own that job: the head of support, the general counsel, the engineering lead, the hospital’s chief medical information officer.']),
('What it is not.', ['Not a model lab (it rents models), not a framework or runtime (it is built on them, see <a href="agentic-frameworks-compared.html">frameworks compared</a>), not a no-code builder (the customer does not build the agent).']),
('What it adds on top of a model.', ['Integrations with the customer’s systems (help desk, document management, code repositories, health records), domain data and evaluation sets, guardrails tuned to the job, and people who deploy it, often forward deployed engineers.'])) + MAP)

sec('map', 'The companies in this series',
fig('1-landscape.svg', 'Nine companies in four verticals: support, legal, code and healthcare', 'Valuations as reported; autonomy is our reading.') +
tbl(['Company', 'Vertical', 'What it sells', 'Latest reported figure ⚠️'], [
['Sierra', 'Support', 'Customer-service agents for large brands, chat and voice', '$950M raised May 2026 at about $15B–15.8B; ARR about $400M by Oct 2026 (estimate)'],
['Decagon', 'Support', 'Customer-service agents, “agent operating procedures” written in plain language', '$250M Series D at $4.5B, Jan 2026'],
['Intercom Fin', 'Support', 'An AI agent inside and outside Intercom’s help desk', '$0.99 per outcome (pricing page); revenue estimates vary'],
['Harvey', 'Legal', 'Drafting, research and review for law firms and legal teams', '$200M at $11B, Mar 2026; about $300M ARR May 2026 (estimate)'],
['Legora', 'Legal', 'A rival legal platform from Sweden', '$100M ARR Apr 2026 (company-reported); $5.6B at its Series D'],
['Cursor (Anysphere)', 'Code', 'An AI code editor with agents', 'Over $2B annualised revenue Feb 2026; about $4B Jun 2026; reported $60B acquisition by SpaceX'],
['Cognition', 'Code', 'Devin (cloud agent) and Windsurf (editor)', '$1B+ at $26B, May 2026; about $492M ARR then'],
['Abridge', 'Healthcare', 'Ambient notes: listens to a visit and drafts the record', '$5.3B (Jun 2025), extended Apr 2026'],
['OpenEvidence', 'Healthcare', 'Answers for clinicians from medical literature', '$250M at $12B, Jan 2026']]) +
'<p>All figures are reported, not audited, and come from different dates; see the sources section. We chose companies with figures we could source; many more exist in sales, finance, insurance, recruiting and IT.</p>')

sec('why', 'Why narrow agents found customers first',
pts(('A budget already exists.', ['Companies already pay people and outsourcers for support tickets, legal hours and code. An agent that does part of that work replaces a known cost, which is easier to sell than a new category (our reading).']),
('Success can be measured.', ['A ticket is resolved or not; a test passes or not; a clause is in the contract or not. Narrow tasks make evaluation possible, which makes outcome pricing possible (see <a href="vertical-agents-support.html">Part 2</a>).']),
('The context is bounded.', ['A support agent needs the help centre, order system and policies, not the whole internet. That is a context-engineering problem a company can solve once per customer (see <a href="context-eng-map.html">context engineering</a>).']),
('Errors have a known path.', ['Support has escalation to humans; law has partner review; code has tests and pull-request review. The agent slots into an existing check.'])))

sec('autonomy', 'How much does the agent do on its own?',
tbl(['Level (our grouping)', 'What the product does', 'Examples'], [
['1 · Answers and copilots', 'Gives information or drafts; a person decides and acts', 'OpenEvidence; early legal research tools'],
['2 · Agent with a human', 'Does multi-step work; a professional reviews before it counts', 'Harvey, Legora, Cursor, Abridge'],
['3 · Sold on outcomes', 'Finishes the job end to end; the vendor is paid when it succeeds', 'Sierra, Decagon, Fin, Devin tasks']]) +
pts(('Why it matters.', ['The higher the level, the more the vendor is selling work instead of software, and the more its price is compared with labour costs rather than software budgets.'])))

sec('money', 'How fast the money arrived',
fig('3-arr.svg', 'Bars of reported annualised revenue: Cursor about $4B, Cognition about $0.49B, Sierra about $0.4B, Harvey about $0.3B, Legora and Abridge about $0.1B', 'Reported run-rates from press and trackers.') +
pts(('Code is far ahead.', ['Cursor’s reported run-rate passed $2B in February 2026, about ten times the next company here. Developers already buy tools individually, and code agents are judged by tests (our reading).']),
('Support and legal are growing fast but are smaller.', ['Sierra was reported at about $100M ARR in November 2025 and about $400M by October 2026 (estimates ⚠️); Harvey from $195M at the end of 2025 to about $300M by May 2026 (Sacra estimate ⚠️).']),
('Valuations are high multiples of revenue.', ['Sacra put Harvey at about 44× ARR and Legora at about 56× ⚠️; traditional software companies have often been valued at around 10× (Bloomberg). Investors are pricing in growth and the chance of replacing labour budgets.'])) +
'<p>Funding rounds for these companies also appear in our <a href="../pages/ai-market-map.html">AI Market Map</a> investment data.</p>')

sec('three', 'Three kinds of competitor',
tbl(['Who', 'Advantage', 'Weakness'], [
['Vertical start-ups (this series)', 'Focus, speed, domain evaluation sets, forward deployed engineers', 'Rent models from possible competitors; need to win trust from scratch'],
['Model labs moving up', 'Own the model, lowest cost, brand', 'Spread across many markets; less domain depth (our reading)'],
['Incumbent software vendors', 'Existing customers, data and distribution (help desks, CRM, legal databases, editors)', 'Seat-based business models that agents may shrink']]) +
'<p>Intercom is an example of an incumbent that moved to outcome pricing with Fin. The labs’ own agent products are covered in <a href="../pages/claude-platform-rings.html">Lab Platforms</a> and the <a href="market-lab-playbooks-2026.html">lab playbooks brief</a>.</p>')

sec('stack', 'What they build and what they rent',
fig('6-layers.svg', 'Four layers: customer relationship, workflow and data, harness, model; vertical company owns the top three and rents the model; labs move up', 'Our reading.') +
pts(('Rented: the model.', ['Harvey says it uses models from Anthropic, Google DeepMind and OpenAI and picks between them per task (its blog). Being multi-model keeps a company from depending on one supplier.']),
('Built: the harness and the workflow.', ['Tools, retrieval over the customer’s data, evaluation sets, guardrails and the user interface. These are the same layers as in our <a href="agentic-claude-code.html">harness teardowns</a>, specialised for one job.']),
('Owned: the customer.', ['Contracts, security reviews, integrations and the trust built during deployment. This is the part hardest for a lab to copy (our reading).'])))

sec('people', 'The people behind the product',
pts(('Forward deployed engineers.', ['Our snapshot of 255 FDE job postings (27 Nov 2026) includes 11 at Cursor and 4 at Harvey, next to the labs and Palantir. Vertical agents are deployed with heavy hands-on help; see <a href="fde-role-2026.html">the FDE role</a>.']),
('Domain experts.', ['Legal companies hire lawyers to write evaluation sets and review outputs; support companies hire people who ran contact centres (our reading of job titles; not counted).'])))

sec('questions', 'The questions for the rest of the series',
tbl(['Question', 'Where'], [
['Is paying per resolved ticket good for the customer, and is it profitable for the vendor?', '<a href="vertical-agents-support.html">Part 2</a>'],
['How do legal and code agents work, and what happens when labs ship their own coding agents?', '<a href="vertical-agents-legal-code.html">Part 3</a>'],
['Which pricing model wins, what are the moats, and should you build or buy?', '<a href="vertical-agents-business.html">Part 4</a>']]))

sec('glossary', 'Glossary',
tbl(['Term', 'Meaning'], [
['ARR', 'Annual recurring revenue; for these companies usually an annualised run-rate (one month × 12)'],
['Valuation', 'The price per share in the latest funding round × all shares; not cash raised'],
['Outcome pricing', 'Charging per finished job (resolved ticket, merged change), not per seat or per use'],
['Resolution rate / containment', 'Share of conversations the agent finishes without a human'],
['Multi-model', 'Using models from more than one lab and choosing per task']]))

sec('sources', 'Sources',
pts(A('https://siliconangle.com/2026/05/04/ai-agent-startup-sierra-valued-15b-new-950m-funding-round', 'SiliconANGLE: Sierra raises $950M (May 2026)'), A('https://www.sacra.com/c/sierra', 'Sacra: Sierra (ARR estimates) ⚠️'), A('https://www.bloomberg.com/news/articles/2026-01-28/ai-customer-support-startup-decagon-valued-at-4-5-billion', 'Bloomberg: Decagon valued at $4.5B (Jan 2026)'), A('https://fin.ai/pricing', 'Fin pricing page'), A('https://www.sacra.com/c/harvey', 'Sacra: Harvey and Legora ⚠️'), A('https://www.harvey.ai/blog/why-harvey-is-multi-model-by-design', 'Harvey: why Harvey is multi-model by design'), A('https://techcrunch.com/2026/03/02/cursor-has-reportedly-surpassed-2b-in-annualized-revenue', 'TechCrunch: Cursor passes $2B annualised revenue'), A('https://dealroom.co/news/134107-cursor-tops-4b-annualized-revenue/', 'Dealroom: Cursor tops $4B ⚠️'), A('https://siliconangle.com/2026/05/27/vibe-coding-startup-cognition-doubles-valuation-new-1b-round/', 'SiliconANGLE: Cognition at $26B'), A('https://sacra.com/c/abridge/', 'Sacra: Abridge ⚠️'), A('https://news.crunchbase.com/venture/openevidence-ai-doctors-doubles-valuation-seriesd/', 'Crunchbase News: OpenEvidence at $12B'), 'Company data: <code>data/agent-companies.json</code>'))
JS = ''
