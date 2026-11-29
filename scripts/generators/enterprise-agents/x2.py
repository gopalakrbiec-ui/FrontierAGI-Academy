sec('worked', 'Worked example: an invoice that goes wrong (made up)',
tbl(['Step', 'What happens', 'Control that catches it'], [
['Agent reads invoice', 'Supplier changed bank details in the PDF', 'Bank-detail changes always go to a person'],
['Agent matches PO', 'Amount is 3% over the order', 'Tolerance rule: over 2% → exception'],
['Agent drafts exception note', 'Explains the difference, suggests supplier contact', 'Person approves or rejects'],
['Payment', 'Released only after approval', 'Segregation of duties'],
['Audit', 'Every step logged', 'Monthly sample review']]) +
'<p>Changed bank details are a classic invoice fraud pattern; an agent that reads documents well can still be fooled, so the control sits outside the agent (our design; see <a href="agent-failures-injection.html">prompt injection</a> for the same principle).</p>')
sec('sensitivity', 'What moves the numbers most',
tbl(['Input', 'If it doubles', 'Effect on saving (our reading of the model)'], [
['Agent share of items', 'From 30% to 60%', 'Saving roughly doubles'],
['Review minutes per agent item', 'From 5 to 10', 'Saving can halve on long tasks'],
['Loaded hourly cost', 'From $30 to $60', 'Saving doubles; payback halves'],
['Agent cost per item', 'From $0.30 to $0.60', 'Small effect on long tasks, larger on short ones'],
['Build cost', 'Doubles', 'Payback doubles; long-run saving unchanged']]) +
'<p>Change the inputs in <code>workflow_roi.py</code> to test your own case. In India or the Philippines, lower hourly costs lengthen payback; see <a href="tech-jobs-offshoring-ai.html">offshoring and AI</a>.</p>')
sec('rpa', 'Agents vs RPA vs outsourcing',
tbl(['', 'RPA', 'Outsourcing (BPO)', 'Agents'], [
['Handles messy inputs', 'No', 'Yes', 'Mostly'],
['Handles exceptions', 'No', 'Yes', 'Some, with escalation'],
['Cost per item', 'Low', 'Medium', 'Low to medium'],
['Set-up', 'Weeks per process', 'Months (transition)', 'Weeks to months'],
['Breaks when', 'Screens change', 'Staff turnover', 'Inputs drift, models change']]) +
'<p>Many deployments combine all three: RPA for fixed clicks, agents for reading and deciding, people for exceptions (our reading).</p>')
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Which workflow should we start with?', 'High volume, checkable, low error cost: often IT tickets or invoices.'],
['Why not automate claims decisions fully?', 'Accountability and regulation; keep people on denials and disputes.'],
['How do we know the agent is good enough?', 'Build a test set from real cases and gate releases on it (see <a href="eval-agent-testset.html">eval series</a>).']]))
