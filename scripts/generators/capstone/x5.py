sec('signals', 'Signals that need action (our reading)',
tbl(['Signal', 'Likely cause', 'First step'], [
['Flagged tickets rise for one topic', 'Policy or data gap', 'Read 20 traces; update the source text'],
['Cost per ticket rises', 'More steps per ticket, longer context', 'Check step counts and context size by version'],
['Hand-offs rise', 'Scope creep or a broken tool', 'Check tool errors and new ticket types'],
['Complaints rise but judge is quiet', 'Judge rubric misses something', 'Compare judge verdicts with complaints; update the rubric'],
['Everything flat after a model update', 'Good, but re-run the gate anyway', 'Keep the canary habit']]))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['How much of the traffic should the judge sample?', 'Enough to see weekly trends; a few percent is common. Add people on a smaller sample.'],
['When do we retire a test case?', 'When it duplicates others or the behaviour it checks no longer exists.'],
['When is the agent “done”?', 'Never; it is a product with an owner, like any other system.']]))
