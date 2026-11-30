sec('alts', 'Designs we did not choose',
tbl(['Alternative', 'Why not here', 'When it would win'], [
['Fixed workflow, no agent loop', 'Tickets vary too much in wording and order', 'One ticket type with a fixed form'],
['Router + specialist agents', 'Three tools do not need three agents', 'Many ticket types with different tools'],
['Agent with long-term memory', 'No benefit; privacy cost', 'Account managers handling the same customers'],
['Fully autonomous refunds of any size', 'Breaks staff authority rules', 'Never, for money above a limit (our reading)']]))
sec('modelpick', 'Choosing the model: a quick method',
pts('Start with a mid-size model; run the 40 cases (stage group 3).', 'Try one size smaller; keep it if it passes the gate.', 'Try one size larger only if specific slices fail and the cause is reasoning, not missing context or a bad tool description.', 'Re-run whenever the provider changes the model.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Which framework should I use?', 'Any of them can run this loop; pick the one your team can operate. See the framework teardowns.'],
['Do I need MCP?', 'Not for three internal tools. Use it when tools are shared across agents or teams.'],
['Should the agent see the whole order history?', 'Only the order in the ticket; less data, less risk.']]))
