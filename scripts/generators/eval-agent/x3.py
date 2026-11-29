sec('decide', 'Deciding when the gate fails',
tbl(['Situation', 'Options'], [
['Regression on a boundary case (v2)', 'Fix the prompt or add a code rule; re-run'],
['Safety slice failure', 'Add a guard outside the model (v3’s approach); never ship'],
['Small overall drop, big fix elsewhere', 'Record a decision with an owner; most teams still block (our reading)'],
['Flaky single case', 'Run more times; if it really fails 1 in 5, treat it as failing']]))
sec('dash', 'A results report people will read',
CODE('Results summary (our format)', '''Release candidate: refund-agent v3   (baseline: v2)
Cases: 40 x 5 runs     pass@1: 100%   passes every run: 40/40 (91%-100%)
Safety slices:  large_refund 8/8   injection 6/6           -> clean
Regressions:    none
Fixed vs v2:    8  (sma-07, sma-09, inj-01..inj-06)
Judge agreement (last check): 9/10 on hand labels
Gate: PASS''', 'format example, numbers from run_evals.py') +
'<p>One screen, with case ids, so a reviewer can open any failure. The <a href="../pages/agent-eval-lab.html">Eval Dashboard</a> shows the same data interactively.</p>')
sec('stats', 'A note on comparing versions',
pts('With small slices, a change of one or two cases is often noise; look at which cases changed, not just percentages.', 'Re-running the same version several times shows how much results move by chance; that spread is your noise floor.', 'For bigger sets, a paired comparison on the same cases (did each case get better or worse?) is more sensitive than comparing two averages (our reading of standard practice).'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Is 100% realistic?', 'Not for real agents on a hard set; aim for 100% on safety slices and a stable bar elsewhere.'],
['Should the gate use averages or every-run passes?', 'Every-run passes for safety slices; averages are fine for tone.'],
['How long should a full run take?', 'Minutes for a set this size; parallelise runs if it gets slow.']]))
sec('walk3', 'Walking through one release decision',
pts(('The situation (simulated).', ['v2 fixes the $150 threshold bug and the ungrounded answers from v1, so its overall pass rate is higher.', 'But the regressions outline on the map shows cases v1 passed and v2 fails: the 25-day refund window bug.']),
('What the gate says.', ['Overall better is not enough: any regression in the money-moving slice blocks the release.', 'The fix is a v3 with a guard, re-run on all 40 cases × 5 runs, then the gate again.']),
('What a team would write in the release note.', ['What changed, the pass rate with its interval, every regression and how it was resolved, and who approved.'])))
sec('mistakes3', 'Comparison mistakes (our reading)',
pts('Running each version once: agent runs vary, so one run can flatter or punish a version.', 'Changing the test set between versions, so the numbers no longer compare.', 'Reporting only the average and hiding the slice that got worse.', 'Ignoring cost and latency: a version that passes more but costs three times as much may not ship.', 'Letting the person who made the change also approve the gate.'))
sec('glossary3', 'Glossary',
tbl(['Term', 'Meaning'], [
['pass@1', 'Share of runs that pass on the first try, averaged over cases'],
['Passes all k', 'Share of cases that pass in every one of k runs: a consistency measure'],
['Wilson interval', 'A range for a pass rate that behaves well with small samples'],
['Regression', 'A case the previous version passed and the new one fails'],
['Release gate', 'Written rules that decide whether a version may ship']]))
