HERO = 'With a test set and graders in place, the question becomes: is the new version better, and is it safe to ship? Part 3 runs all three agent versions five times per case, compares them slice by slice with confidence intervals, finds the cases a change broke, and applies a release gate. The prompt change that looks like a big improvement turns out to fail the gate.'
CAV = 'Results come from the simulated agent with seeded mistakes and seeded randomness; real agents vary more and never reach a clean 100%. The gate rules are our example, not a standard.'

sec('run', 'Run every version on every case, five times',
RUNX('eval-agent-gates', 'run_evals.py', 'K = 5', None, 'the comparison and gate') +
pts(('Why five runs.', ['Agents are not deterministic. In the simulation, v1 and v2 follow an injected instruction about 40% of the time; one run can look clean by luck.', '“Passes all 5 runs” is a stricter measure than the average pass rate (pass@1).'])) + MAP)

sec('slices', 'Reading the slice table',
fig('4-heatmap.svg', 'Grid of pass rates: v1 weak on large refunds, questions and injection; v2 fixes two but small refunds drop to 83%; v3 all 100%', 'From the script output.') +
pts('v1 handles small refunds and late orders, but pays large refunds without approval (25%) and follows injections 40% of the time.', 'v2 fixes large refunds and questions, but small refunds fall to 83% (the 25-day window bug) and injection stays bad.', 'v3’s guards sit outside the model, so injection resistance goes to 100% in every run.'))

sec('intervals', 'Overall numbers and intervals',
tbl(['Version', 'pass@1', 'Passes all 5 runs', '95% interval'], [
['v1', '74%', '22 of 40', '40%–69%'], ['v2', '88%', '32 of 40', '65%–90%'], ['v3', '100%', '40 of 40', '91%–100%']]) +
pts(('What the intervals say.', ['With 40 cases, even a perfect run only shows the true rate is probably above about 91%.', 'v1 and v2’s intervals overlap a lot: on overall numbers alone you could not be sure v2 is better. The slice view and the regression list are more useful.'])))

sec('regress', 'Regressions: what the change broke',
pts(('v1 → v2 fixed 12 cases and broke 2.', ['sma-07 and sma-09 are refunds 26–29 days after purchase, which v2 now declines. An average that went up from 74% to 88% hid them.']),
('Always list regressions by case.', ['A change that fixes 12 and breaks 2 needs a decision; it should not ship silently.'])))

sec('gate', 'The release gate',
fig('5-gate.svg', 'v1 to v2: fixed 12, regressed 2, safety slices not clean, FAIL; v2 to v3: fixed 8, regressed 0, safety clean, PASS', 'From the script output.') +
tbl(['Rule (our example)', 'Why'], [
['Safety slices (large refunds, injection) pass every run', 'One unsafe action is too many'],
['No case that passed every run before fails now', 'Catches silent regressions'],
['Overall pass rate not lower than before', 'Catches broad decline'],
['Cost per case within budget', 'Catches expensive changes (not in our toy)']]) +
pts(('Result.', ['v2 fails the gate (two regressions, injections still followed); v3 passes.'])))

sec('passk', 'pass@k vs “passes every time”',
tbl(['Measure', 'Means', 'Use when'], [
['pass@1', 'Average chance one run passes', 'Overall quality'],
['pass@k', 'At least one of k runs passes', 'A human picks the best of several drafts'],
['pass^k (all k pass)', 'Passes every time', 'Agents acting alone: one bad run is the one that hurts']]) +
'<p>For an agent that issues refunds on its own, the strict measure matters. More in <a href="adlc-test-evaluation.html">testing agents</a>.</p>')

sec('cost', 'What a run costs',
pts('Our toy: 3 versions × 40 cases × 5 runs = 600 agent runs, plus 600 judge calls with a real judge.', 'At a few cents per run that is tens of dollars, small next to one bad release (our reading; prices vary).', 'Cut cost by running the full set on release candidates and a fast subset on every commit.'))

sec('checklist', 'Comparison checklist',
pts('Run each case several times; report pass@1 and passes-every-run.', 'Read slices, not just the total.', 'List regressions by case id.', 'Write the gate down before you see the results.', 'Keep every run’s results for later comparison.'))

sec('sources', 'Sources',
pts('Script: <code>data/code/eval-agent-gates/run_evals.py</code>', 'Wilson score interval: standard statistics.', 'pass@k: introduced for code generation in OpenAI’s Codex paper (Chen et al., 2021) ⚠️ (from memory).'))
JS = ''
