HERO = ('Twelve parts, one request, one model, one made-up insurer. This page puts the whole journey on one screen: how the scoreboard moved, every decision and what would reverse it, the design Corvane ended with, '
        'and ten questions to check what stuck.')

sec('journey', 'How the scoreboard moved',
TBL(['Part', 'What we learned', 'Scoreboard after it'], [
    [L('srv-00-one-request', '0 One request'), 'A request is mostly decode: ~95% of its time', '~0.2 s first token, ~143 tok/s, one user (ideal)'],
    [L('srv-01-model-files', '1 Model files'), 'Every memory number comes from config.json', 'Weights 16.4 GB'],
    [L('srv-02-decode-loop', '2 Decode loop'), 'Each token re-reads every weight: bandwidth sets speed', '500 tokens = 8.65 TB read'],
    [L('srv-03-gpu-roofline', '3 Roofline'), 'One user leaves a GPU <1% busy; batching is nearly free until the ridge', '~200 tok/s per user up to the ridge (ideal)'],
    [L('srv-04-kv-cache', '4 KV cache'), '144 KiB per token; memory caps the batch', '55 requests fit; $0.26/M ideal (with a later correction)'],
    [L('srv-05-first-server', '5 First server'), 'Test on your own mix: 15 tokens in per token out', 'vLLM chosen provisionally 🔶'],
    [L('srv-06-batching', '6 Batching'), 'Chunked prefill caps stalls; one H100 ≈ 1 drafter req/s at target', 'Peak needs ~6–8 GPUs (sim)'],
    [L('srv-07-paged-prefix', '7 Paging, prefixes'), 'Paging makes Part 4\'s figure real; prefixes help chat most', '56 vs 22 requests; chat prefill 3.5× less'],
    [L('srv-08-cheaper', '8 Cheaper'), 'An 8-bit KV cache buys more than 4-bit weights; speculation fades at big batches', '~2.3× tokens per GPU-hour with FP8 (calc.)'],
    [L('srv-09-many-gpus', '9 Many GPUs'), 'Tensor parallel needs fast links; MoE is cheap arithmetic, expensive memory', '32B on 2 H100s per replica to test'],
    [L('srv-10-cluster', '10 Cluster'), 'Route by prefix; autoscaling halves GPU-hours; start-up time is the risk', '~95 GPU-hours on a peak day vs 192'],
    [L('srv-11-production', '11 Production'), 'People are half the bill; host only if data terms or price demand it', '~$1.20 per M tokens all-in (calc.)']])
+ P('The arc: ideal numbers first, then each part replaced one optimistic assumption with a more realistic one, and the cost per token went <b>up</b> from $0.26 to about $1.20. That is the normal direction of travel, and the reason to do the arithmetic before buying GPUs.')
+ PREDICT('dir', 'Before reading the table again: from Part 4 to Part 11, did Corvane\'s cost per million tokens go up or down?', ['Down, as optimisations were added', 'Up, as assumptions got realistic', 'Stayed about the same'], 1,
          '<b>Up</b>, from ~$0.26 to ~$1.20. Optimisations (paging, FP8, autoscaling) pulled it down, but replacing the ideal, fully busy GPU with real capacity, idle hours and people pushed it up further.')
+ PROG)

ARCH = r'''<div class="calc"><h4>🏁 Corvane's final design</h4>
<div class="wr-scroll"><table class="as-cmp mini"><tr><th>Concern</th><th>Choice</th><th>Part</th></tr>
<tr><td>Model</td><td>Qwen3-8B, pinned revision; 32B under test</td><td>1, 9</td></tr>
<tr><td>Number formats</td><td>FP8 weights and FP8 KV cache, after the golden-set test</td><td>8</td></tr>
<tr><td>Engine</td><td>vLLM: paged KV cache, continuous batching, chunked prefill, prefix caching</td><td>5–7</td></tr>
<tr><td>Prompts</td><td>Fixed instructions first, request data last</td><td>7</td></tr>
<tr><td>Cluster</td><td>2–8 single-GPU replicas, prefix/load-aware router, scheduled + demand autoscaling</td><td>10</td></tr>
<tr><td>Safety net</td><td>Managed endpoint for overflow; rollback of model + engine + settings together</td><td>11</td></tr>
<tr><td>Promises</td><td>p95 first token &lt; 1 s, p95 gap &lt; 33 ms, 99.5% business hours</td><td>0, 11</td></tr>
<tr><td>Cost</td><td>~$1.20 per million tokens including people (calculated)</td><td>11</td></tr></table></div></div>'''

sec('design', 'The design on one page',
ARCH
+ P('Every 🔶 decision in the series, and what would reverse it:')
+ TBL(['Decision', 'Reverse if'], [
    ['vLLM for the shared service (Part 5)', 'Another engine meets the targets more cheaply on the recorded mix'],
    ['Chunked prefill with a small per-step budget (Part 6)', 'Users complain about first-token time more than stutter'],
    ['Fixed text first in every prompt (Part 7)', 'A team\'s prompts share nothing'],
    ['FP8 weights and cache (Part 8)', 'The golden set or blind review fails'],
    ['Speculative decoding only off-peak (Part 8)', 'An engine adapts it to load, measured on Corvane\'s mix'],
    ['Test 32B on 2 GPUs, not the 235B MoE (Part 9)', 'The 8B is good enough, or only the largest model is'],
    ['Simple cluster, no disaggregation yet (Part 10)', 'Growth to dozens of GPUs or prefill-heavy long contexts'],
    ['Self-host with a managed overflow (Part 11)', 'A compliant provider beats the measured cost per token']]))

sec('check', 'Ten questions',
YT('1. Why does output length matter more than prompt length for how long a request takes?', ['The prompt is read in one parallel pass; each output token needs its own pass. (Part 0)'])
+ YT('2. Where does the 147,456 bytes of KV cache per token for Qwen3-8B come from?', ['2 (K and V) × 36 layers × 8 KV heads × 128 × 2 bytes. (Parts 1 and 4)'])
+ YT('3. Why is a GPU decoding for one user almost idle?', ['Decode intensity is about 1 FLOP per byte against a ridge of ~295 on an H100: it waits on memory. (Part 3)'])
+ YT('4. What limits the batch size in practice?', ['KV cache memory, long before the roofline ridge. (Part 4)'])
+ YT('5. Why does a fair engine test replay recorded traffic?', ['Queueing, length mix and cache behaviour are where engines differ; one repeated prompt hides all three. (Part 5)'])
+ YT('6. What does chunked prefill trade?', ['A slightly slower first token for the newcomer against no long stalls for everyone else. (Part 6)'])
+ YT('7. Why can a timestamp at the start of a prompt cost money?', ['It defeats prefix caching, which matches from the first token. (Part 7)'])
+ YT('8. When does speculative decoding stop helping?', ['When batches are big enough that verification makes steps compute-bound, or when guesses are often wrong. (Part 8)'])
+ YT('9. Why does a 235B mixture-of-experts model need ~470 GB even though only 22B parameters work per token?', ['All experts must be resident, because any token may be routed to any of them. (Part 9)'])
+ YT('10. Why did the all-in cost per token end up about 5× Part 4\'s figure?', ['Realistic capacity per GPU, idle time across the day, and people and operations costs replaced the ideal, fully busy GPU. (Parts 6, 10, 11)']))

sec('next', 'Where to go from here',
UL('The engines in context: ' + L('ml-inference-engines', 'vLLM, SGLang, TensorRT-LLM and the inference engines') + '.',
   'Why memory bandwidth decides so much: ' + L('memory-wall-hbm', 'the memory wall') + '.',
   'The agent Corvane serves this model for: ' + L('ns-insurance', 'North Star Part 2') + ' and ' + L('ns-insurance-build', 'Part 2b') + '.',
   'Every script in the series: <code>data/code/srv-00-one-request/</code> to <code>srv-11-production/</code>, plain Python, no dependencies.'))
