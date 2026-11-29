sec('cases', 'Three made-up deployments',
tbl(['Organisation', 'Choice', 'Why'], [
['A regional bank with 300,000 support tickets a month', 'Self-hosted open model on two GPUs, frontier API for hard cases with redaction', 'Data rules; volume near the crossover'],
['A start-up with 20,000 tasks a month', 'Frontier API', 'Cheapest by far; no infrastructure team'],
['A field-service company with poor connectivity', 'Small model on technicians’ laptops', 'Must work offline']]) +
'<p>Illustrative examples, not real companies.</p>')
sec('security', 'Security checklist for self-hosting',
pts('Download weights only from the publisher’s official repository; verify checksums.', 'Keep model servers off the public internet; put them behind your gateway with authentication.', 'Patch runtimes promptly; they parse untrusted model files and requests.', 'Log prompts and tool calls with the same retention rules as the rest of your data.', 'Apply the same agent guards as in the cloud (see <a href="agent-failures-playbook.html">failures playbook</a>).'))
sec('future', 'What could change by 2028 (our prediction)',
pts('Phones and laptops ship with capable small models, so simple agents run locally by default.', 'Hybrid routing becomes a standard gateway feature.', 'More countries fund local-language open models.', 'The cost gap narrows as hosted open-model APIs keep getting cheaper.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Is self-hosting worth it for a small company?', 'Usually not for cost alone; consider it for privacy or offline needs.'],
['Can I mix local and cloud?', 'Yes; that is the hybrid design in Part 3.'],
['What about electricity?', 'Included in GPU rental prices; for owned hardware add power and cooling (see the <a href="../pages/compute-stack.html">compute stack</a>).']]))
sec('hidden4', 'Costs people forget',
tbl(['Cost', 'Self-hosted', 'On-device', 'API'], [
['Engineers to run it', 'Yes, ongoing', 'Some, for packaging and updates', 'Little'],
['Idle hardware', 'Paid when unused', 'User’s device', 'None'],
['Upgrades to new models', 'Re-test and redeploy', 'Ship to every device', 'Provider does it (re-test anyway)'],
['Monitoring and security', 'You own it', 'Harder to see', 'Shared'],
['Evals', 'Needed', 'Needed', 'Needed']]) +
'<p>Our reading: the crossover in the cost script moves a lot once you count people, which is why the script has an engineers input.</p>')
sec('worked4', 'Worked example: an Indian insurer’s claims assistant (made up)',
pts('Volume: 200,000 claim documents a month, in English and three Indian languages.', 'Constraint: policyholder data should stay in India.', 'Choice: extraction and classification on a self-hosted open model in an Indian data centre; summary writing on the same model; rare hard cases to a person.', 'Why not on-device: documents arrive centrally, not on phones.', 'What to check: Indic-language accuracy on their own test set, before any cost maths.'))
sec('mistakes4', 'Decision mistakes',
pts('Choosing self-hosting for privacy without checking what the API contract already guarantees.', 'Comparing token prices and ignoring engineer time.', 'Assuming today’s gap between open and frontier models stays fixed.', 'Committing to hardware before measuring real volume.'))
