HERO = ('Part 6 showed that Corvane\'s month-end peak needs several GPUs. Running several copies of a model raises problems a single server never had: which replica gets each request, whether to separate prompt reading from answer writing, '
        'and how many GPUs to keep switched on when the traffic swings through the day.')

LLMD = 'https://github.com/llm-d/llm-d'

sec('routing', 'Why ordinary load balancing fails',
P('A normal load balancer sends each request to the next server in turn, or to the least busy one. For model servers that throws away the most valuable thing each replica holds: the KV cache of conversations it has already seen (Part 7). '
  'The staff assistant\'s sixth turn re-sends five earlier turns; if it lands on a replica that never saw them, all of that is recomputed.')
+ PREDICT('rr', 'Eight replicas, 400 chat sessions of 6 turns each. With round-robin routing, roughly what share of turns finds its conversation already cached?', ['About 10%', 'About 50%', 'About 80%'], 0,
          '<b>About 10%</b> (9% in the simulation): a turn only hits if it happens to land where the previous turn went. Routing by session lifts it to about 66%, close to the 83% maximum.')
+ RUN('cluster_sim.py')
+ UL('<b>Session or prefix-aware routing</b> keeps conversations where their cache is. In this simulation it raises cache hits from about 9% to 66% with no worse balance.',
     '<b>Pure stickiness can overload a replica</b> when a few sessions are very busy, so real routers also weigh load. llm-d, a Kubernetes-based serving stack built on vLLM and SGLang, describes its router as "prefix-cache and load-aware" (' + A(LLMD, 'llm-d README') + ').')
+ PROG)

sec('split', 'Splitting prefill from decode',
P('Part 6 showed prefill and decode fighting over the same GPU. Two research systems put them on <b>different</b> GPUs and move the KV cache between them:')
+ UL(A('https://arxiv.org/abs/2401.09670', 'DistServe') + ' reports serving 7.4× more requests, or meeting 12.6× tighter latency targets, than the systems it compared against (authors\' results).',
     A('https://arxiv.org/abs/2311.18677', 'Splitwise') + ' reports 1.4× higher throughput at 20% lower cost, or 2.35× more throughput for the same cost and power (authors\' results), partly by running the decode phase on cheaper hardware.')
+ P('The price is moving each request\'s KV cache across the network after prefill: for a 6,000-token drafter prompt on Qwen3-8B that is about 0.9 GB (Part 4). <i>Our reading:</i> for Corvane\'s handful of GPUs, chunked prefill on every replica is simpler; disaggregation earns its complexity at larger scale and with fast interconnects, which is how llm-d positions it (for large models, "over fast accelerator interconnects").'))

sec('autoscale', 'Autoscaling: the start-up time is the problem',
P('Traffic at Corvane follows the working day. Keeping the peak number of GPUs on all day wastes most of them; scaling down saves money but a new replica takes minutes to start: pull the container, load 16 GB of weights, capture GPU graphs, warm the cache. The second half of the script simulates one month-end day:')
+ TBL(['Policy', 'GPU-hours that day', 'Shortfall (replica-minutes)'], [
    ['8 GPUs always on', '192', '0'],
    ['Autoscale, 1-minute start', '96', '8'],
    ['Autoscale, 10-minute start 🔶', '95', '80'],
    ['Autoscale, 30-minute start', '92', '235']])
+ P('Autoscaling halves the GPU-hours. The start-up time barely changes the cost but decides how much of the morning ramp is under-served. Three practical answers: start scaling before the known ramp (Corvane\'s day is predictable), keep weights on fast local disk or in host memory, and allow a small queue at the very start of the day.')
+ HYP('cluster', 'Two to eight replicas of the 8B model behind a prefix- and load-aware router; scheduled scale-up at 07:30, demand-based after; no prefill/decode split yet.', 'Corvane\'s day is predictable and small enough that the simpler design meets the targets on these simulations.',
      'Adopt a full stack such as llm-d from the start, or buy a managed endpoint and skip running a cluster at all.', 'Growth to dozens of GPUs, or long-context traffic where prefill dominates.'))

STACK = r'''<div class="calc"><h4>🌐 Corvane's serving cluster, as designed</h4>
<div class="wr-scroll"><table class="as-cmp mini"><tr><th>Layer</th><th>Component</th><th>Job</th></tr>
<tr><td>Entry</td><td>API gateway</td><td>Authentication, per-team quotas, one OpenAI-compatible URL</td></tr>
<tr><td>Routing</td><td>Prefix- and load-aware router</td><td>Keeps conversations on the replica holding their cache</td></tr>
<tr><td>Serving</td><td>2–8 vLLM replicas, 1 H100 each (8B, FP8)</td><td>Continuous batching, chunked prefill, prefix caching</td></tr>
<tr><td>Scaling</td><td>Scheduled + demand-based autoscaler</td><td>Pre-warms for 07:30, scales on queue length after</td></tr>
<tr><td>Storage</td><td>Weights on local NVMe, pinned revision</td><td>Faster start-up; reproducible model</td></tr>
<tr><td>Fallback</td><td>Managed endpoint for overflow</td><td>Absorbs bursts while replicas start (Part 11)</td></tr></table></div></div>'''

sec('design', 'The design',
STACK
+ REAL('the building blocks on Kubernetes', '''# one replica = one vLLM pod with one GPU
kubectl apply -f vllm-qwen3-8b-deployment.yaml   # image, model revision, --quantization fp8
kubectl apply -f router.yaml                      # prefix/load-aware router in front of the pods
kubectl apply -f autoscaler.yaml                  # scale on queue length; schedule a 07:30 minimum''',
       'how long a new pod takes from "scheduled" to "ready"; that number is the start-up time in the simulation.'))

sec('score', 'The scoreboard',
SCORE({'GPU': '2–8 × H100, autoscaled', 'Requests at once': '~1 req/s per GPU at target (sim)', 'First token': '< 1 s p95 (sim, after ramp)', 'Tokens/s per user': '~36+ (sim)', '$ per M tokens': 'Part 11'},
      'About 95 GPU-hours on a month-end day instead of 192. Part 11 adds people and operations, and asks whether Corvane should run this at all.')
+ YT('Why does autoscaling save money but hurt the morning ramp?', ['Replicas that are off cost nothing, but switching one on takes minutes. If demand rises faster than replicas start, requests queue until they are ready.']))

sec('sources', 'Sources',
UL('Prefill/decode disaggregation: ' + A('https://arxiv.org/abs/2401.09670', 'DistServe') + ', ' + A('https://arxiv.org/abs/2311.18677', 'Splitwise') + ' (results are the authors\').',
   'Cluster stack: ' + A(LLMD, 'llm-d README') + ' (CNCF sandbox project; routing, tiered KV cache, disaggregation, autoscaling).',
   'Script: <code>data/code/srv-10-cluster/cluster_sim.py</code> (simulation; sessions, cache size, demand curve and start-up times assumed).'))
