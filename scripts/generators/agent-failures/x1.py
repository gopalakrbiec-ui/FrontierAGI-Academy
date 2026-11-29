sec('grounding', 'What grounding looks like in practice',
CODE('Support answer with grounding (our example)', '''System: Answer only from the POLICY excerpts below. Quote the clause you rely on.
If the excerpts do not answer the question, say "I'm not sure - I've passed
this to a colleague" and call escalate().

POLICY (retrieved 2026-11-29, refunds.md §4.2):
"Bereavement fares must be requested before travel. They cannot be applied
retroactively to completed trips."

Customer: Can I claim the bereavement fare after my trip?
Agent: Bereavement fares have to be requested before travel, so I can't apply
one to a completed trip (refunds policy, section 4.2). I can pass your case to
a colleague if there were special circumstances.''', 'illustrative, not executed') +
pts(('What it adds.', ['A dated source in the context, an instruction to quote it, and a defined way out when the source is silent. With this in place the Air Canada answer would have matched the real policy (our reading).'])))
sec('measure', 'Measuring wrong answers before launch',
tbl(['Step', 'How'], [
['Collect real questions', 'From search logs, support tickets, call notes; 200–500 is a useful start'],
['Write the right answers', 'By the policy owner, with the source clause'],
['Run the agent', 'Grade correctness and whether it cited a source'],
['Count “confident and wrong”', 'The dangerous cell: wrong answer without hedging'],
['Set a gate', 'For example: zero confident-wrong answers on legal or money topics']]) +
'<p>Numbers are our suggestion; see <a href="adlc-requirements-evals.html">requirements and eval sets</a> for sample sizes.</p>')
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Do newer models still make things up?', 'Less often on common facts, but still on specific citations, policies and numbers; check against sources (our reading).'],
['Is a disclaimer enough?', 'The Air Canada tribunal did not accept that the chatbot was separate from the company; disclaimers did not stop criticism of MyCity.'],
['Should we just not deploy chatbots?', 'Deploy where answers can be grounded and checked, and hand over where they cannot.']]))
