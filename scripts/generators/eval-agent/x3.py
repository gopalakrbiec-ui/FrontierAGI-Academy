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
