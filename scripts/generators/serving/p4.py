HERO = ('Every request keeps a cache of keys and values for each token it has seen, and that cache lives in GPU memory for as long as the request runs. '
        'Dev sizes it for Corvane\'s drafter, finds out how many requests really fit on each GPU, and puts the first cost-per-token figure on the scoreboard.')

sec('what', 'What the KV cache is',
P('At every layer, attention compares the newest token with all earlier tokens using their <b>keys</b> and <b>values</b>. Recomputing those for the whole history on every pass would be ruinously slow, so the engine stores them: that store is the KV cache. '
  'Its size per token comes straight from config.json:')
+ FACT('KV cache per token', '2 (keys and values) × 36 layers × 8 KV heads × 128 numbers per head × 2 bytes = <b>147,456 bytes ≈ 144 KiB</b>. A 6,500-token drafter request needs about <b>0.96 GB</b>; a request using the full 32,768-token context needs 4.8 GB.')
+ P('Grouped-query attention is why this is not four times worse: Qwen3-8B has 32 query heads but only 8 key/value heads (' + A('https://arxiv.org/abs/2305.13245', 'Ainslie et al., 2023') + '). With one KV head per query head, the same request would need 3.8 GB.')
+ PROG)

sec('fit', 'How many requests fit',
PREDICT('fit', 'On an H100 (80 GB), with vLLM\'s default of using 90% of memory, how many 6,500-token drafter requests can be in flight at once?', ['About 12', 'About 55', 'About 400'], 1,
        '<b>About 55</b>: 72 GB usable − 16.4 GB of weights − ~2 GB of working memory 🔶 leaves ~53.6 GB, and each request needs ~0.96 GB.')
+ RUN('kv_sizing.py')
+ P('Two things change from Part 3. First, the batch is capped by memory long before the roofline ridge: 55 requests, not 295. '
    'Second, every request\'s cache is <b>read on every pass</b>, so at a full batch the GPU reads 53 GB of cache on top of 16 GB of weights each step. Speed per user drops from ~200 to <b>~48 tokens/s</b> on an H100, still above Corvane\'s target of 30.')
+ P('The cheaper cards tell a sharper story. The RTX 4090 fits the weights but only <b>3</b> requests. The L40S fits 25 but, with its lower bandwidth, gives each user ~21 tokens/s, under the target.'))

KV = r'''<div class="calc" id="kv"><h4>🧮 GPU memory planner</h4>
<label>GPU<select id="kvg"></select></label>
<label>Tokens per request<input type="number" id="kvc" value="6500" step="500" min="500" max="131072"></label>
<label>Requests in flight<input type="number" id="kvn" value="28" min="1" max="2000"></label>
<label>Weights<select id="kvw"><option value="2">BF16</option><option value="1">FP8</option><option value="0.5625">INT4 (~4.5 bits)</option></select></label>
<label>KV cache<select id="kvk"><option value="2">BF16</option><option value="1">FP8</option></select></label>
<div class="mbar" id="kvbar"></div>
<div class="mleg"><span><s style="background:#4f46e5"></s>weights</span><span><s style="background:#f59e0b"></s>KV cache</span><span><s style="background:#94a3b8"></s>working memory (2 GB 🔶)</span><span><s style="background:#e2e8f0"></s>free</span><span><s style="background:#fecaca"></s>reserved (10%)</span></div>
<div class="calc-out" id="kvo"></div><small>Ideal: 100% of data-sheet bandwidth; each step reads all weights plus every request's full cache. Real engines are slower (Part 5).</small></div>
<script>(function(){''' + GPUS_JS + r'''
var sel=document.getElementById('kvg');GPUS.forEach(function(g,i){sel.add(new Option(g[0]+' ('+g[1]+' GB)',i));});sel.value=3;
function v(i){return +document.getElementById(i).value;}
function u(){var g=GPUS[+sel.value],mem=g[1]*1e9,W=8190735360*v('kvw'),kvt=2*36*8*128*v('kvk'),ctx=v('kvc'),n=v('kvn'),kv=kvt*ctx*n,ov=2e9,use=mem*0.9;
var free=use-W-ov-kv,ok=free>=0,maxn=Math.max(0,Math.floor((use-W-ov)/(kvt*ctx)));function pc(x){return Math.max(0,Math.min(100,x/mem*100));}
document.getElementById('kvbar').innerHTML='<i style="width:'+pc(W)+'%;background:#4f46e5"></i><i style="width:'+pc(Math.min(kv,use-W-ov))+'%;background:'+(ok?'#f59e0b':'#dc2626')+'"></i><i style="width:'+pc(ov)+'%;background:#94a3b8"></i><i style="width:'+pc(Math.max(0,free))+'%;background:#e2e8f0"></i><i style="width:10%;background:#fecaca"></i>';
var m=Math.min(n,maxn),st=(W+m*ctx*kvt)/(g[2]*1e9);
document.getElementById('kvo').innerHTML='<div><span>Fits?</span><b>'+(ok?'✅ yes':'❌ over by '+(-free/1e9).toFixed(1)+' GB')+'</b></div><div><span>Max requests at this length</span><b>'+maxn+'</b></div><div><span>KV cache needed</span><b>'+(kv/1e9).toFixed(1)+' GB</b></div><div><span>Tokens/s per user ('+m+' running)</span><b>'+(m?Math.round(1/st):0)+'</b></div><div><span>Tokens/s, all users</span><b>'+(m?Math.round(m/st).toLocaleString():0)+'</b></div>';}
['kvg','kvc','kvn','kvw','kvk'].forEach(function(i){document.getElementById(i).addEventListener('input',u);});u();})();</script>'''

sec('planner', 'Plan it yourself',
P('Try 28 requests (Corvane\'s peak at single-user speed) and then 80 (the same peak at full-batch speed) on each GPU. Then try the levers Parts 7 and 8 will examine properly: an 8-bit KV cache halves its size, 4-bit weights free about 12 GB, and shorter prompts help everything.')
+ KV
+ YT('The staff assistant sometimes pastes whole underwriting guidelines into the prompt: 30,000 tokens. How many such requests fit on an H100 with a BF16 cache?', ['About 12 (53.6 GB ÷ 4.4 GB each). Long contexts, not model size, are what run a server out of memory.']))

sec('waste', 'The catch: reserving memory you never use',
P('All of the above assumes each request uses exactly the memory it needs. Early serving systems did not work that way: they reserved a contiguous block for the <b>maximum</b> possible length of every request, because they could not know in advance how long an answer would run. '
  'The vLLM authors measured that existing systems wasted 60% to 80% of KV cache memory this way (' + A('https://arxiv.org/abs/2309.06180', 'Kwon et al., 2023') + '). '
  'Their fix, PagedAttention, stores the cache in small fixed-size blocks allocated as the request grows, like pages in an operating system. That is Part 7; for now it explains why the engine choice in Part 5 matters so much.'))

sec('score', 'The scoreboard',
SCORE({'GPU': 'H100 (assumed)', 'Requests at once': '55 fit', 'First token': '~0.2 s ideal + queue', 'Tokens/s per user': '~48 at full batch', '$ per M tokens': '~$0.26 ideal 🔶'},
      'About $0.26 per million output tokens if the H100 is kept fully busy at an assumed $2.50 an hour. <b>Correction (9 Dec 2026):</b> an earlier version said one H100 carries Corvane\'s whole peak. It does not: at a full batch each request runs at ~48 tokens/s, so a 500-token answer takes ~10 s and about 80 requests are in flight at peak, more than the 55 that fit. Part 6 simulates how much one GPU really carries.')
+ REAL('see the cache vLLM reserves', '''vllm serve Qwen/Qwen3-8B --max-model-len 8192 --gpu-memory-utilization 0.9
# the start-up log reports the KV cache size it allocated and the maximum concurrency
# for requests of --max-model-len tokens; compare it with the planner above''',
       'the log line giving KV cache memory and maximum concurrency; it should be close to the planner\'s figures for the same settings.'))

sec('next', 'What comes next',
P('Parts 0 to 4 have given Dev the physics: a request is mostly decode, decode is limited by memory, batching makes it cheap, and the KV cache limits the batch. '
  'Part 5 starts a real server, compares llama.cpp with vLLM, and finds out how far from these ideal numbers a real engine lands.'))

sec('sources', 'Sources',
UL('PagedAttention and the measured KV cache waste: ' + A('https://arxiv.org/abs/2309.06180', 'Kwon et al., 2023') + '. Grouped-query attention: ' + A('https://arxiv.org/abs/2305.13245', 'Ainslie et al., 2023') + '.',
   'vLLM memory setting (default 0.9): ' + A('https://docs.vllm.ai/en/latest/configuration/engine_args.html', 'vLLM engine arguments') + '.',
   'Model shape: ' + A(QWEN + '/blob/main/config.json', 'Qwen3-8B config.json') + '. ' + GPU_SRC,
   'Script: <code>data/code/srv-04-kv-cache/kv_sizing.py</code>. The $2.50/hour H100 price is an assumed example, not a quote.'))
