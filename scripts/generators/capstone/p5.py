HERO = 'The agent is live. stage group 5 runs a simulated month: 20,000 tickets, what share the agent finishes, what the bill comes to, and what the online judge flags. On day 18 the shop launches a new product line the policy text does not cover, and flagged tickets climb. The fix closes the loop the capstone started with: incidents become test cases, test cases gate the next version.'
CAV = 'ops_month.py is a simulation with example prices and made-up rates; it shows the method, not a forecast. The 90-day review and team plan are our reading.'

sec('month', 'Stage 8: one month in production',
RUN('capstone-build-one-agent', 'ops_month.py') +
fig('7-ops.svg', 'Tickets flagged by the online judge per week, rising after day 18', 'From the script output (simulation).') +
pts(('Reading the output.', ['The agent finishes about 84% of all tickets in the simulation, more than the 72% assumed in stage group 1, because the simulation does not separate in-scope from other tickets. A real dashboard should.', 'The agent bill is about $0.06 per ticket including running costs, close to stage group 1’s assumption.', 'Flagged tickets double after day 18. The cause is not the model: the policy text says nothing about the new product line.'])) + MAP)

sec('trace', 'What to trace',
tbl(['Field', 'Why'], [
['Ticket id, version bundle (prompt, tools, model)', 'Know which version did what'],
['Every model call: tokens in and out, latency', 'Cost and speed'],
['Every tool call, arguments, result, guard decision', 'Audit and debugging'],
['Final reply, hand-off reason', 'Quality and scope'],
['Judge verdict on sampled tickets', 'Online quality signal'],
['Customer outcome: reopened, complaint, rating', 'The measure that matters']]) +
'<p>Standards and tools in <a href="adlc-operations-observability.html">operations and observability</a> and <a href="agent-observability-cost.html">observability and cost</a>.</p>')

sec('dash', 'The weekly dashboard',
tbl(['Measure', 'Target (ours)', 'This month (simulated)'], [
['Share finished without a person', '≥ 70%', '84%'],
['Flagged by judge', '< 5%', 'about 6% (drift after day 18)'],
['Cost per ticket', '≤ $0.08', 'about $0.06 including running costs'],
['Guard denials', 'Watch the trend', 'Not simulated'],
['Complaints vs people', 'No worse', 'Not simulated']]))

sec('incident', 'Stage 9: from drift to a fix',
tbl(['Step', 'What the team does'], [
['Notice', 'Weekly flagged count doubles; a support lead confirms the pattern'],
['Diagnose', 'Read 20 flagged traces: all about the new product line’s 60-day guarantee'],
['Fix', 'Add the guarantee to the policy text; no prompt change needed'],
['Test', 'Add 6 cases from the flagged tickets to the set (now 46); re-run the gate'],
['Ship', 'Canary again for two days; widen'],
['Prevent', 'Product launches now include a “policy text updated?” checklist item']]) +
'<p>The loop is described in <a href="adlc-maintenance-improvement.html">maintenance and improvement</a> and <a href="eval-agent-production.html">evals after incidents</a>.</p>')

sec('bill', 'The real monthly bill',
tbl(['Item', 'Monthly (example)'], [
['Model and tool calls', 'About $1,150 (from the script)'],
['Hosting, monitoring, on-call share', '$2,500 (assumed)'],
['People reviewing samples and hand-offs', 'Most of the remaining support cost (stage group 1)'],
['Engineer time for improvements', 'A few days a month (our estimate)']]) +
'<p>Model cost is the smallest line. That is typical for a well-scoped agent (our reading); the people and the operations around it cost more. See <a href="local-agents-cost.html">where to run it</a> for when self-hosting would change this.</p>')

sec('review', 'The 90-day review',
pts(('Questions to answer.', ['Did the business case hold? Compare saved hours, complaints and cost with stage group 1.', 'Which ticket types should move into scope next (for example, damage claims with photos)?', 'Is the model still the right size? Re-run the test set on a smaller one.', 'What did the support team learn, and what do they want changed?']),
('Expanding scope.', ['Each new ticket type repeats stages 1–7 on a small scale: split, spec lines, test cases, gate, canary.'])))

sec('team', 'Who runs it',
tbl(['Role', 'Ongoing work (our estimate)'], [
['Agent owner (support operations)', 'Weekly dashboard, decides scope changes'],
['Engineer', 'A few days a month: fixes, version bundles, gate runs'],
['Support leads', 'Review samples and hand-offs, label new cases'],
['Security', 'Quarterly review of tools and permissions']]) +
'<p>New roles like these are discussed in <a href="adlc-teams-roles.html">teams and roles</a> and <a href="ent-agents-jobs.html">agents and jobs</a>.</p>')

sec('recap', 'The whole capstone in one table',
tbl(['Stage', 'Artefact', 'Where it came back'], [
['1 Problem', 'Cost model', 'Checked against the month in stage group 5'],
['2 Spec', 'Task spec + 40 cases', 'Graded every version; grew to 46'],
['3 Design', 'One agent, three tools', 'No email tool meant injection could not leak data'],
['4 Build', 'agent v1', 'Failed 26% of runs in stage group 3'],
['5 Evaluate', 'Gate', 'Blocked v2’s regression'],
['6 Guard', 'Code checks', 'Held against planted notes'],
['7 Ship', 'Canary + stop rule', 'Caught a provider update'],
['8 Operate', 'Traces + dashboard', 'Showed drift on day 18'],
['9 Improve', 'Incidents → tests', 'Fixed the policy text gap']]))

sec('mistakes', 'Mistakes at this stage',
pts('Watching cost and uptime but not quality.', 'Blaming the model for gaps in the policy or data.', 'Fixing in production without adding a test case.', 'Nobody owns the agent after launch.', 'Expanding scope before the first scope is stable.'))

sec('next', 'Where to go next',
pts('Build it for real: swap the fake model for an SDK (stage group 2’s sketch) and keep the same test set and guards.', 'Go deeper on any stage through the links in each part.', 'Read about the companies selling agents like this: <a href="vertical-agents-support.html">support agents</a>.'))

sec('sources', 'Sources and related reading',
pts('Script: <code>data/code/capstone-build-one-agent/ops_month.py</code> (simulation).', '<a href="adlc-operations-observability.html">From SDLC to ADLC: operations</a>', '<a href="adlc-maintenance-improvement.html">Maintenance and improvement</a>', '<a href="eval-agent-production.html">Eval Your Own Agent, Part 4</a>', '<a href="agent-observability-cost.html">Agent Layer: observability and cost</a>'))
JS = ''
