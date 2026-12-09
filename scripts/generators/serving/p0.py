HERO = ('One example runs through this whole series: Corvane Insurance serving an open 8-billion-parameter model on its own GPUs. '
        'Part 0 follows a single request from the underwriter\'s screen to the GPU and back, puts a number on every step from first principles, '
        'and sets the targets the next twelve parts have to hit.')

sec('scenario', 'Why Corvane wants its own model server',
SCEN(P('In ' + L('ns-insurance-build', 'North Star Part 2b') + ', <b>Corvane Insurance</b> (made up) built a submission triage agent whose summary drafter called a commercial model through a cloud gateway. '
       'The pilot worked, and now three more teams want the same thing: claims summaries, a staff assistant over the underwriting guidelines, and broker-email drafting.',
       'Two worries push Corvane to host a model itself: broker documents must stay inside its own cloud account, and at Corvane-wide volume the per-token bill starts to matter. '
       'The platform lead, <b>Dev Malhotra</b>, is asked a simple question: <i>what would it take to serve an open model ourselves, and would it be fast and cheap enough?</i>'))
+ P('The model Dev starts with is ' + A(QWEN, 'Qwen3-8B') + ': open weights under the Apache 2.0 licence, 8.2 billion parameters, a 32,768-token native context. '
    'It is a sensible first test: small enough for one GPU, big enough that every serving problem shows up. Part 9 moves to a larger model.')
+ PROG)

STEPS = [
 ('⌨️', 'The client sends a request', 'The drafter sends an HTTP request in the OpenAI-compatible format most engines accept: a list of messages, a maximum length, sampling settings.', '0 ms'),
 ('🧾', 'Chat template and tokenizer', 'The server wraps the messages in the model\'s chat template and turns the text into token IDs. 6,000 tokens for a typical drafter prompt 🔶.', '~ms'),
 ('🚦', 'The scheduler queues it', 'The request waits until the engine has memory for its KV cache and a slot in the next batch. Under load this wait can dominate (Part 6).', '0 to seconds'),
 ('⚡', 'Prefill', 'All 6,000 prompt tokens go through the model in one pass. This is heavy arithmetic, and it ends with the first output token: time to first token.', '~0.2 s ideal'),
 ('🔁', 'Decode loop', 'One new token per forward pass. Each pass reads every weight and the growing KV cache from GPU memory. 500 passes for a one-page summary.', '~7 ms per token'),
 ('📡', 'Stream back', 'Each token is turned back into text and streamed to the client as it is produced, so the underwriter sees words appear.', 'continuous'),
 ('🧹', 'Finish and free', 'At the end-of-sequence token or the length limit, the request\'s KV cache is freed for the next one.', 'end')]

sec('trace', 'One request, step by step',
P('Press play to follow one drafter request. The times are ideal-hardware estimates for one request alone on one H100, calculated below.')
+ TRACE(STEPS)
+ PREDICT('decode-share', 'For this request (6,000 tokens in, 500 out), what share of the total time is the decode loop?', ['About 20%', 'About 50%', 'About 95%'], 2,
          'About <b>95%</b>. Reading 6,000 tokens happens in one big parallel pass; writing 500 tokens takes 500 passes, one after another. Output length, not prompt length, sets most of the wait.')
+ RUN('request_budget.py')
+ P('Three numbers from this script carry through the series: <b>about 0.2 s</b> to the first token, <b>about 7 ms</b> per output token (143 tokens a second for one user), and <b>about 28 requests in flight</b> at Corvane\'s peak.'))

sec('physics', 'Where the two formulas come from',
UL('<b>Prefill is limited by arithmetic.</b> A forward pass costs about 2 floating-point operations per parameter per token (one multiply and one add). 2 × 8.2 billion × 6,000 tokens is about 98 trillion operations; an H100 does about 989 trillion a second at peak, so a fifth of a second at half efficiency.',
   '<b>Decode is limited by memory.</b> Each new token needs every weight read from GPU memory once: 16.4 GB in 16-bit format. At 3.35 TB/s that takes 4.9 ms even at full speed; real kernels reach a fraction, so we assume 70%.',
   '<b>Both are simplifications.</b> They leave out attention\'s own arithmetic, the KV cache reads (added in Part 2 and Part 4), and the time spent between kernels. Parts 5 to 8 replace them with published measurements where we can find them.')
+ YT('Why can the GPU process 6,000 prompt tokens in one pass, but not 500 output tokens?', ['Every prompt token is known in advance, so they can all be computed together. Each output token depends on the one before it, so they must be produced one at a time.']))

sec('load', 'How much traffic Corvane expects',
P('Dev\'s load estimate, all assumed 🔶: about 2 million requests a month across the four teams, used in a 10-hour working day on 22 days, with a month-end peak three times the average. '
  'That gives about 7.6 requests a second at peak. <b>Little\'s law</b> (requests in flight = arrival rate × time each one takes) turns that into about 28 requests being served at the same moment <i>if each ran at single-user speed</i>; Part 6 shows that batching slows each one down, so the real number is higher. It is the number that decides how much GPU memory Corvane needs (Part 4).')
+ TBL(['Measure', 'What it means', 'Corvane\'s target 🔶'], [
    ['Time to first token (TTFT)', 'From sending the request to the first word appearing', 'under 1 s at p95'],
    ['Time per output token (TPOT)', 'Gap between words while streaming', 'under 33 ms (30+ tokens/s per user)'],
    ['Throughput', 'Tokens per second across all users on a GPU', 'as high as the two targets above allow'],
    ['Goodput', 'Requests per second that meet both targets', 'enough for the peak of ~7.6/s'],
    ['Cost per million tokens', 'GPU cost divided by tokens produced', 'below the gateway price they pay today']]))

sec('score', 'The scoreboard',
P('Every part ends by updating the same five numbers. After Part 0 they are only first-principles estimates for one request at a time:')
+ SCORE({'GPU': 'H100 (assumed)', 'Requests at once': '28 needed', 'First token': '~0.2 s ideal', 'Tokens/s per user': '~143 ideal'}, 'No cost yet: one request at a time would leave the GPU almost idle. Part 3 shows why, and Part 4 how many requests fit together.')
+ REAL('one request against vLLM', '''pip install vllm
vllm serve Qwen/Qwen3-8B --max-model-len 8192
# in another terminal
curl http://localhost:8000/v1/chat/completions -H "Content-Type: application/json" -d '{
  "model": "Qwen/Qwen3-8B",
  "messages": [{"role": "user", "content": "Summarise this risk in five lines: ..."}],
  "max_tokens": 500, "stream": true}' ''', 'how long the first chunk takes compared with the gap between later chunks. That ratio is the prefill/decode split above.'))

sec('map', 'The road ahead',
TBL(['Parts', 'Question Dev has to answer'], [
    ['1–4', 'How big is the model, why is it slow, and how many requests fit on one GPU? (the physics)'],
    ['5–8', 'Which engine, how does it schedule work, and how do we make it cheaper? (one GPU, done well)'],
    ['9–10', 'What changes with a bigger model and many GPUs? (scale)'],
    ['11–12', 'Can we run it safely, and should we host at all or buy? (the decision)']]))

sec('sources', 'Sources',
UL('Model: ' + A(QWEN, 'Qwen3-8B model card and config.json') + ' (parameter count, layers, context, licence).',
   GPU_SRC,
   'The "2 FLOPs per parameter per token" rule: ' + A('https://arxiv.org/abs/2001.08361', 'Kaplan et al., 2020') + ' (forward pass ≈ 2N).',
   'Request format: ' + A('https://docs.vllm.ai/en/latest/serving/openai_compatible_server.html', 'vLLM OpenAI-compatible server') + '.',
   'Script: <code>data/code/srv-00-one-request/request_budget.py</code> (calculated, assumed inputs marked).'))
