sec('history', 'From macros to agents: a short history of office automation',
tbl(['Era', 'Technology', 'What it automated', 'Why it stopped short'], [
['1990s', 'Workflow software, macros, scripts', 'Fixed steps inside one application', 'Broke when screens or rules changed'],
['2000s', 'Business process outsourcing', 'Moved work to lower-cost countries rather than automating it', 'Still billed per person'],
['2010s', 'Robotic process automation (RPA)', 'Clicking through screens like a person, by script', 'Could not read messy documents or handle exceptions'],
['Late 2010s', 'Chatbots with intent classifiers', 'Simple customer questions', 'Rigid flows; customers disliked them'],
['2023–24', 'Copilots on large language models', 'Drafting, summarising, answering', 'A person still did the task'],
['2025–26', 'Agents with tools', 'Multi-step work across systems, with checks', 'Reliability, integration and accountability']]) +
'<p>Our summary of general history. Each wave automated what the previous one could not; agents add the ability to read unstructured inputs and decide the next step.</p>')
sec('measure', 'How to measure an agent deployment',
tbl(['Metric', 'What it tells you', 'Trap'], [
['Straight-through rate', 'Share of cases finished with no person', 'Can rise while quality falls'],
['Cost per case (all-in)', 'Model, tools, review time, escalations', 'Leaving out review and build costs'],
['Time to resolution', 'Speed for the customer', 'Fast wrong answers'],
['Quality sample score', 'People grade a sample each week', 'Sample too small'],
['Repeat contacts / reopened cases', 'Hidden failures', 'Not tracked across channels'],
['Escalation reasons', 'Where the agent is weak', 'Unlabelled escalations']]) +
'<p>Pair every cost metric with a quality metric; the Klarna reversal in Part 4 is what happens when cost leads alone.</p>')
sec('roles', 'Who owns an agent inside a company',
tbl(['Role', 'Owns'], [
['Business owner (e.g. head of claims)', 'The outcome and the budget'],
['Process owner', 'The workflow steps, limits and escalation rules'],
['Agent engineer / FDE', 'Prompts, tools, integrations'],
['Risk and compliance', 'Approvals, audit trail, regulation'],
['Evaluation owner', 'Test sets and release gates (see <a href="eval-agent-gates.html">gates</a>)'],
['Operations lead', 'Monitoring, incidents, cost']]))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Is every “agent” really an agent?', 'No; Gartner estimated only about 130 of thousands of agentic vendors are real. Ask what the product does without a person.'],
['Should we start with the hardest workflow?', 'No; start where all four tests pass, prove value, then move up.'],
['Build or buy?', 'For common workflows, buy; NANDA coverage reported bought tools succeeding about twice as often as builds ⚠️. Build where your data or process is the advantage.'],
['How long does a production deployment take?', 'Months, not weeks, once integration, security and evaluation are counted (our reading).']]))
