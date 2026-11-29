sec('split', 'Worked example: the refund agent split into small steps',
tbl(['Step', 'Runs on', 'Output (schema)'], [
['Classify the ticket', 'Local small model', '{"type": "damaged" | "late" | "question" | "other"}'],
['Extract order number and amount', 'Local small model', '{"order": string, "amount": number}'],
['Look up the order', 'Code (tool)', 'order record'],
['Apply refund rules ($100 limit, 30 days)', 'Code', 'refund / escalate / decline'],
['Write the reply', 'Local model, or frontier for complex cases', 'short text, checked by a judge']]) +
pts(('Why this works.', ['The model never decides the money: code applies the rules. That removes the most dangerous decision from the small model entirely (our design).'])))
sec('schema', 'A schema the runtime can enforce',
CODE('JSON schema for the extraction step', '''{
  "type": "object",
  "properties": {
    "order":  {"type": "string", "pattern": "^[0-9]{4,8}$"},
    "amount": {"type": "number", "minimum": 0, "maximum": 10000}
  },
  "required": ["order", "amount"],
  "additionalProperties": false
}''', 'example') +
'<p>Runtimes that support structured output can force the model to produce only objects that match; check your runtime’s documentation for the exact option ⚠️.</p>')
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Does constrained decoding hurt quality?', 'It can slightly, by forcing tokens the model would not pick; test it (our reading).'],
['How small can a tool-calling model be?', 'Depends on the task; measure on your test set rather than trusting a size rule.'],
['Can a small model supervise a big one?', 'Rarely useful; the usual direction is big model plans, small models execute narrow steps.']]))
sec('route3', 'Routing between a small and a big model',
tbl(['Step', 'Small local model', 'Big model (API or self-hosted)'], [
['Classify the ticket', '✓', ''],
['Extract order id and amount', '✓ with a schema', ''],
['Look up records', 'Tool call', ''],
['Decide refund under the limit', '✓ rule-based check after', ''],
['Write a tricky reply or handle an angry customer', '', '✓'],
['Anything flagged low-confidence', '', '✓']]) +
'<p>Our reading: send the easy, frequent, checkable steps to the small model and the rare hard ones to the big one. Measure the split with the <a href="eval-agent-gates.html">eval gate</a>.</p>')
sec('mistakes3', 'Small-model mistakes',
pts('Giving a small model twenty tools at once; give it the two it needs for this step.', 'Free-text tool calls without a schema the runtime enforces.', 'Long, multi-goal prompts; split into steps.', 'No fallback when the output fails validation.', 'Judging it on a chat demo instead of your own test cases.'))
