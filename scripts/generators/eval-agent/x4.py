sec('roles', 'Who owns what',
tbl(['Role', 'Owns'], [
['Agent owner', 'Prompt, tools, the gate decision'],
['Policy owner', 'Expected outcomes for business slices'],
['Security owner', 'Injection and permission slices'],
['Eval owner', 'Test-set health, judge checks, the CI job'],
['Support lead', 'Weekly review of live samples']]) +
'<p>See <a href="adlc-teams-roles.html">teams and roles</a> for how these roles appear in agent teams.</p>')
sec('cadence', 'A weekly rhythm',
tbl(['Day', 'Do'], [
['Every change', 'Fast subset in CI; full set on release candidates'],
['Daily', 'Online sample graded; alerts on guard metrics'],
['Weekly', 'Read 20 live conversations; add new failures as cases'],
['Monthly', 'Re-check the judge against fresh hand labels; prune stale cases'],
['On model updates', 'Full set before switching versions']]))
sec('template', 'Starter template',
CODE('evals/ folder layout (our suggestion)', '''evals/
  cases.json          # the test set (versioned)
  graders.py          # code graders + judge call
  run_evals.py        # runs versions, writes results.json
  gate.py             # reads results, exits 1 on FAIL
  labels/judge.json   # hand labels for checking the judge
  results/            # one file per run, kept for comparison''', 'layout, not executed') +
'<p>The three runnable scripts in this series are a working starting point for <code>graders.py</code> and <code>run_evals.py</code>.</p>')
sec('limits', 'What evals cannot tell you',
pts('Whether customers are happy: combine with satisfaction and repeat-contact data.', 'Attacks nobody has thought of yet: red-teaming and monitoring still matter (see <a href="adlc-security-guardrails.html">security</a>).', 'Behaviour on data unlike the test set: keep adding real cases.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Which tool should we pick?', 'Whichever fits your stack; start with a script and move when you need team features.'],
['How big should the set grow?', 'Hundreds of cases for a production agent, with safety slices in the tens each (our suggestion).'],
['Can evals run themselves?', 'Running them, yes; deciding what counts as correct still needs people.']]))
sec('incident4', 'Worked example: from a bad conversation to a test (illustrative)',
tbl(['Step', 'What happens'], [
['1. Spotted', 'An online judge flags a reply promising a refund the policy does not allow'],
['2. Triage', 'A person confirms it is real, tags the slice (policy edge) and the cause (prompt)'],
['3. Turned into a case', 'Customer, order and message copied into the test set with personal data removed, plus the expected behaviour'],
['4. Fixed', 'Prompt or guard changed; new version run on all cases'],
['5. Gated', 'The new case must pass in every run; no other regressions allowed'],
['6. Watched', 'The online check for this pattern stays on for a month']]) +
'<p>The test set grows from real failures, which is what keeps it relevant (our reading).</p>')
sec('maturity4', 'Where is your team? (our reading)',
tbl(['Level', 'What it looks like', 'Next step'], [
['0', 'Manual spot checks before release', 'Write 20 cases with expected behaviour'],
['1', 'A test set run by hand', 'Add code graders and run it in CI'],
['2', 'CI gate with code graders', 'Add a checked LLM judge and repeated runs'],
['3', 'Gate plus online evals', 'Feed incidents back into the test set'],
['4', 'Closed loop with owners and a weekly rhythm', 'Keep the set healthy; retire stale cases']]))
sec('mistakes4', 'Production mistakes',
pts('Online judges with no human sampling: drift goes unnoticed.', 'Logging conversations without consent or redaction.', 'Alert thresholds so tight the team ignores them.', 'A test set that only ever grows and gets slow and expensive; prune duplicates.'))
