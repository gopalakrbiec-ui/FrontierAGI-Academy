HERO = 'Running a model yourself comes down to two questions: which runtime, and will it fit in memory? This part compares the runtimes people actually use (Ollama, llama.cpp, LM Studio, MLX on Macs, vLLM and SGLang on servers), explains quantisation in plain terms, and works out with a runnable script how much memory a model needs at each precision and context length, and which hardware it fits on.'
CAV = 'Runtime descriptions quote or summarise each project’s README (read 29 Nov 2026). The memory script uses generic model shapes, not any specific model’s published configuration; real runtimes add their own overhead. Quality loss from quantisation varies by model and method; we give no numbers for it.'

sec('runtimes', 'The runtimes',
tbl(['Runtime', 'What its README says', 'Best for'], [
['llama.cpp', '“LLM inference with minimal setup and state-of-the-art performance on a wide range of hardware - locally and in the cloud”; built on ggml; <code>llama serve</code> launches an OpenAI-compatible server', 'CPUs, laptops, mixed hardware; GGUF files'],
['Ollama', 'One-command model downloads and a REST API; lists llama.cpp as its backend; launches integrations such as Claude Code, Codex and OpenCode against local models', 'Developers who want it to just work'],
['LM Studio', 'Desktop app and <code>lms</code> command line for local models ⚠️ (README not checked in detail)', 'Non-developers; trying models'],
['MLX-LM', 'Runs and quantises models on Apple silicon with MLX; example 4-bit models from mlx-community', 'Macs'],
['vLLM', 'PagedAttention for KV memory; quantisation including FP8, MXFP4, NVFP4, INT8, INT4, GPTQ/AWQ, GGUF; OpenAI-compatible server “plus Anthropic Messages API and gRPC support”', 'Production serving on GPUs'],
['SGLang', 'High-performance serving; speculative decoding (SpecForge); used for rollouts by RL frameworks such as verl and slime', 'Production serving, agent and RL workloads']]) + MAP)

sec('quant', 'Quantisation in plain terms',
pts(('What it is.', ['Each weight is stored with fewer bits: 16-bit is the usual training precision; 8-bit halves the memory; 4-bit quarters it. Some runtimes go lower (NVIDIA describes a 2-bit Nemotron model for local agents).']),
('What it costs.', ['Some quality loss, usually small at 8-bit and larger at 4-bit and below, depending on the model and method. Test on your own tasks (see the <a href="eval-agent-testset.html">eval series</a>).']),
('Formats you will meet.', ['GGUF (llama.cpp, Ollama), MLX 4-bit (Macs), GPTQ/AWQ and FP8/FP4 variants (vLLM, SGLang).'])))

sec('memory', 'Will it fit? Weights plus KV cache',
RUN('local-agents-running', 'memory_calc.py') +
fig('3-memory.svg', 'Bars of weight memory at 16, 8 and 4 bits for 4B, 12B, 27B and 70B models', 'From the script output.') +
pts(('Reading the output.', ['Weights: about 2 bytes per parameter at 16-bit, 1 at 8-bit, half a byte at 4-bit. A 70B model needs 140 GB at 16-bit and 35 GB at 4-bit.', 'The KV cache grows with context: in our example shapes, a 12B model needs about 6 GB of cache at 32k tokens and 25 GB at 128k. Long agent sessions can need more memory for the cache than for the model.', 'At 4-bit with a 32k context, the 4B and 12B examples fit a 16 GB laptop on paper (in practice the operating system shares that memory), the 27B fits a 24 GB GPU or a 32 GB Mac, and the 70B needs an 80 GB GPU.'])))

sec('serve', 'Pointing an agent at a local model',
CODE('Same client code, local endpoint', '''from openai import OpenAI            # any OpenAI-compatible client

# llama.cpp:  llama serve -hf <model>       (README)
# vLLM:       vllm serve <model>            (OpenAI-compatible server)
client = OpenAI(base_url="http://localhost:8080/v1", api_key="local")

reply = client.chat.completions.create(
    model="local-model",
    messages=[{"role": "user", "content": "Classify this ticket: arrived broken, $40"}],
    tools=[REFUND_TOOL, ESCALATE_TOOL],   # tool support depends on the model and runtime
)''', 'example, not executed') +
pts('Because the endpoints are compatible, most frameworks (see <a href="agentic-frameworks-compared.html">frameworks compared</a>) switch with a URL change.', 'Tool calling and structured output depend on the model and the runtime’s chat template; test them (Part 3).'))

sec('hardware', 'Choosing hardware',
tbl(['Hardware', 'Fits (4-bit, our examples)', 'Good for'], [
['16 GB laptop', 'Small models (≈4B; 12B is tight)', 'Classification, extraction, drafting'],
['32–64 GB Mac (unified memory)', 'Up to ≈27B comfortably', 'Developer agents, private assistants'],
['Single 24 GB GPU', '≈27B at short contexts', 'Small team servers'],
['80 GB GPU', '≈70B', 'Production for one model'],
['Multi-GPU server', 'Large MoE models', 'Production at scale (see the <a href="agentic-blueprint-oss.html">open-source blueprint</a>)']]))

sec('checklist', 'Running checklist',
pts('Pick a runtime for the job: laptop (Ollama, llama.cpp, MLX) or server (vLLM, SGLang).', 'Work out memory for weights and the KV cache at your real context length.', 'Choose the highest precision that fits; test quality at lower ones.', 'Expose an OpenAI-compatible endpoint so your agent code does not change.', 'Pin model and runtime versions; re-run evals on every update.'))

sec('sources', 'Sources',
pts(A('https://github.com/ggml-org/llama.cpp', 'llama.cpp README'), A('https://github.com/ollama/ollama', 'Ollama README'), A('https://github.com/vllm-project/vllm', 'vLLM README'), A('https://github.com/sgl-project/sglang', 'SGLang README'), A('https://github.com/ml-explore/mlx-lm', 'MLX-LM README'), A('https://github.com/lmstudio-ai/lms', 'LM Studio lms ⚠️'), 'Script: <code>data/code/local-agents-running/memory_calc.py</code>'))
JS = ''
