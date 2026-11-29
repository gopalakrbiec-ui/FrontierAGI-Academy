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
sec('worked2', 'Worked example: does it fit on one 24 GB card?',
pts(('The question.', ['A team wants a mid-size model for an internal agent on a single 24 GB GPU.']),
('The arithmetic (our method, as in the memory script).', ['Weights: parameters × bits ÷ 8. At 4-bit, a model with about 30 billion parameters needs roughly 15 GB before overheads.', 'KV cache: grows with context length and the number of parallel users; long agent sessions fill it fast.', 'Runtime overhead: a few GB.']),
('The answer.', ['One user with a modest context probably fits; several users with long contexts probably do not. Either shorten context (see <a href="context-eng-long-tasks.html">long tasks</a>), add memory, or pick a smaller model.'])))
sec('mistakes2', 'Running mistakes (our reading)',
pts('Benchmarking the model at 8-bit and shipping it at 4-bit without re-testing.', 'Leaving the default context length, then running out of memory under load.', 'Exposing the runtime’s HTTP port to the network without authentication.', 'Mismatched chat templates, which quietly break tool calls.', 'Testing with one user and launching to fifty.'))
sec('glossary2', 'Glossary',
tbl(['Term', 'Meaning'], [
['GGUF', 'A file format used by llama.cpp and tools built on it'],
['KV cache', 'Stored attention keys and values for tokens already processed'],
['Throughput', 'Tokens per second across all users'],
['Latency', 'Time for one user to see a reply'],
['OpenAI-compatible endpoint', 'An API shape many runtimes copy, so agent code can switch models']]))
