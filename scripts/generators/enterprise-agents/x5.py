sec('labs5', 'The labs as enterprise sellers',
pts('Anthropic, OpenAI and Google all sell enterprise plans, agent-building platforms and their own agent products (see <a href="../pages/claude-platform-rings.html">Lab Platforms</a>); some also employ forward deployed engineers to help large customers (see the <a href="../pages/fde-market.html">FDE market</a>).', 'They are suppliers to platforms and vertical start-ups and competitors to them at the same time (see <a href="vertical-agents-business.html">the business of agent companies</a>).', 'Disclosure: Anthropic makes the model that helps write this site.'))
sec('pricing5', 'How enterprise agents are priced',
tbl(['Model', 'Who uses it (examples)', 'Effect'], [
['Per seat with AI add-on', 'Productivity suites', 'Familiar; shrinks if seats fall'],
['Per conversation or action', 'Platform agents ⚠️', 'Pay for use; costs grow with volume'],
['Per outcome', 'Support start-ups (see Part 2 of Agents as Products)', 'Aligns with results'],
['Platform tier upgrade', 'ServiceNow’s Pro Plus packages add over 30% to contract value (company claim ⚠️)', 'AI bundled into higher tiers']]))
sec('build5', 'Building an agent product for enterprises: what it takes',
tbl(['Need', 'Why'], [
['Integrations with the systems of record', 'Agents must read and write where the work lives'],
['Security review readiness', 'SOC 2, data residency, single sign-on, audit logs'],
['Evaluation evidence', 'Buyers ask “how do you know it works?”'],
['Deployment people', 'Forward deployed engineers to adapt to each customer'],
['Outcome measurement', 'To justify price and renewals']]))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Will platforms win everything?', 'They have distribution; vertical products win where depth matters (our reading).'],
['Is it too late to start?', 'Not in under-served workflows; it is late for general support chat.'],
['What do investors look for?', 'Revenue retention, outcome evidence, low deployment cost per customer.']]))
sec('pitch5', 'A one-page pitch for an agent product (template)',
tbl(['Line', 'Fill in'], [
['Workflow', 'One workflow, named in the buyer’s words'],
['Today’s cost', 'Volume × minutes × loaded cost'],
['Agent share and review time', 'From a pilot or test set, not a guess'],
['What stays with people', 'Accountable decisions, exceptions'],
['Integrations', 'The systems you read and write'],
['Proof', 'Eval results and one reference customer'],
['Price', 'Per outcome, per task or platform fee']]) +
'<p>Use the <a href="ent-agents-workflows.html">cost model</a> for the numbers and the opportunity script above for whether the market is worth entering.</p>')
sec('mistakes5', 'Mistakes in picking the opportunity (our reading)',
pts('Choosing a workflow because the demo is impressive, not because the work is expensive and checkable.', 'Entering support chat late, against well-funded incumbents and the platforms.', 'Ignoring who owns the data: a platform vendor can ship your feature.', 'Underestimating sales cycles and security reviews in regulated industries.'))
