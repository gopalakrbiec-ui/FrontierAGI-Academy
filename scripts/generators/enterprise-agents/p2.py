HERO = 'Agents do not replace a department; they take over steps inside workflows. This part walks through six common workflows step by step (customer service, invoice processing, IT service desk, insurance claims, KYC onboarding and recruitment screening), shows which steps an agent can do and which stay with people, and runs a cost model showing why some save half their cost in months while others take two years to pay back.'
CAV = 'The cost model uses example inputs ($30 per hour loaded cost, example volumes and build costs), not any company’s data; change them for your own case. Step-by-step splits between agent and person are our reading. Where we cite a company, the figure is its own claim.'

sec('model', 'The cost model',
RUN('ent-agents-workflows', 'workflow_roi.py') +
fig('3-roi.svg', 'Savings: customer service 52%, invoices 55%, IT desk 42%, claims 32%, KYC 23%, recruiting 41%, with payback months', 'From the script output (example inputs).') +
pts(('Reading the output.', ['High-volume, quick tasks (tickets, invoices) save about half their cost and pay back the build within months.', 'Long, high-stakes tasks (claims, KYC) save less because people still spend real time reviewing the agent’s work, and builds cost more; payback stretches to one or two years.', 'The two numbers that matter most: the share of items the agent can finish, and the review minutes per agent item.'])) + MAP)

sec('cs', 'Workflow 1: customer service',
tbl(['Step', 'Who', 'Notes'], [
['Understand the request', 'Agent', 'Classify, extract order or account'],
['Look up records', 'Agent', 'CRM, orders, billing'],
['Answer or act', 'Agent within limits', 'Refunds under a limit, address changes'],
['Escalate', 'Agent → person', 'Above limits, angry customers, unclear cases'],
['Quality review', 'People', 'Sample of conversations weekly']]) +
pts(('Evidence.', ['Salesforce’s CEO said about half of its customer conversations are handled by AI and support headcount went from about 9,000 to about 5,000 (Aug 2025, company claim ⚠️).', 'An academic study of a large customer-support operation found a 14% productivity gain on average and 34% for novices from an AI assistant (see <a href="ai-economy-productivity.html">productivity evidence</a>).', 'Vendors and pricing: <a href="vertical-agents-support.html">support agents</a>.'])))

sec('ap', 'Workflow 2: invoice processing (accounts payable)',
tbl(['Step', 'Who', 'Notes'], [
['Read the invoice', 'Agent', 'PDF, email, portal; extract fields'],
['Match to purchase order and receipt', 'Agent', 'Three-way match, checkable by code'],
['Resolve exceptions', 'Agent drafts, person approves', 'Price differences, missing receipts'],
['Approve payment', 'Person (above limits)', 'Segregation of duties'],
['Post to ERP', 'Agent', 'With audit trail']]) +
'<p>Why it works: the right answer is checkable (numbers match or they do not), records are digital, and errors are caught before payment. This is a mature RPA area that agents extend to messy exceptions (our reading).</p>')

sec('it', 'Workflow 3: IT service desk',
tbl(['Step', 'Who', 'Notes'], [
['Triage the ticket', 'Agent', 'Category, priority, duplicate detection'],
['Fix common requests', 'Agent', 'Password resets, access requests within policy, software installs'],
['Diagnose', 'Agent + engineer', 'Logs, knowledge base'],
['Change production systems', 'Engineer', 'Approval required'],
['Close and learn', 'Agent', 'Update knowledge articles']]) +
pts(('Evidence.', ['ServiceNow reported AI products passing $1 billion in annual contract value and a ninefold rise in customers with AI agents in production over nine months (Q2 2026, company claim ⚠️).'])))

sec('claims', 'Workflow 4: insurance claim intake',
fig('4-claims.svg', 'Seven steps of a claim coloured by agent, agent drafts, or person decides', 'Our reading.') +
pts(('Why the saving is smaller.', ['Each claim takes longer to check; regulators and customers expect a named person to own denials; fraud flags must not become automatic denials.']),
('Evidence.', ['In an Accenture survey of banks and insurers, claims processing was among the leading processes for agent deployment (65% of insurers), while only 10% of financial-services firms had agents at scale (via Banking Dive ⚠️).'])))

sec('kyc', 'Workflow 5: KYC and onboarding',
tbl(['Step', 'Who', 'Notes'], [
['Collect documents', 'Agent', 'Chase missing items'],
['Verify identity and screen lists', 'Agent + specialist tools', 'Sanctions, politically exposed persons'],
['Write the source-of-wealth memo', 'Agent drafts', 'Bank of Singapore uses agents for this (Risk.net ⚠️)'],
['Risk decision', 'Compliance officer', 'Accountable person required'],
['Ongoing monitoring', 'Agent flags, person reviews', 'Periodic refresh']]) +
'<p>JPMorgan, ING and Standard Chartered executives described agentic KYC plans in 2026 (Risk.net ⚠️). Savings are lower in our model because review stays heavy; the value is often speed and consistency rather than headcount.</p>')

sec('hr', 'Workflow 6: recruitment screening',
tbl(['Step', 'Who', 'Notes'], [
['Write and post the role', 'Agent drafts', 'Recruiter edits'],
['Screen applications', 'Agent ranks, recruiter checks', 'Bias testing required'],
['Schedule interviews', 'Agent', 'Calendar tools'],
['Interview and decide', 'People', 'Hiring decisions stay human'],
['Answer candidate questions', 'Agent', 'Status updates']]) +
pts(('Risk.', ['Screening is high-risk under the EU AI Act (employment is a listed high-risk area) and under US local rules on automated hiring tools ⚠️; audit for bias and keep a person accountable.']),
('Evidence.', ['IBM’s CEO said AI agents took over work of a few hundred HR staff (May 2025, company claim ⚠️; Part 4).'])))

sec('lessons', 'Lessons across the six',
pts('The biggest savings come where the right answer can be checked by code.', 'Review time is the hidden cost: if people check every agent item for 15 minutes, the business case shrinks fast.', 'Exceptions are where agents add most over old RPA: understanding messy, unusual cases.', 'Accountable decisions (denials, risk ratings, hiring) stay with people, by regulation and by customer expectation.', 'Measure with the <a href="eval-agent-testset.html">eval method</a> before scaling.'))

sec('checklist', 'Workflow checklist',
pts('Draw the workflow as steps; mark agent / agent drafts / person decides.', 'Estimate volume, minutes per item, agent share and review minutes.', 'Run the cost model with your numbers.', 'Put limits and approvals on every action that moves money or changes records.', 'Pilot on one workflow, measure, then scale.'))

sec('sources', 'Sources',
pts(A('https://fortune.com/2025/09/02/salesforce-ceo-billionaire-marc-benioff-ai-agents-jobs-layoffs-customer-service-sales/', 'Fortune: Salesforce support headcount'), A('https://www.subscriptioninsider.com/blog/servicenow-subscription-revenue-rises-25-as-ai-contract-value-tops-1-billion-news', 'ServiceNow Q2 2026 (Subscription Insider) ⚠️'), A('https://www.risk.net/risk-management/7963378/banks-eye-agentic-ai-to-streamline-kyc-workflows', 'Risk.net: banks eye agentic AI for KYC ⚠️'), A('https://www.bankingdive.com/news/banks-agentic-ai-scale-2026-accenture/809585/', 'Banking Dive: Accenture survey ⚠️'), A('https://www.shrm.org/topics-tools/flagships/ai-hi/ibm-embraces-ai--reduces-hr-roles', 'SHRM: IBM reduces HR roles'), 'Script: <code>data/code/ent-agents-workflows/workflow_roi.py</code>'))
JS = ''
