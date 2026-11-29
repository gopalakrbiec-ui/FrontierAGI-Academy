HERO = 'Is running your own model actually cheaper, and is it actually more private? This closing part runs a cost model for the refund agent four ways across volumes from 10,000 to 5 million tasks a month, explains what privacy and sovereignty do and do not buy you, looks at India’s language models and compute, and ends with an operations checklist.'
CAV = 'All prices in the cost script are example inputs, not quotes; change them for your situation. India figures come from earlier articles on this site and are marked ⚠️ where they rest on secondary sources. Legal points are general, not legal advice.'

sec('cost', 'What it costs, four ways',
RUN('local-agents-cost', 'cost_crossover.py') +
fig('5-cost.svg', 'Log-scale lines: frontier API rising from $270 to $135,000; open model via API from $17 to $8,400; self-hosted flat near $9,650 then $14,333; on-device flat at $2,222', 'From the script output (example prices).') +
pts(('Reading the output.', ['A frontier API is cheapest at low volume and most expensive at high volume.', 'Self-hosting two GPUs plus part of an engineer costs about $9,650 a month whatever the volume, so it beats the frontier API above roughly 360,000 tasks a month with these inputs.', 'An open model bought through a hosted API is cheapest at every volume here: if privacy is not the reason, you may not need to run anything yourself.', 'On-device cost is per user (hardware amortised), not per task.']),
('What the toy leaves out.', ['Quality differences (a cheaper model that fails more costs more in escalations), idle capacity, redundancy, and the engineering time to build the stack in the first place.'])) + MAP)

sec('privacy', 'What privacy really buys you',
tbl(['You get', 'You do not automatically get'], [
['Data never leaves your device or network', 'Security: you now patch and protect the model servers'],
['No vendor retention or training questions', 'Correctness: a local model can still leak data through tools it has access to'],
['Control over logs', 'Compliance: you still need consent, retention and access rules'],
['Offline operation', 'Protection from prompt injection (see <a href="agent-failures-injection.html">injection in the wild</a>)']]) +
pts(('Our reading.', ['Local models remove one risk (sending data to a vendor) and add others (running infrastructure). The lethal trifecta applies to local agents exactly as it does to cloud ones.'])))

sec('sovereign', 'Sovereignty',
pts('Countries and companies want models and compute they control: national compute programmes, local-language models and data residency rules.', 'Open-weight models make sovereignty practical: you can run a capable model in your own data centre without a foreign API.', 'See the sovereign-compute layer of the <a href="../pages/ai-world-map.html">AI World Map</a> for which governments run national GPU systems.'))

sec('india', 'India: languages, compute and cost',
pts(('Languages.', ['Most Indian users mix languages. Check every model and component for Indian-language support: AI4Bharat’s IndicF5 speech model covers 11 Indian languages (its README, covered in our <a href="voice-agents-production.html">voice agents</a> series); Indian labs such as Sarvam build Indic models ⚠️ (we could not open their repositories from our sandbox).']),
('Compute.', ['The IndiaAI Mission offers subsidised GPU access to Indian start-ups and researchers ⚠️; see the <a href="frontier-lab-startup-playbook.html">frontier lab start-up playbook</a> for figures and our assumed ₹88 per dollar, and the <a href="../pages/india-ai.html">India AI ecosystem</a> page.']),
('Cost.', ['At ₹88/$, the self-hosted example in the script is about ₹8.5 lakh a month; a frontier API at 1 million tasks about ₹24 lakh (our arithmetic on example prices). Lower local engineering costs shift the crossover towards self-hosting.']),
('Use cases.', ['Government and banking agents that must keep data in India; offline agents for field workers with poor connectivity; Indic-language customer support.'])))

sec('ops', 'Running local models day to day',
tbl(['Task', 'How often'], [
['Watch for new model and runtime releases', 'Weekly (the <a href="../pages/model-releases.html">Model Release Map</a> helps)'],
['Re-run the eval set before upgrading', 'Every change'],
['Patch the runtime and OS', 'Monthly or on security advisories'],
['Check GPU use and queue times', 'Daily dashboard'],
['Review licence terms of new models', 'Before each adoption']]))

sec('decide', 'Deciding, in five questions',
tbl(['Question', 'If yes'], [
['Must data stay on the device or in your network?', 'Self-hosted or on-device'],
['Does it have to work offline?', 'On-device'],
['Are tasks long and hard?', 'Frontier API, or hybrid'],
['Is volume in the hundreds of thousands of tasks a month or more?', 'Run the cost script; self-hosting may pay'],
['Do you have people to run it?', 'If not, an API (frontier or open-model) first']]) +
'<p>The <a href="../pages/local-agent-chooser.html">chooser map</a> runs these questions with sliders.</p>')

sec('checklist', 'Series checklist',
pts('Choose where the model runs for a reason: privacy, cost, offline or sovereignty.', 'Check the licence.', 'Work out memory and hardware before buying anything.', 'Design narrow steps and constrained outputs for small models; escalate the rest.', 'Run the cost model with your own prices.', 'Evaluate before and after every switch.'))

sec('sources', 'Sources',
pts(A('https://github.com/vllm-project/vllm', 'vLLM'), A('https://github.com/ollama/ollama', 'Ollama'), A('https://github.com/ai4bharat/IndicF5', 'AI4Bharat IndicF5'), A('../pages/ai-world-map.html', 'AI World Map (sovereign compute)'), 'Script: <code>data/code/local-agents-cost/cost_crossover.py</code>'))
JS = ''
