HERO = 'A small model on a laptop can classify a ticket, pull out an order number or draft a short reply. Asking it to run a long, multi-step agent loop is another matter. This part looks at what small and open models handle well, why tool calls break, how constrained decoding fixes the format (but not the decision), and how hybrid designs keep private steps local while sending hard reasoning elsewhere.'
CAV = 'The constrained-output script is a seeded simulation with illustrative error rates, not a measurement of any model. Runtime features come from READMEs; support for grammars and JSON schemas varies by runtime and version ⚠️. The hybrid design is our reference pattern.'

sec('good', 'What small models do well',
tbl(['Task', 'Why it suits a small model'], [
['Classification and routing', 'Short output from a fixed set of labels'],
['Extracting fields (order number, amount, date)', 'Copying from the input, checkable by code'],
['Redacting personal data', 'Pattern-heavy; runs before data leaves the device'],
['Short drafts and summaries', 'Low stakes, reviewed by a person'],
['Simple single tool calls', 'One step, a small schema']]) +
pts(('Where they struggle (our reading).', ['Long plans with many steps, recovering from tool errors, keeping track of state over long contexts, and following complex policies with exceptions.'])) + MAP)

sec('break', 'Why tool calls break',
pts('Format: the model writes almost-JSON, adds prose around it, or invents a tool name.', 'Arguments: wrong types, missing fields, made-up values.', 'Decision: the right format but the wrong tool or amount.', 'Chat templates: each model family expects tools described in its own template; a runtime with the wrong template breaks tool use silently ⚠️.'))

sec('constrained', 'Constrained decoding: fix the format',
RUN('local-agents-small', 'constrained.py') +
fig('4-constrained.svg', 'Stacked bars: free 82% ok, 11% bad format; free plus retry 91% ok; constrained 93% ok, 0% bad format, 7% wrong content', 'From the script output (illustrative rates).') +
pts(('Reading the output.', ['With free generation, about 11% of the simulated calls break the format; one retry recovers most of them.', 'Constrained decoding (the runtime only allows tokens that keep the output valid against a grammar or JSON schema) removes format errors entirely.', 'It does nothing about wrong decisions: about 7% still choose the wrong tool or amount, so the trajectory checks from <a href="eval-agent-graders.html">the eval series</a> still matter.'])))

sec('patterns', 'Design patterns for small-model agents',
tbl(['Pattern', 'How', 'Why it helps'], [
['Narrow steps', 'One job per call: classify, then extract, then decide', 'Each step is easy and testable'],
['Fixed workflows over free loops', 'Code decides the order; the model fills in each step', 'Fewer chances to go wrong (see <a href="multi-agent-map.html">workflows vs agents</a>)'],
['Schemas everywhere', 'JSON schema or grammar for every output', 'No format failures'],
['Few tools', 'Two or three tools with short descriptions', 'Less to choose from, less context'],
['Escalate when unsure', 'Low confidence or unknown cases go to a person or a bigger model', 'Small models fail quietly otherwise']]))

sec('hybrid', 'Hybrid designs',
fig('6-hybrid.svg', 'Ticket to local model (classify, redact) to router; easy cases answered locally, hard ones sent redacted to a frontier model; tools stay local', 'Our reference pattern.') +
pts(('How it works.', ['A local model sees the full ticket, classifies it and redacts personal data. A router answers easy cases locally and sends hard ones, redacted, to a frontier model. Tools that touch money or records stay inside your network.']),
('Where to build it.', ['A gateway is the natural place for routing and redaction (see <a href="agentic-llm-gateway.html">LLM gateways</a>).']),
('The catch.', ['Redaction can miss things; test it with the same rigour as any guardrail, and keep the lethal trifecta in mind (see <a href="agent-failures-injection.html">injection in the wild</a>).'])))

sec('coding', 'Local coding agents',
pts('Ollama’s README shows one-command launches of coding agents (Claude Code, Codex, Copilot CLI, OpenCode and others) against a local model.', 'Useful for private code and offline work; expect weaker results on large, multi-file changes than with frontier models (our reading).', 'Keep the same safety settings as with cloud models: a local model can delete files just as well (see <a href="agent-failures-destructive.html">agents that delete things</a>).'))

sec('test', 'Testing a small model before you trust it',
pts('Run the same test set you use for your cloud agent (Part 1 of the eval series).', 'Compare per slice, not just overall: small models often pass easy slices and fail the safety ones.', 'Measure format errors separately from wrong decisions.', 'Test at the precision you will deploy (4-bit can behave differently from 16-bit).'))

sec('checklist', 'Small-model checklist',
pts('Narrow steps and fixed workflows.', 'Schemas or grammars for every output.', 'Two or three tools at most per step.', 'Escalation path for unsure or hard cases.', 'Same evals as the cloud agent, at the deployed precision.'))

sec('sources', 'Sources',
pts(A('https://github.com/ollama/ollama', 'Ollama README (integrations)'), A('https://github.com/vllm-project/vllm', 'vLLM README'), A('https://github.com/sgl-project/sglang', 'SGLang README'), 'Script: <code>data/code/local-agents-small/constrained.py</code>'))
JS = ''
