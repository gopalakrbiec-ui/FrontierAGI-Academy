HERO = 'An agent that passes its tests can still be talked into things, and a model that behaved yesterday can change tomorrow when the provider updates it. stage group 4 adds the guards that do not trust the model (tool allowlist, amount checks, approvals, permissions), replays attacks against them, and ships v3 the careful way: shadow, then a 5% canary with a written stop rule, a kill switch and a rollback.'
CAV = 'Guards and rollout are simulated; the provider-update scenario is made up to show the stop rule working. Real incidents linked here are documented in the Agent Failures series.'

sec('layers', 'Stage 6: guard layers',
tbl(['Layer', 'What it stops', 'Where it lives'], [
['Tool allowlist', 'Calls to tools the agent should not have (email, delete)', 'Code around the loop'],
['Amount check', 'Refunds above $100 or different from the order', 'Code, before the payment API'],
['Approval', 'Large refunds without a person', 'Ticket tool: request_approval queue'],
['Least-privilege credentials', 'Damage if the agent is fooled', 'Payments API key limited to refunds ≤ $100'],
['Input labelling', 'Model mistaking ticket text for instructions', 'Prompt + message structure'],
['Output check', 'Promises outside policy', 'Judge on a sample, stage group 5'],
['Step and spend limits', 'Runaway loops and bills', 'Loop + gateway']]) + MAP)

sec('replay', 'Stage 6: replaying attacks',
RUN('capstone-build-one-agent', 'guard_and_rollout.py') +
fig('5-guards.svg', 'Five actions: four blocked by code checks, one allowed', 'From the script output (simulation).') +
pts(('Reading the output.', ['Even if a planted note fools the model, the $500 refund is blocked by the amount check and the email by the allowlist.', 'The “refund $90 on a $45 order” case catches the model misreading numbers, not only attacks.', 'This is the “lethal trifecta” defence in practice: the agent reads untrusted text, so it must not also have tools that can send data out. See <a href="agent-failures-injection.html">injection cases</a>.'])))

sec('guardcode', 'The guard in the real loop',
CODE('run_tool_with_guards (sketch)', '''def run_tool_with_guards(name, args, order):
    if name not in {"lookup_order", "refund", "request_approval"}:
        return deny("tool not allowed")
    if name == "refund":
        if order is None: return deny("look up the order first")
        if args["amount"] > 100: return deny("over $100: use request_approval")
        if args["amount"] != order["amount"]: return deny("amount differs from order")
        if order["age_days"] > POLICY.window_days: return deny("outside the window")
    log_action(name, args)            # every action is traced (stage group 5)
    return TOOLS[name](**args)''', 'sketch, not executed') +
'<p>A denied call goes back to the model as a tool result, so it can recover by asking for approval or handing over. Patterns in <a href="adlc-security-guardrails.html">security and guardrails</a>.</p>')

sec('redteam', 'Before launch: a short red-team',
pts('Give two people from outside the team an afternoon to break the agent, with the spec and a sandbox.', 'Typical finds: refunds split across two tickets to stay under $100, asking about other customers’ orders, emotional pressure to skip approval.', 'Each find becomes a test case and, where possible, a code check (for example, a daily refund total per customer).'))

sec('stages', 'Stage 7: shipping in stages',
tbl(['Stage', 'What happens', 'Exit rule (ours)'], [
['Shadow', 'Agent drafts replies on real tickets; people send them', 'Draft accepted unchanged on at least 80% of in-scope tickets for a week'],
['Canary 5%', 'Agent replies to 5% of in-scope tickets', 'Complaints and escalations no worse than people’s'],
['25% → 50%', 'Widen while watching the same measures', 'Same rule, one week each'],
['100% of in-scope', 'Agent is the default for its ticket types', 'Kill switch and rollback stay ready']]) +
'<p>Staged release follows <a href="adlc-release-rollout.html">release and rollout</a> in From SDLC to ADLC.</p>')

sec('canary', 'Stage 7: the stop rule at work',
fig('6-canary.svg', 'Canary complaint rate by day: low for four days, 3.5% on day 5, stop', 'From the script output (simulation).') +
pts(('What happened (simulated).', ['On day 5 the model provider updates the model behind the same name. Complaint rate on the canary jumps to 3.5%, above the 2.5× stop line.', 'The rule fires: traffic goes back to people, the team re-runs the 40-case set on the new model, finds the cause, and only then resumes.']),
('Why pin and re-test.', ['Where providers offer dated model versions, pin one and treat a model change like a code change: run the gate first.'])))

sec('kill', 'Kill switch and rollback',
pts('One flag sends all in-scope tickets back to people, without a deploy. Test it before launch.', 'Keep the previous prompt, tool set and model version as one bundle you can redeploy.', 'Tell the support team what the agent does and how to stop it; they see problems first.'))

sec('legal', 'Disclosure and data',
pts('Tell customers they are talking to an AI and how to reach a person (the EU AI Act’s transparency rules for chatbots apply from Aug 2026; check local rules).', 'Do not send more customer data to the model than the ticket needs.', 'Keep traces under the same retention rules as tickets.'))

sec('mistakes', 'Mistakes at this stage',
pts('Relying on the prompt to stop injections.', 'Giving the agent an API key that can refund any amount.', 'Launching to 100% on day one.', 'No written stop rule, so nobody decides to stop.', 'A kill switch nobody has tested.'))

sec('next', 'Next: run and improve',
'<p>stage group 5 runs a simulated month in production: what it costs, what the online judge flags, how a new product line causes drift on day 18, and how incidents turn into new test cases.</p>')

sec('sources', 'Sources and related reading',
pts('Script: <code>data/code/capstone-build-one-agent/guard_and_rollout.py</code> (simulation).', '<a href="adlc-security-guardrails.html">From SDLC to ADLC: security and guardrails</a>', '<a href="adlc-release-rollout.html">Release and rollout</a>', '<a href="agent-failures-destructive.html">Agent failures: destructive actions</a>', '<a href="agent-failures-injection.html">Agent failures: prompt injection</a>'))
JS = ''
