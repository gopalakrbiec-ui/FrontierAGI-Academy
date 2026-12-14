HERO = ('The cluster works in simulation. Before Corvane switches four teams onto it, Dev has to answer the questions a production service gets asked: what promises it makes, how anyone knows they are kept, what happens when it breaks, who can misuse it, '
        'and the one nobody likes asking after ten parts of work: would buying be cheaper?')

sec('slo', 'Service levels: the promises',
TBL(['Promise', 'Target 🔶', 'Measured from'], [
    ['Availability', '99.5% of business-hour minutes', 'Gateway health checks'],
    ['Time to first token', 'p95 < 1 s', 'Engine metrics, per team'],
    ['Gap between tokens', 'p95 < 33 ms', 'Engine metrics'],
    ['Quality', 'Golden set within 0.5 points of the approved model', 'Weekly golden-set run'],
    ['Capacity', 'No team throttled below its quota', 'Gateway quota logs']])
+ P('Each promise needs an <b>error budget</b>: 99.5% of business hours allows about 66 minutes a month of failure. Spending it on a planned upgrade is a decision; spending it by accident is an incident.')
+ PROG)

sec('dash', 'What to watch',
TBL(['Signal', 'Why', 'Alert when 🔶'], [
    ['Requests waiting in the queue', 'The first sign of too few replicas', '> 20 for 2 minutes'],
    ['KV cache use', 'Near 100% means requests are being paused or pre-empted', '> 95% for 5 minutes'],
    ['p95 first token and gap, per team', 'The promises themselves', 'Over target for 10 minutes'],
    ['Prefix-cache hit rate', 'A sudden drop usually means a prompt changed', 'Falls by half'],
    ['Errors and timeouts', 'Engine crashes, out-of-memory', 'Any burst'],
    ['Cost per million tokens, daily', 'The business case', 'Above plan for a week']])
+ P('vLLM and llama.cpp both expose Prometheus-style metrics endpoints (see their READMEs); the dashboards are built from those plus the gateway\'s logs.'))

sec('reliability', 'When things break',
UL('<b>A replica crashes:</b> the router stops sending to it; in-flight answers on it fail and are retried once by the gateway.',
   '<b>Every replica is busy:</b> overflow goes to a managed endpoint carrying the same model family, flagged in the logs so the team can see it.',
   '<b>A bad release:</b> model revision, engine version and settings are pinned together; rollback is redeploying the previous trio, tested monthly.',
   '<b>Quality drift:</b> nothing in the engine changes outputs silently, but a new engine version or format can. The weekly golden-set run catches it.')
+ PREDICT('fallback', 'The router sees every replica at full KV cache during the 07:30 ramp. What should happen to new drafter requests?', ['Reject them', 'Queue them a few seconds, then send overflow to the fallback endpoint', 'Add them to the batch anyway'], 1,
          '<b>Queue briefly, then overflow.</b> Adding them anyway forces the engine to pause or evict running requests, which hurts everyone; rejecting them breaks the drafter for something a short wait or the fallback can absorb.'))

sec('security', 'Security: what self-hosting does and does not fix',
TBL(['Risk', 'Control'], [
    ['Broker documents leaving Corvane', 'Solved by design: the model runs in Corvane\'s account; the fallback endpoint must meet the same data terms'],
    ['A tampered model download', 'Pinned revision hash, safetensors only, checksums stored in the deployment record'],
    ['One team reading another\'s data', 'No prompts logged by default; per-team keys; prefix cache shared only within a team 🔶'],
    ['Prompt injection in documents', 'Not an engine problem: handled in the application (the triage agent\'s guardrails in North Star Part 2b)'],
    ['Exposed engine port', 'Engines are reachable only through the gateway; no public endpoint']])
+ P('<i>Our reading:</i> self-hosting moves risks, it does not remove them. It fixes data residency and adds patching, model supply chain and on-call to Corvane\'s list.'))

sec('buy', 'Host or buy?',
RUN('host_or_buy.py')
+ P('Read the last column as a break-even price. If a hosted API offering a comparable model costs less per million tokens, weighted for Corvane\'s 94% input mix, than the set-up Corvane would really run, buying is cheaper on cost alone. '
    'Two things stand out. First, <b>people are about half the self-hosted bill</b>: half an engineer costs more than the GPUs. Second, Corvane\'s traffic is <b>read-heavy</b> (15 tokens in for each out), so an API\'s input price matters far more than its output price.')
+ HYP('host or buy', 'Self-host the 8B model for the four internal teams; keep a managed endpoint for overflow and for any model too big to run economically.', 'Data residency for broker documents was the original reason, and the break-even price is within reach of the FP8, autoscaled set-up.',
      'Buy entirely from a provider with in-region processing and no-training terms, and skip the cluster.', 'A provider meeting Corvane\'s data terms at a blended price clearly below the break-even, or traffic falling well short of the forecast.'))

DECK1 = DECK('dk-srv-11', 'Go-live: self-hosted model service', 'Dev Malhotra, platform lead', 'CIO, CFO and CISO', 'week 10', [
 {'t': 'What we built', 'k': 'bullets', 'c': ['Qwen3-8B in FP8 on 2–8 autoscaled H100s, one internal URL', 'Prefix- and load-aware routing; overflow to a managed endpoint', 'Pinned model, engine and settings; weekly golden-set run'], 'n': 'All performance figures so far are simulations; the pilot replaces them.', 'tag': 'scenario'},
 {'t': 'Promises', 'k': 'kpis', 'c': [('< 1 s', 'p95 first token'), ('< 33 ms', 'p95 gap between tokens'), ('99.5%', 'business-hour availability'), ('±0.5 pt', 'golden-set quality')], 'n': 'Error budget: ~66 minutes a month.', 'tag': '🔶 targets'},
 {'t': 'Cost', 'k': 'bars', 'c': [('8 GPUs always on', 2.20, 2.3, '$2.20 per M tokens'), ('Autoscaled BF16', 1.47, 2.3, '$1.47'), ('Autoscaled FP8', 1.20, 2.3, '$1.20')], 'n': 'Includes half an engineer and running costs; GPU price assumed $2.50/h.', 'tag': 'calculated'},
 {'t': 'Decision', 'k': 'bullets', 'c': ['<b>Go</b> for a 4-week pilot with the staff assistant, then the drafter', 'Exit to "buy" if a compliant provider beats the measured cost per token', 'CISO sign-off on the gateway and logging before the drafter moves'], 'n': 'Approved with the CISO condition.', 'tag': '🔶 hypothetical decision'}], color='#0e7490')

sec('golive', 'The go-live decision',
DECK1
+ SCORE({'GPU': '2–8 × H100, FP8, autoscaled', 'Requests at once': '~2 req/s per GPU planned (FP8)', 'First token': '< 1 s p95 target', 'Tokens/s per user': '30+ target', '$ per M tokens': '~$1.20 incl. people (calc.)'},
        'The cost figure now includes people and operations, which is why it is far above Part 4\'s $0.26 for an ideal, fully busy GPU. Part 12 puts the whole journey on one page.'))

sec('sources', 'Sources',
UL('Engine metrics: ' + A('https://github.com/vllm-project/vllm', 'vLLM README') + ', ' + A('https://github.com/ggml-org/llama.cpp/blob/master/tools/server/README.md', 'llama.cpp server README') + ' (monitoring endpoints).',
   'Application-level guardrails: ' + L('ns-insurance-build', 'North Star Part 2b') + '.',
   'Script: <code>data/code/srv-11-production/host_or_buy.py</code> (all prices and staffing assumed; no vendor prices quoted).'))
