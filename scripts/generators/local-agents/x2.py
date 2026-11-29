sec('afternoon', 'Your first local agent in an afternoon',
tbl(['Step', 'Do', 'Check'], [
['1', 'Install Ollama or llama.cpp; pull a small instruct model with tool support', 'It answers a simple chat'],
['2', 'Start the OpenAI-compatible server', 'A curl request returns JSON'],
['3', 'Point your agent framework’s base URL at it', 'The agent runs end to end'],
['4', 'Give it one or two tools with JSON schemas', 'Tool calls parse every time'],
['5', 'Run your test set (eval series Part 1)', 'Compare with your cloud model per slice'],
['6', 'Decide: keep local, go hybrid, or stay in the cloud', 'Write the decision down']]) +
'<p>Our suggested steps; commands differ by runtime and version.</p>')
sec('speed', 'What makes it fast or slow',
pts('Memory bandwidth: generating each token reads the active weights from memory, so faster memory means faster output (our summary of common understanding).', 'Batching: servers (vLLM, SGLang) handle many requests together, which is why they suit production.', 'Context length: long prompts take longer to process and fill the KV cache.', 'We could not measure speeds in our sandbox; benchmark on your own hardware.'))
sec('faq', 'FAQ',
tbl(['Question', 'Short answer'], [
['Ollama or llama.cpp?', 'Ollama for convenience; llama.cpp for control. Ollama uses llama.cpp underneath, per its README.'],
['Do I need a GPU?', 'Not for small models on a laptop; yes for serving many users.'],
['Which precision should I use?', 'The highest that fits your memory; test lower ones on your tasks.']]))
