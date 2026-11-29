HERO = 'An evaluation that runs once before launch is a snapshot. Part 4 makes it a habit: the test set runs on every prompt, model or tool change in CI, a sample of live conversations is graded in production, and every failure or incident becomes a new test case. It closes with the tools teams use, how to keep a test set healthy, and a starter checklist.'
CAV = 'The pipeline is our design, built on common practice. Tool descriptions come from their public repositories and docs where we could read them; capabilities we could not confirm are marked ⚠️. No tool is recommended over another.'

sec('pipeline', 'Evals in the delivery pipeline',
fig('6-pipeline.svg', 'Change, offline evals, gate, canary, online evals, new cases, looping back', 'Our pipeline.') +
tbl(['Stage', 'What runs', 'Blocks a release?'], [
['Every commit', 'Fast subset: safety slices + 10 random cases, 1 run', 'Yes, on safety failures'],
['Release candidate', 'Full set, 5 runs, all graders', 'Yes, the gate from Part 3'],
['Canary', 'Small share of real traffic, online judge', 'Yes, on guard metrics'],
['Production', 'Daily sample of conversations, judge + human review', 'Triggers an incident if severe']]) + MAP)

sec('ci', 'Wiring it into CI',
CODE('CI step (shape only)', '''# .github/workflows/agent-evals.yml (excerpt)
- name: Agent evals
  run: |
    python3 evals/run_evals.py --set evals/cases.json --runs 5 --out results.json
    python3 evals/gate.py results.json --baseline main   # exits 1 on FAIL''', 'example, not executed') +
pts('Store results as artefacts so the next run can compare against them.', 'Run the gate against the main branch’s last results, not a fixed number.', 'Treat provider model updates as changes: re-run the set when a model version changes (see <a href="adlc-release-rollout.html">release and rollout</a>).'))

sec('online', 'Online evals in production',
pts(('Sample, then grade.', ['Grade a daily sample of real conversations with the same judge, plus a small human review.']),
('Watch signals that need no labels.', ['Escalation rate, repeat contacts, refunds per day, tool errors, cost per conversation (see <a href="adlc-operations-observability.html">operations and observability</a>).']),
('Privacy.', ['Strip personal data before storing conversations as test cases; follow your retention rules.'])))

sec('incidents', 'Every failure becomes a test',
pts('When a conversation goes wrong in production, add it (anonymised) to the right slice with the correct expected outcome.', 'When a public incident in your domain appears, ask whether your agent would fail it and add a case (the injection slice in Part 1 came from the Supabase case).', 'Follow the incident loop from <a href="agent-failures-playbook.html">the failures playbook</a>: the last step is always “add a test”.'))

sec('health', 'Keeping the test set healthy',
tbl(['Problem', 'Sign', 'Fix'], [
['Saturation', 'Every version passes every case', 'Add harder and newer cases'],
['Stale cases', 'Policy changed, expectation did not', 'Review expectations with each policy change'],
['Leakage', 'Cases copied into prompts or examples', 'Keep test cases out of the agent’s context'],
['Imbalance', 'Mostly easy cases', 'Grow safety and boundary slices first'],
['Flaky judge', 'Same reply graded differently', 'Fix rubric; majority of three; check agreement']]))

sec('tools', 'Tools teams use',
tbl(['Tool', 'What it is', 'Notes'], [
['promptfoo', 'Open-source CLI for prompt and agent test cases with assertions and model-graded checks', 'Config-file driven; CI friendly ⚠️'],
['Inspect (UK AI Security Institute)', 'Open-source framework for model and agent evaluations', 'Used for safety evaluations ⚠️'],
['Ragas', 'Open-source metrics for RAG and agent pipelines', 'Retrieval-focused metrics ⚠️'],
['LangSmith', 'LangChain’s hosted tracing and evaluation', 'Datasets, experiments, online evals ⚠️'],
['Braintrust, Langfuse, Arize Phoenix and others', 'Tracing plus evaluation platforms', 'Hosted or self-hosted ⚠️']]) +
pts(('Our reading.', ['Start with a script like ours and a JSON file; move to a tool when you need dashboards, team review or many agents. The method matters more than the tool.'])))

sec('starter', 'A starter kit in one afternoon',
pts('Write 30–50 cases in five slices, with expected outcomes.', 'Add code graders for outcomes and safety rules.', 'Add a judge for grounding, with a rubric and 20 hand labels.', 'Run 3–5 times per case; save results.', 'Write the gate; run it on your next change.', 'Add every new failure as a case.'))

sec('checklist', 'Series checklist',
pts('Test set with slices, owners, boundaries and incidents.', 'Code graders first, judge second, judge checked against humans.', 'Several runs per case; slices, intervals and regressions.', 'A written gate in CI.', 'Online sampling and an incident-to-test loop.'))

sec('sources', 'Sources',
pts(A('https://github.com/promptfoo/promptfoo', 'promptfoo (GitHub)'), A('https://github.com/UKGovernmentBEIS/inspect_ai', 'Inspect (GitHub)'), A('https://github.com/explodinggradients/ragas', 'Ragas (GitHub)'), 'Series scripts: <code>data/code/eval-agent-*/</code>'))
JS = ''
