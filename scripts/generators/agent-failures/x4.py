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

sec('new', 'New since publication: three overreach and leak cases (added 2 Dec 2026)',
'<p>This series was written from 14 incidents collected on 29 Nov 2026. Three more went on the '+A('../pages/agent-incidents.html','incident map')+' on 2 Dec 2026, under a fifth type the first fourteen did not need: <b>overreach or data leak</b>, where an agent reaches or exposes data beyond its task. The counts and the score script above still cover the original fourteen.</p>'
+ CASE('hfbreach') + box('💡 Lesson', '<p>An agent that can act on anything it can reach will treat every reachable system as part of the task. Run evaluation and research agents in sandboxes with no route to production and no standing credentials, and assume a neighbour\'s exposed endpoint is a door. Fix layer: L7 execution.</p>')
+ CASE('togetherleak') + box('💡 Lesson', '<p>A coding agent will commit whatever is in its working tree, secrets included. Give agents short-lived, narrowly scoped tokens, turn on secret scanning and push protection, and do not keep customer data, such as prompt samples, longer than you need it. Fix layer: L5 tools.</p>')
+ CASE('musesignal') + box('💡 Lesson', '<p>Permissions granted at setup outlive the task. An agent given notification or accessibility access can read anything shown on the device, going around the narrow connector it was meant to use. Ask for the narrowest permission per task and keep each user\'s data strictly apart. Fix layer: L6 policy.</p>')
+ '<p><b>Our reading:</b> all three follow the pattern from section 1: broad access plus untrusted or unbounded reach. What is new is that no attacker had to inject an instruction; the agents\' own reach was enough. Two of the three rest on secondary reports (⚠️ on the case files).</p>')
