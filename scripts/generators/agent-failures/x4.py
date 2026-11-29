sec('signals', 'Signals to monitor',
tbl(['Signal', 'Catches'], [
['Tool calls that write, delete or send outside the usual pattern', 'Destructive actions, exfiltration'],
['Answers without a cited source on policy topics', 'Confident wrong answers'],
['Untrusted inputs containing instruction-like text', 'Injection attempts'],
['Sudden spend or token spikes', 'Loops, runaway agents'],
['User reports and complaints mentioning “the bot said”', 'Wrong answers in the wild']]))
sec('severity', 'Severity levels (our scheme)',
tbl(['Level', 'Example', 'Response'], [
['1 · Low', 'Embarrassing answer, no action taken ($1 Tahoe)', 'Fix within a release'],
['2 · Medium', 'Wrong answer acted on, money owed (Air Canada)', 'Fix this week; review similar topics'],
['3 · High', 'Data deleted or leaked (Replit, EchoLeak)', 'Kill switch now; incident process']]))
sec('roles', 'Who does what in an incident',
tbl(['Role', 'Job'], [
['Incident lead', 'Runs the response; decides on the kill switch'],
['Agent owner', 'Knows the prompt, tools and permissions; reads the traces'],
['Platform / security', 'Revokes keys, restores data, checks for wider exposure'],
['Communications', 'Tells customers and, where required, regulators'],
['Eval owner', 'Turns the incident into test cases']]) +
'<p>Roles follow common incident practice; see <a href="adlc-teams-roles.html">teams and roles</a> for the agent-specific ones.</p>')
sec('drill', 'Run a drill',
pts('Once a quarter, plant a harmless injection or a fake “delete” request in staging.', 'Check that alerts fire, the kill switch works and backups restore.', 'Time each step; fix what was slow.'))
sec('limits', 'What public incidents cannot tell us',
pts('Most failures are never published; companies report what became public.', 'Proofs of concept show what is possible, not how often it happens.', 'User reports may leave out what the user approved.', 'So these 14 cases show patterns, not rates (our reading).'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Where can I find more incidents?', 'The AI Incident Database collects reports, many of them press-based.'],
['Will this list be updated?', 'Yes; new cases go into data/agent-incidents.json with a source.'],
['Is any model safe from all of this?', 'No model is; the controls in this series sit outside the model for that reason.']]))
