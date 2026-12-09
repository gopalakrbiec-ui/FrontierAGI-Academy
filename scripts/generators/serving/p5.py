HERO = ('Parts 0 to 4 were physics on paper. Now Dev has to pick software that actually serves Qwen3-8B. '
        'Two open-source engines are the usual starting points: llama.cpp and vLLM. This part sets out what each project says it does, designs a fair test on Corvane\'s own traffic, '
        'and shows the decision as the deck Dev takes to Corvane\'s architecture board.')

VLLM = 'https://github.com/vllm-project/vllm'
LLCPP = 'https://github.com/ggml-org/llama.cpp'
LLSRV = 'https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md'

sec('two', 'Two engines, in their own words',
P('Both projects describe themselves on their GitHub pages. We quote those descriptions rather than benchmark claims, because neither publishes a comparison against the other on a workload like Corvane\'s.')
+ TBL(['', 'llama.cpp', 'vLLM'], [
    ['Stated goal', '"LLM inference with minimal setup and state-of-the-art performance on a wide range of hardware, locally and in the cloud"', '"Easy, fast, and cheap LLM serving for everyone" (project tagline)'],
    ['Runs on', 'CPUs, Apple silicon, consumer and data-centre GPUs', 'NVIDIA, AMD and Intel GPUs; x86, ARM and PowerPC CPUs; plugins for TPUs, Gaudi, Apple silicon and others'],
    ['Model format', 'GGUF files, many quantised variants', 'Hugging Face checkpoints; also GPTQ, AWQ, FP8, INT8, INT4, GGUF and others'],
    ['Memory for the KV cache', 'Slots sharing a unified KV buffer', 'PagedAttention: fixed-size blocks allocated as requests grow (Part 7)'],
    ['Batching', 'Continuous batching, on by default; parallel slots', 'Continuous batching, chunked prefill, prefix caching'],
    ['Server API', 'OpenAI-compatible and Anthropic Messages-compatible routes (<code>llama serve</code>)', 'OpenAI-compatible server, plus Anthropic Messages API and gRPC'],
    ['Many GPUs', 'Splits layers, or weights by rows, across GPUs (<code>--split-mode</code>; tensor mode marked experimental)', 'Tensor, pipeline, data, expert and context parallelism'],
    ['Extras', 'Speculative decoding; JSON-schema output; slot monitoring', 'Speculative decoding (n-gram, suffix, EAGLE and more); many quantisation formats']])
+ P('Sources: the ' + A(LLCPP, 'llama.cpp README') + ', its ' + A(LLSRV, 'server README') + ' and the ' + A(VLLM, 'vLLM README') + ', read on 9 December 2026. Feature lists change quickly; check before relying on one.')
+ PROG)

sec('fair', 'What a fair test looks like',
P('The tempting test, one prompt sent a hundred times, measures almost nothing that matters. It has no queue, no mix of lengths and a perfect prefix cache. Dev writes the test down first, using a synthetic month-end hour built from Part 0\'s load estimate:')
+ RUN('load_plan.py')
+ P('Two things stand out. Corvane sends about <b>15 tokens in for every token out</b>, so prefill matters more here than in a chatbot. And the busiest minute runs about 12% hotter than the hourly average.')
+ TBL(['Rule', 'Why'], [
    ['Same model, same number format, same GPU', 'Otherwise you compare formats, not engines'],
    ['Replay the recorded mix, with real arrival gaps', 'Queueing is where engines differ most'],
    ['Warm up first, then measure for at least 15 minutes', 'Start-up and graph capture distort the first minutes'],
    ['Report p95 first token, p95 gap between tokens, and goodput', 'Averages hide the stalls users notice (Part 6)'],
    ['Check output quality on a sample', 'A faster engine with a broken chat template is not faster'],
    ['Record cost per million tokens at the load that still meets targets', 'Peak throughput at unusable latency is not capacity']])
+ PREDICT('faster', 'Before testing: which engine will serve Corvane\'s mix faster on one H100?', ['llama.cpp', 'vLLM', 'Cannot know until measured on this mix'], 2,
          'The honest answer is the third. Each project optimises for different situations, both now do continuous batching, and published comparisons rarely use a 15:1 input-to-output mix. That is why the test plan comes before the choice.'))

DECK1 = DECK('dk-srv-5', 'Choosing the first serving engine', 'Dev Malhotra, platform lead', 'Corvane architecture board', 'week 2', [
 {'t': 'What we need from an engine', 'k': 'bullets', 'c': ['Serve Qwen3-8B on our own GPUs, inside our cloud account', 'OpenAI-compatible API, so the four teams change one URL', 'p95 first token under 1 s and 30+ tokens/s per user at month-end peak', 'A path to bigger models and several GPUs later'], 'n': 'The last point is what separates the two candidates most.'},
 {'t': 'Two candidates', 'k': 'two', 'c': ('llama.cpp', ['Minimal setup, runs on CPUs and most GPUs', 'GGUF quantised models', 'Continuous batching, parallel slots', 'Best fit: laptops, edge, small teams'], 'vLLM', ['PagedAttention, chunked prefill, prefix caching', 'Many quantisation formats', 'Tensor, pipeline, data and expert parallelism', 'Best fit: shared GPU service']), 'n': 'Both from the projects\' own READMEs.', 'tag': 'project descriptions'},
 {'t': 'Test plan', 'k': 'table', 'c': (['Step', 'Detail'], [['Traffic', 'Recorded month-end hour, 27.5k requests, 15:1 in:out'], ['Measures', 'p95 first token, p95 gap, goodput, $ per M tokens'], ['Quality', '100 drafter outputs graded against BF16 reference'], ['Length', '2 days per engine on one H100']]), 'n': 'Same model and format for both.'},
 {'t': 'Recommendation', 'k': 'bullets', 'c': ['vLLM for the shared production service, subject to the test', 'llama.cpp for developer laptops and offline demos', 'Re-run the test whenever either engine has a major release'], 'n': 'The board approved the test plan and a provisional choice of vLLM.', 'tag': '🔶 hypothetical decision'}], color='#0891b2')

sec('decide', 'The decision, as presented',
DECK1
+ HYP('engine', 'vLLM for the shared GPU service; llama.cpp for laptops and demos.', 'Corvane needs a shared service that will later span several GPUs, and vLLM\'s documented features (paged KV cache, chunked prefill, many forms of parallelism) are aimed at that.',
      'Choose SGLang, TensorRT-LLM or a managed endpoint; or run llama.cpp in production for a small, single-GPU service.', 'The test on Corvane\'s mix showing another engine meeting the targets at lower cost.')
+ REAL('start both engines on the same model', '''# llama.cpp (needs a GGUF version of the model)
llama serve -hf <a-Qwen3-8B-GGUF-repository> --parallel 8
# vLLM
vllm serve Qwen/Qwen3-8B --max-model-len 16384
# then replay the recorded hour against each with the same load generator''',
       'whether both report the same chat template and stop tokens, and the start-up time of each (vLLM\'s is longer because it captures GPU graphs and pre-allocates its cache).'))

sec('score', 'The scoreboard',
SCORE({'GPU': 'H100 (assumed)', 'Requests at once': '55 fit (Part 4)', 'First token': 'to be measured', 'Tokens/s per user': 'to be measured', '$ per M tokens': '~$0.26 ideal 🔶'},
      'Engine chosen provisionally: vLLM 🔶. Part 6 simulates how its scheduler handles Corvane\'s traffic, and finds that one GPU carries far less than Part 4\'s paper figure.')
+ YT('Why does a 15:1 input-to-output ratio make prefill matter more?', ['Every request spends much of its compute reading the prompt. A test with short prompts and long answers would mostly measure decode speed and miss Corvane\'s real bottleneck.']))

sec('sources', 'Sources',
UL('Engines: ' + A(LLCPP, 'llama.cpp README') + ', ' + A(LLSRV, 'llama.cpp server README') + ', ' + A(VLLM, 'vLLM README') + ' (all read 9 December 2026).',
   'PagedAttention and vLLM\'s design: ' + A('https://arxiv.org/abs/2309.06180', 'Kwon et al., 2023') + '.',
   'Script: <code>data/code/srv-05-first-server/load_plan.py</code> (synthetic traffic; all inputs assumed 🔶).'))
