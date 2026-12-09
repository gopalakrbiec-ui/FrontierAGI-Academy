HERO = ('Part 3 showed that batching is where serving gets cheap. Batching is also where it gets slow: requests arrive at random, with different lengths, and every new prompt competes with everyone already being answered. '
        'Dev simulates three ways of scheduling one GPU and finds out how much traffic it really carries.')

sec('three', 'Three ways to batch',
UL('<b>Static batching.</b> Collect a batch, run it until every request in it has finished, then start the next. Simple, but a short request waits for the longest one, and new arrivals wait for the whole batch.',
   '<b>Continuous batching</b> (iteration-level scheduling). After every step, finished requests leave and waiting ones join. First described for LLM serving in the Orca system (' + A('https://www.usenix.org/conference/osdi22/presentation/yu', 'Yu et al., OSDI 2022') + '), and now standard in vLLM and llama.cpp.',
   '<b>Chunked prefill.</b> A new 6,000-token prompt is split into chunks processed alongside other requests\' decode steps, instead of in one big step that freezes everyone (' + A('https://arxiv.org/abs/2308.16369', 'SARATHI, 2023') + '; ' + A('https://arxiv.org/abs/2403.02310', 'Sarathi-Serve, 2024') + ').')
+ PREDICT('stall', 'With continuous batching but no chunking, a new 6,000-token prompt joins a GPU that is streaming answers to 30 people. What do those 30 people see?', ['Nothing changes', 'Their words pause for about a fifth of a second', 'Their answers restart'], 1,
          'Their words <b>pause</b>: the step that processes the whole new prompt takes ~0.2 s of arithmetic (Part 0), and nobody gets a token until it ends. With many arrivals these pauses add up; chunking spreads them out.')
+ PROG)

STALL = r'''<div class="calc" id="st"><h4>⏸️ Stall calculator (H100, ideal costs)</h4>
<label>New prompt (tokens)<input type="number" id="stp" value="6000" step="500" min="100"></label>
<label>Chunk size (tokens per step)<select id="stc"><option value="0">no chunking</option><option value="2048">2,048</option><option value="1024">1,024</option><option value="512" selected>512</option><option value="256">256</option></select></label>
<label>Requests already streaming<input type="number" id="stn" value="30" min="0" max="55"></label>
<div class="calc-out" id="sto"></div><small>Step = read weights + every running request's 6,500-token cache at 70% of bandwidth, plus prefill arithmetic at 50% of peak (the model used in the simulation below).</small></div>
<script>(function(){var P=8190735360,W=P*2,KV=147456,BW=3.35e12*0.7,PK=989e12*0.5;
function u(){var p=+document.getElementById('stp').value,c=+document.getElementById('stc').value||p,n=+document.getElementById('stn').value;
var base=(W+n*6500*KV)/BW,step=base+2*P*Math.min(c,p)/PK,k=Math.ceil(p/c),ttft=k*step;
document.getElementById('sto').innerHTML='<div><span>Normal gap between words</span><b>'+(base*1000).toFixed(0)+' ms</b></div><div><span>Gap while the prompt is processed</span><b>'+(step*1000).toFixed(0)+' ms</b></div><div><span>Steps the stall lasts</span><b>'+k+'</b></div><div><span>Newcomer\'s first token after</span><b>'+(ttft*1000).toFixed(0)+' ms</b></div><div><span>Meets 33 ms gap target?</span><b>'+(step<0.033?'✅':'❌')+'</b></div>';}
['stp','stc','stn'].forEach(function(i){document.getElementById(i).addEventListener('input',u);});u();})();</script>'''

sec('stall', 'The trade-off, interactive',
P('Chunking trades a little first-token time for the newcomer against smoother streaming for everyone else. Try a 512-token chunk, then no chunking:')
+ STALL
+ P('<i>Our reading:</i> there is no free setting. Big chunks keep first tokens fast but make streams stutter; small chunks keep streams smooth but slow first tokens and spend more steps re-reading the weights. Engines expose this as a per-step token budget.'))

sec('sim', 'Simulating one GPU',
P('The script below runs 600 drafter-like requests through one simulated H100 under each policy, then raises the load until the targets fail. It is a <b>simulation with an idealised cost model</b>, not a measurement of any engine; its value is in the comparison, not the exact numbers.')
+ RUN('scheduler_sim.py')
+ UL('<b>Static batching</b> streams smoothly but makes people wait half a minute for their first word. It is not usable for interactive work.',
     '<b>Continuous batching</b> fixes the wait (p95 first token 0.55 s) but each new prompt freezes everyone: the worst gap is <b>834 ms</b>. The 95th percentile hides it; the 99th does not.',
     '<b>Chunked prefill</b> caps the worst gap (37 ms with 512-token chunks) at the cost of a slower first token. The total tokens per second are the same: scheduling moves the waiting around, it does not create capacity.')
+ FACT('The uncomfortable number.', 'Under this model one H100 meets both targets at about <b>1 drafter request a second</b>, and fails above roughly 1.5. Corvane\'s month-end peak is 7.6 a second. On these assumptions that is something like <b>six to eight GPUs</b>, not the one that Part 4\'s paper arithmetic suggested (see the correction in ' + L('srv-04-kv-cache', 'Part 4') + ').'))

sec('why', 'Why the paper estimate was so far off',
TBL(['Assumption in Parts 0–4', 'What the simulation adds'], [
    ['Each request runs at single-user speed', 'At a full batch, each user gets ~48 tokens/s, so a 500-token answer takes ~3× longer and more requests are in flight'],
    ['100% of data-sheet bandwidth', '70% assumed (still optimistic for many kernels)'],
    ['Prefill is separate and cheap', 'Every 6,000-token prompt costs ~0.2 s of the GPU\'s time, and Corvane sends 15 tokens in for every one out'],
    ['Requests arrive evenly', 'Random arrivals create queues; p95 is set by the bursts']])
+ P('The next two parts attack the capacity problem from both sides: <b>use memory better</b> (Part 7: paging and prefix caching) and <b>make each token cheaper</b> (Part 8: smaller numbers and speculative decoding). Parts 9–10 then spread the load over several GPUs.')
+ REAL('the knobs in vLLM', '''vllm serve Qwen/Qwen3-8B \\
  --max-num-seqs 64 \\               # upper bound on requests running at once
  --max-num-batched-tokens 2048 \\   # tokens per step: the chunked-prefill budget
  --enable-chunked-prefill''',
       'the p95 and p99 gap between streamed tokens as you lower the per-step token budget, and the first-token time as you raise it. Flag names change between versions; check <code>vllm serve --help</code>.'))

sec('score', 'The scoreboard',
SCORE({'GPU': '1 × H100 (assumed)', 'Requests at once': '55 fit', 'First token': '0.73 s p95 at 1 req/s (sim)', 'Tokens/s per user': '~36+ (28 ms gap p95, sim)', '$ per M tokens': 'higher than Part 4 (GPU part-idle)'},
      'Simulated capacity at target: ~1 drafter request a second per H100. Peak needs several GPUs on these assumptions. Parts 7 and 8 try to raise the per-GPU number first.')
+ YT('Why does chunked prefill not increase total tokens per second?', ['It does the same work in a different order. It spreads each prompt\'s arithmetic across several steps so no single step is long; the GPU still has to do all of it.']))

sec('sources', 'Sources',
UL('Iteration-level scheduling: ' + A('https://www.usenix.org/conference/osdi22/presentation/yu', 'Orca, OSDI 2022') + '. Chunked prefill: ' + A('https://arxiv.org/abs/2308.16369', 'SARATHI') + ' and ' + A('https://arxiv.org/abs/2403.02310', 'Sarathi-Serve') + '.',
   'Engine features: ' + A('https://github.com/vllm-project/vllm', 'vLLM README') + ' (continuous batching, chunked prefill).',
   'Script: <code>data/code/srv-06-batching/scheduler_sim.py</code> (simulation; cost model and traffic assumed).'))
