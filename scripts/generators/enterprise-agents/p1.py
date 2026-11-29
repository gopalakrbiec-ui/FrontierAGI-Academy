HERO = 'Every large company now has an “agent strategy”, but very few run agents at scale. This opening part sets out which kinds of work agents can take on today and which they cannot, using four simple tests; summarises what the surveys actually say about adoption; separates company claims from evidence; and introduces the map and the questions the next five parts answer: workflows, industries, jobs, who is betting, and whether there is room for consultants.'
CAV = 'Survey figures come from McKinsey’s State of AI 2025 and 2026, Gartner’s June 2025 press release and press coverage of the MIT NANDA report and an Accenture banking survey (marked ⚠️ where we relied on press). Company figures are their own claims as reported. The “four tests”, the readiness scores and the opportunity scores are our reading, with the criteria shown so you can disagree.'

sec('what', 'What we mean by an enterprise agent',
pts(('A working definition.', ['Software that takes a goal (“resolve this ticket”, “process this claim”), uses tools to read and change company systems, and finishes some or all of the work with people checking where it matters.']),
('What it is not.', ['A chatbot that only answers questions; a classic RPA bot that follows a fixed script; a copilot that only suggests. In practice products mix all four, which is why vendors call almost everything an agent (Gartner calls this “agent washing” and estimated only about 130 of thousands of “agentic” vendors are real).']),
('Where this series sits.', ['<a href="vertical-agents-map.html">Agents as Products</a> looked at the companies that sell agents. This series looks at the buyers: which workflows, which industries, what happens to jobs and who gets paid.'])) + MAP)

sec('tests', 'Four tests: can an agent take this work?',
fig('1-four-tests.svg', 'Four boxes: repetitive, digital record, checkable, error cost bounded', 'Our checklist.') +
tbl(['Test', 'Question', 'Passes easily', 'Fails'], [
['Repetitive', 'Are there many similar cases with clear patterns?', 'Tickets, invoices, password resets', 'One-off strategy, negotiation'],
['Digital record', 'Are the inputs and systems reachable by software?', 'CRM, ERP, help desk, email', 'Paper, phone-only, tacit knowledge'],
['Checkable', 'Can a right answer be verified cheaply?', 'Invoice matches PO; test passes', 'Advice whose quality shows up years later'],
['Bounded error', 'Are mistakes caught or reversible?', 'Draft reviewed; refund under a limit', 'Medical decisions, large payments']]) +
pts(('Reading the tests.', ['Four yeses: agents can do most of the work today (customer service, invoices, IT tickets).', 'Three: agents do parts, people decide (claims, KYC, recruiting).', 'Two or fewer: assist only, or wait.'])))

sec('adoption', 'What the surveys say',
fig('2-adoption.svg', 'Bars: 88% use AI, 39% experimenting with agents, 23% scaling, 40% of large orgs scaling in 2026, 22% of smaller, 10% of financial firms at scale, Gartner 40% cancelled', 'Different surveys; not directly comparable.') +
pts(('McKinsey, 2025.', ['88% of respondents say their organisation uses AI in at least one function; 39% are experimenting with agents; 23% are scaling an agent somewhere; in any single function no more than 10% are scaling agents.']),
('McKinsey, 2026.', ['40% of respondents from organisations with more than $1 billion revenue report scaling agents, up from 27%; smaller organisations stayed at 22%.']),
('Gartner, June 2025.', ['Over 40% of agentic AI projects will be cancelled by the end of 2027 because of cost, unclear value or weak risk controls; yet at least 15% of day-to-day work decisions will be made by agents by 2028.']),
('MIT NANDA, August 2025 ⚠️.', ['The widely quoted claim that about 95% of generative-AI pilots show no measurable profit-and-loss impact, from interviews, a survey and 300 public deployments (via Fortune; we did not read the report). Bought tools reportedly succeeded about twice as often as built ones.'])) +
'<p>Our reading: use is broad, scale is narrow and concentrated in large firms and a few functions. See also <a href="ai-economy-adoption-sectors.html">adoption by sector</a>.</p>')

sec('claims', 'Claims vs evidence',
tbl(['Kind of source', 'Example', 'How to read it'], [
['Company statement', '“Our AI does the work of 700 agents” (Klarna, 2024)', 'A claim; check what was counted and what happened next'],
['Earnings call', '“AI annual contract value passed $1B” (ServiceNow, Q2 2026)', 'Contracted value, not recognised revenue'],
['Vendor case study', '“Saved 40% in claims handling”', 'Selected success; baseline often unclear'],
['Analyst prediction', 'Gartner 40% cancelled by 2027', 'An opinion with a track record, not a measurement'],
['Survey', 'McKinsey State of AI', 'Self-reported by respondents'],
['Academic study', 'QJE customer-support study (+14% productivity)', 'Best evidence, usually narrow (see <a href="ai-economy-productivity.html">productivity evidence</a>)']]) +
'<p>We label every company figure in this series as a company claim. Several later turned out more complicated (Part 4).</p>')

sec('map', 'Where agents can do the work today',
fig('5-heatmap.svg', 'Heatmap of ten industries by eight workflows with readiness 0 to 3', 'Our reading, from the four tests.') +
pts(('Patterns.', ['Customer service and IT are ready almost everywhere: high volume, digital, checkable.', 'Legal and compliance work is held back by error cost, not by capability.', 'Operations (supply chain, manufacturing) are held back by scattered data across ERP systems and suppliers.', 'The public sector scores lowest: old systems, strict rules and public accountability (and the <a href="agent-failures-wrong-answers.html">MyCity chatbot</a> shows the risk).'])))

sec('value', 'Where the value comes from',
tbl(['Lever', 'How', 'Example'], [
['Cost', 'Fewer hours per case', 'Ticket handling, invoice matching'],
['Speed', 'Hours become minutes; 24/7', 'Claim acknowledgement, IT password resets'],
['Quality and consistency', 'Same policy applied every time', 'Compliance checks, KYC files'],
['Capacity', 'Handle peaks without hiring', 'Seasonal retail support, tax season'],
['New services', 'Work that was too expensive before', 'Personal follow-ups, proactive outreach']]) +
'<p>Most business cases start with cost; the durable ones usually come from speed and capacity (our reading).</p>')

sec('questions', 'What the rest of the series answers',
tbl(['Question', 'Part'], [
['Which workflows save money, and how much, step by step?', '<a href="ent-agents-workflows.html">Part 2</a>'],
['What is happening in banking, insurance, healthcare, retail, telecoms and more?', '<a href="ent-agents-industries.html">Part 3</a>'],
['Are agents replacing employees?', '<a href="ent-agents-jobs.html">Part 4</a>'],
['Who is betting, and where are the next product opportunities?', '<a href="ent-agents-bets.html">Part 5</a>'],
['Is there room for AI consulting firms?', '<a href="ent-agents-consulting.html">Part 6</a>']]))

sec('glossary', 'Glossary',
tbl(['Term', 'Meaning'], [
['Pilot / proof of concept', 'A small trial, often with no production integration'],
['Scaling', 'Running in production across a function or business'],
['RPA', 'Robotic process automation: scripted bots that click through screens'],
['Containment / straight-through processing', 'Share of cases finished with no person involved'],
['Agent washing', 'Relabelling older automation as “agentic” (Gartner’s term)'],
['Loaded cost', 'Salary plus benefits, management and office costs per hour']]))

sec('sources', 'Sources',
pts(A('https://www.mckinsey.com/capabilities/quantumblack/our-insights/the-state-of-ai', 'McKinsey: The state of AI (2025 and 2026 editions)'), A('https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027', 'Gartner: over 40% of agentic AI projects will be cancelled by end of 2027'), A('https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/', 'Fortune on the MIT NANDA report ⚠️'), A('https://www.bankingdive.com/news/banks-agentic-ai-scale-2026-accenture/809585/', 'Banking Dive on Accenture’s banking survey ⚠️'), 'Grid data: <code>data/enterprise-agents.json</code> (our reading)'))
JS = ''
