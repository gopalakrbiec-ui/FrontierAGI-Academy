sec('history', 'A short history of open models',
tbl(['When', 'What happened'], [
['2019', 'GPT-2 weights released in stages; early open language models (our release data)'],
['Feb–Mar 2023', 'Meta’s LLaMA released to researchers; the weights spread widely ⚠️ (from memory); llama.cpp makes it run on laptops'],
['2023–24', 'Llama 2 and 3, Mistral, Qwen and others with licences that allow commercial use; quantised GGUF files become the norm for local use'],
['2025', 'DeepSeek, Qwen3 and Kimi K2 narrow the gap at the top; OpenAI releases gpt-oss (Aug 2025)'],
['2026', 'Gemma 4, Kimi K3, GLM-5.x, Qwen3.8, Mistral Large 4 open weights, NVIDIA’s Nemotron 3.5 Bolt models aimed at local agents']]) +
'<p>Dates after 2023 come from our <a href="../pages/model-releases.html">Model Release Map</a>; earlier items are general background.</p>')
sec('moe', 'Total vs active parameters',
pts('Many new open models are mixture-of-experts (MoE): “74B-A9B” means about 74 billion parameters in total, about 9 billion used per token.', 'Memory follows the total (all experts must be loaded); speed follows the active count.', 'That is why a large MoE model can run at usable speed on hardware with enough memory (see <a href="transformer-upgrades.html">transformer upgrades</a> for how MoE works).'))
sec('mistakes', 'Common mistakes',
pts('Choosing local for cost at low volume, where an API is cheaper (Part 4).', 'Ignoring the licence.', 'Testing at 16-bit, deploying at 4-bit.', 'Giving a small model the same long agent loop as a frontier model.', 'Assuming local means secure.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Is open-weight the same as free?', 'The weights cost nothing to download; hardware, power and people do not.'],
['Can I fine-tune open models?', 'Yes, licence permitting; that is one of the main reasons to use them.'],
['Will open models catch up with closed ones?', 'They have repeatedly reached earlier closed tiers within months in our data; whether that continues is open.']]))
sec('choose1', 'Picking a model family: what to compare',
tbl(['Question', 'Why it matters'], [
['What does the licence allow?', 'Some licences restrict commercial use, user counts or competing products'],
['Total and active parameters', 'Total sets memory; active sets speed (see above)'],
['Context length actually supported', 'The figure in the model card vs what your runtime and memory allow'],
['Tool calling format', 'Whether the runtime and your framework understand it'],
['Languages', 'Matters for Indic and other non-English work'],
['Sizes in the family', 'A small sibling for routing or drafts, a big one for hard steps']]) +
'<p>These are the questions; the answers change with every release, so check the model card and licence text itself.</p>')
sec('glossary1', 'Glossary',
tbl(['Term', 'Meaning'], [
['Open weights', 'The trained numbers are downloadable; training data and code may not be'],
['Open source (for AI)', 'Weights, code and enough data detail to rebuild: stricter than open weights'],
['Quantisation', 'Storing weights with fewer bits to save memory'],
['MoE', 'Mixture of experts: only some parameters run for each token'],
['Inference runtime', 'The program that loads the model and serves tokens']]))
