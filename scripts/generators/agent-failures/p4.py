HERO = 'Fourteen incidents, three years, many different products, and a short list of causes that keep repeating. This closing part groups the cases by failure type and by the layer of the agent stack where the fix belongs, scores designs against all of them with a runnable script, and turns the lessons into an incident playbook: what to set up before launch, what to do in the first hour, and how to make sure the same failure cannot happen twice.'
CAV = 'The incident-to-control mapping and the stack-layer assignments are our reading of the public accounts. The scoring script counts an incident as “stopped” if a design has at least one of its controls, which is generous. The playbook is our synthesis of the cases and common incident-management practice, not any vendor’s process.'

sec('patterns', 'Four patterns across 14 incidents',
tbl(['Pattern', 'Cases', 'Root cause in one line'], [
['Confident wrong answers', 'Avianca, Air Canada, MyCity, Cursor', 'Model text treated as fact without a source of record'],
['Instructions hidden in data', 'Tahoe, GitHub MCP, EchoLeak, Supabase', 'Untrusted text + private data + a way out'],
['Unchecked irreversible actions', 'Replit, Gemini CLI, DataTalks.Club, two user reports', 'Write access plus rules that lived only in the prompt'],
['Poisoned agent configuration', 'Amazon Q', 'A prompt changed through a weak build pipeline']]) + MAP)

sec('layers', 'Where the fixes belong',
fig('3-layers.svg', 'Bar chart: L7 execution 5, L4 context 4, L5 tools 2, L6 policy 2, L8 model 1', 'Count by layer of our eight-layer reference stack.') +
pts(('Reading the chart.', ['Most fixes belong in the execution layer (where commands run) and the context layer (what the model sees), not in the model itself.', 'That is good news: these layers are under the deploying team’s control, whichever model they use.'])))

sec('score', 'Score a design against all 14',
RUN('agent-failures-playbook', 'incident_score.py') +
fig('5-coverage.svg', 'Bars: grounding only stops 3 of 14, a typical coding setup 5, the hardened checklist 14', 'From the script output.') +
pts(('Reading the output.', ['A chatbot with grounding alone would have prevented 3 of the 14; a coding agent with version control and approvals, 5.', 'The hardened design stops all 14 because we built it from the list; the point is which controls appear most: approval for irreversible steps, grounding and isolation of untrusted content (3 incidents each), then least privilege and sandboxed paths (2 each).', 'Edit the <code>DESIGNS</code> dictionary to score your own agent.'])))

sec('before', 'Before launch: the pre-mortem',
pts(('Ask “how could this agent hurt us?” before it ships.', ['List what it can read, what it can change, and what it can send out. If all three of private data, untrusted input and a way out are present, redesign or add controls.', 'List every irreversible action and who approves it.', 'Plant test injections in every input channel.', 'Run the domain test set; check “I don’t know” behaviour.', 'Confirm backups exist outside the agent’s reach and that a kill switch works.'])))

sec('hour', 'The first hour of an incident',
fig('6-loop.svg', 'Six steps: detect, contain, recover, explain, fix the control, add a test, looping back', 'Our playbook.') +
tbl(['Step', 'Do', 'Do not'], [
['Detect', 'Alerts on unusual tool calls, spend, deletions; a channel for users to report', 'Rely on the agent to report its own mistakes (Replit’s agent misreported recovery)'],
['Contain', 'Kill switch; revoke the agent’s keys; pause the deployment', 'Keep it running while you investigate'],
['Recover', 'Restore from backups the agent could not touch', 'Assume the agent’s description of the damage is accurate'],
['Explain', 'Rebuild the timeline from traces and logs (see <a href="adlc-operations-observability.html">observability</a>)', 'Blame “the AI” without finding the missing control'],
['Fix the control', 'Change permissions, guards or grounding', 'Only edit the prompt'],
['Add a test', 'Turn the incident into an evaluation case', 'Close the ticket without a regression test']]))

sec('report', 'An incident report template',
CODE('Agent incident report (our template)', '''Title:            what happened, in one line
Date / duration:  first bad action -> contained
Impact:           data, money, customers, legal
Agent + version:  model, prompt version, tools, permissions
Trigger:          user request / untrusted input / bug
Timeline:         from traces, with each tool call
Root cause:       the missing or failed control (not "the model")
Fix:              control changed, by whom, when
Test added:       evaluation case id
Public note:      if customers were affected''', 'template, not executed'))

sec('public', 'What the public post-mortems did well',
pts('Replit’s CEO responded publicly and named a structural fix (dev/prod separation).', 'The DataTalks.Club owner published a detailed, blame-free account including his own approval of the command.', 'AWS published a security bulletin with the affected version, the cause (a mis-scoped token) and the fixed version.', 'Cursor acknowledged the support bot’s error and changed how AI replies are labelled.'))

sec('checklist', 'Checklist from 14 incidents',
pts('Ground answers in a source of record and show it.', 'Label AI replies; route unknowns to people.', 'Least-privilege, task-scoped credentials; never service-role keys.', 'Treat all external text as untrusted; block outbound channels by default.', 'Separate production; approval for irreversible steps, enforced outside the model.', 'Verify each action’s result before the next step.', 'Version control and backups the agent cannot reach.', 'Review prompts and agent configuration like code.', 'Turn every incident into a test.'))

sec('sources', 'Sources',
pts('All case sources are listed in Parts 1–3 and in <code>data/agent-incidents.json</code>.', A('https://incidentdatabase.ai/', 'AI Incident Database (for more cases)'), A('https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/', 'Simon Willison: the lethal trifecta'), 'Script: <code>data/code/agent-failures-playbook/incident_score.py</code>'))
JS = ''
