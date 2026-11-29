HERO = 'Most companies cannot build agents alone: they lack the engineers, the evaluation skills and the time. That has created a market for consultants, integrators and vendors’ own deployment engineers. This closing part looks at how enterprises actually buy agents, why so many pilots stall, who is selling the help (big consultancies, Indian IT, boutiques, vendors’ forward deployed engineers), the business models, and a playbook for starting an agent consultancy.'
CAV = 'Consultancy figures are company statements as reported (⚠️ where we relied on press). Pricing models and the playbook are our synthesis. Earlier articles on this site cover consulting and AI in more depth; we link to them.'

sec('buy', 'How enterprises buy agents',
tbl(['Stage', 'What happens', 'Where it stalls'], [
['Strategy', 'Pick use cases, build a business case', 'Too many use cases, no owner'],
['Pilot', 'A few weeks on sample data', 'No production data, no integration'],
['Production build', 'Integrations, permissions, evals', 'Security review, legacy systems'],
['Rollout', 'Training, change management', 'Staff resistance, unclear roles'],
['Operate', 'Monitoring, improvement, cost control', 'Nobody owns it after launch']]) +
pts(('Pilot purgatory.', ['The MIT NANDA report’s claim that about 95% of generative-AI pilots show no measurable P&L impact (via Fortune ⚠️) and Gartner’s forecast that over 40% of agentic projects will be cancelled by 2027 both point to the same gap: pilots that never reach production. The NANDA coverage also reported that bought tools succeeded about twice as often as internal builds.'])) + MAP)

sec('who', 'Who sells the help',
tbl(['Provider', 'Offer', 'Strength', 'Risk'], [
['Big consultancies (Accenture, McKinsey, the Big Four)', 'Strategy, large programmes', 'Board access, scale', 'Expensive; leverage model under pressure'],
['Indian IT and global integrators', 'Build and run at scale', 'Delivery capacity, cost', 'Per-person revenue shrinking (“AI deflation”)'],
['Boutique agent studios', 'Build specific agents fast', 'Speed, depth', 'Small, hard to scale'],
['Vendors’ forward deployed engineers', 'Deploy the vendor’s own product', 'Product depth', 'Only one vendor’s tools'],
['Labs’ applied teams', 'Help large customers use the lab’s models', 'Model expertise', 'Selective about customers']]) +
pts(('Evidence.', ['Accenture reported $2.2 billion of advanced-AI bookings in Q1 FY2026 and about $11.5 billion cumulatively across 11,000 projects before folding the category into its main numbers (company figures ⚠️).', 'FDE roles at labs and vendors are in our <a href="../pages/fde-market.html">FDE market map</a>; consultants vs FDEs in <a href="tech-jobs-consulting-ai.html">consulting and AI</a>.'])))

sec('models', 'Business models',
fig('9-consulting.svg', 'Four boxes: strategy and pilots, build projects, managed agent operations, outcome contracts; arrow towards more recurring revenue and more risk', 'Our grouping.') +
tbl(['Model', 'Paid for', 'Good for the client when', 'Good for the provider when'], [
['Fixed-fee strategy', 'A plan and a pilot', 'They need direction', 'Quick wins lead to builds'],
['Time and materials build', 'Engineer days', 'Scope is unclear', 'Projects run long'],
['Managed agent operations', 'Monthly fee or per task', 'They lack an ops team', 'Recurring revenue'],
['Outcome contract', 'Per resolved case or saving shared', 'Results are measurable', 'Agent performance is high']]) +
'<p>Indian IT firms report shorter AI projects replacing long annuity contracts (Business Today, Jul 2026 ⚠️): the move from billing people to billing outcomes is underway.</p>')

sec('room', 'Is there room for AI consulting companies?',
pts(('Yes, where (our reading)…', ['Integration is the hard part: legacy systems, permissions, data quality.', 'Domain knowledge matters more than model knowledge: claims, KYC, clinical billing.', 'Clients need someone to run and improve agents after launch.']),
('No, where…', ['The vendor’s product works out of the box (support chat, coding assistants).', 'Labs and platforms ship templates and their own deployment engineers.', 'The work is a one-off pilot with no path to production.']),
('Net.', ['Room for firms that combine one industry, one or two workflows, strong evaluation and an operating model; less room for generalist “AI strategy” work.'])))

sec('playbook', 'Playbook for starting an agent consultancy',
tbl(['Step', 'Do'], [
['1. Pick one industry and two workflows', 'Use the four tests and the opportunity score (Part 5)'],
['2. Build a reference agent', 'On public or synthetic data; show it running with evals (see <a href="eval-agent-testset.html">eval series</a>)'],
['3. Offer a fixed-price pilot with production intent', 'Real data, real integration, success criteria agreed up front'],
['4. Price the build, then the operations', 'Managed operations or outcome fees for recurring revenue'],
['5. Hire for delivery', 'Engineers who can talk to operations staff; see <a href="fde-curriculum.html">the FDE curriculum</a>'],
['6. Keep a library', 'Prompts, tools, eval sets, integrations reused across clients'],
['7. Stay model-agnostic', 'Route between labs and open models (see <a href="local-agents-cost.html">local agents</a>)']]))

sec('risks', 'Risks for consultancies',
pts('Labs and platforms move up into deployment themselves.', 'Clients learn and bring the work in-house after one or two projects.', 'Outcome contracts expose you to agent failures (see <a href="agent-failures-playbook.html">failures playbook</a>).', 'Price pressure as agents make delivery cheaper, the same “AI deflation” the Indian IT firms describe.'))

sec('client', 'If you are buying help',
pts('Ask for a reference deployment in production, not a demo.', 'Agree success measures and an eval set before the pilot.', 'Make sure you own the prompts, tools, data and eval sets at the end.', 'Plan who runs the agent after launch.', 'Prefer contracts that share savings or pay for outcomes once the agent is proven.'))

sec('wrap', 'The series in one table',
tbl(['Question', 'Short answer (our reading)'], [
['Which work can agents take?', 'Repetitive, digital, checkable work with bounded errors'],
['Where are savings largest?', 'High-volume quick tasks; review time is the hidden cost'],
['Which industries move fastest?', 'Software, IT services, retail and telecoms support; regulated work slower'],
['Are agents replacing employees?', 'Mostly by not backfilling; some cuts; some reversals'],
['Where are the next products?', 'Expensive, checkable, under-served workflows such as prior authorisation, claims, KYC'],
['Room for consultants?', 'Yes for focused integrators and operators; less for generic strategy']]))

sec('sources', 'Sources',
pts(A('https://fortune.com/2025/08/18/mit-report-95-percent-generative-ai-pilots-at-companies-failing-cfo/', 'Fortune: MIT NANDA report ⚠️'), A('https://www.gartner.com/en/newsroom/press-releases/2025-06-25-gartner-predicts-over-40-percent-of-agentic-ai-projects-will-be-canceled-by-end-of-2027', 'Gartner press release'), A('https://investor.accenture.com/~/media/Files/A/accenture-v4/investors/earnings-reports/2026/accenture-first-quarter-fiscal-2026-conference-call-transcript.pdf', 'Accenture Q1 FY2026 call transcript'), A('https://www.businesstoday.in/technology/artificial-intelligence/story/ai-deals-grow-but-indias-it-services-revenue-model-faces-a-reset-544547-2026-07-23', 'Business Today: Indian IT revenue model ⚠️')))
JS = ''
