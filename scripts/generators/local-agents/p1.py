HERO = 'Most agents call a frontier model over an API. A growing number run on open-weight models instead: on a company’s own GPUs, or on a laptop or phone with no network at all. This opening part explains what “open-weight” means, why teams choose it (privacy, cost, control, offline use), what they give up, and how fast the supply of open models has grown, using the releases tracked on this site.'
CAV = 'Model release data comes from this site’s hand-curated Model Release Map (some rows from secondary sources ⚠️). Runtime facts come from the projects’ GitHub READMEs read on 29 Nov 2026. We could not run models in our sandbox, so this series has no measured speeds; costs and memory figures come from our own scripts with example inputs.'

sec('what', 'What “open-weight” means',
tbl(['Term', 'Meaning', 'Example'], [
['Closed model', 'Only reachable through the lab’s API or apps', 'Frontier models from Anthropic, OpenAI’s flagship models, Gemini'],
['Open-weight', 'The trained weights can be downloaded and run anywhere, under a licence', 'Llama, Qwen, Gemma, Mistral, DeepSeek, Kimi, gpt-oss'],
['Open-source (strict sense)', 'Weights plus training code and data, under an open licence', 'Rare at the frontier'],
['Small / on-device model', 'Small enough for a laptop or phone, usually a few billion parameters', 'Gemma 4 12B, Nemotron 3.5 Bolt E4B']]) +
pts(('Licences matter.', ['“Open” licences range from permissive (Apache 2.0, MIT) to custom terms with use or size limits. Mistral Large 4, for example, was reported to ship under a modified-MIT “Mistral Ecosystem” licence ⚠️. Read the licence before building a product.'])) + MAP)

sec('why', 'Why teams run their own model',
tbl(['Reason', 'What it gives you', 'What it costs you'], [
['Privacy', 'Customer data never leaves your network or device', 'You secure and patch the stack yourself'],
['Cost at scale', 'Fixed GPU cost instead of per-token fees at high volume', 'Idle GPUs still cost money; you need engineers'],
['Control', 'Pin a version; fine-tune; no surprise model changes', 'You do the upgrades and evaluations'],
['Offline and latency', 'Works without a network; no round-trip to a cloud', 'Smaller models, less capable'],
['Sovereignty', 'Data and compute stay in your country', 'Hardware supply and local talent']]) +
fig('2-three-ways.svg', 'Three boxes: frontier API, self-hosted open model, on-device; the same agent code talks to all three', 'All three runtimes we cover document OpenAI-compatible servers.'))

sec('supply', 'How fast open models arrived',
fig('1-releases.svg', 'Bars by year: 3 in 2019, 1 in 2022, 7 in 2023, 13 in 2024, 15 in 2025, 17 in 2026', 'Open-weight language models in our release data.') +
pts(('What the data shows.', ['Open-weight releases in our dataset went from a handful before 2023 to 13–17 a year since 2024.', 'Big labs joined in: Meta (Llama 4, Apr 2025), OpenAI (gpt-oss-120b and gpt-oss-20b, Aug 2025), Google (Gemma 4, Apr 2026), NVIDIA (Nemotron 3.5 family, Oct 2026).', 'Chinese labs release often and openly: Qwen, DeepSeek, Moonshot (Kimi K2 → K3), Zhipu (GLM-5.x).']),
('Models built for local agents.', ['NVIDIA describes Nemotron 3.5 Bolt 74B-A9B as a 2-bit, 24 GB open model for local agents, and Bolt E4B (4 GB) as a small model for local voice agents and robots (the second from secondary coverage ⚠️).'])))

sec('gap', 'How far behind are open models?',
pts(('Our reading of the Model Release Map.', ['On most capability tiers in our data, the first open-weight model to reach a tier arrived months after the first closed one. See the open-vs-closed view of the <a href="../pages/model-releases.html">Model Release Map</a>.']),
('For agents specifically.', ['Long, multi-step tool use is where small open models struggle most (Part 3). Short, well-defined steps such as classification, extraction and routing are often good enough locally.']),
('Benchmarks.', ['Where open models have published scores, they appear in the <a href="../pages/benchmarks.html">Frontier Benchmark Tracker</a>; we add no new scores here.'])))

sec('who', 'Who runs agents locally today',
tbl(['Who', 'Typical setup', 'Why'], [
['Developers', 'Ollama or LM Studio on a laptop, a coding agent pointed at it', 'Privacy for code; free experimentation'],
['Regulated companies (banks, health, government)', 'vLLM or SGLang on their own GPUs', 'Data cannot leave; audit and control'],
['Product teams at high volume', 'Self-hosted open model behind a gateway', 'Cost per task at millions of tasks'],
['Device makers', 'Small models on phones, PCs, cars, robots', 'Offline, latency, battery'],
['Countries building sovereign AI', 'National compute + local-language open models', 'Sovereignty (see the <a href="../pages/ai-world-map.html">AI World Map</a>)']]) +
'<p>Ollama’s README lists integrations that launch coding agents (Claude Code, Codex, Copilot CLI, OpenCode and others) against a local model with one command.</p>')

sec('tradeoff', 'The trade-off in one table',
tbl(['', 'Frontier API', 'Self-hosted open', 'On-device'], [
['Quality on hard multi-step tasks', 'Highest', 'Good to high (large models)', 'Limited'],
['Data leaves your control', 'Yes (under contract)', 'No', 'No'],
['Cost shape', 'Per token', 'Fixed GPUs + people', 'Per device'],
['Who updates the model', 'The lab', 'You', 'You or the device maker'],
['Works offline', 'No', 'Inside your network', 'Yes']]) +
'<p>Our summary. Parts 2–4 put numbers on memory, reliability and cost.</p>')

sec('sources', 'Sources',
pts(A('../pages/model-releases.html', 'Model Release Map (this site)'), A('https://github.com/ollama/ollama', 'Ollama (GitHub)'), A('https://github.com/ggml-org/llama.cpp', 'llama.cpp (GitHub)'), A('https://openai.com/index/introducing-gpt-oss/', 'OpenAI: introducing gpt-oss'), A('https://ai.meta.com/blog/llama-4-multimodal-intelligence/', 'Meta: Llama 4'), A('https://blogs.nvidia.com/blog/nemotron-3-5-super-vl/', 'NVIDIA: Nemotron 3.5')))
JS = ''
