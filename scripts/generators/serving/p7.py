HERO = ('Two ideas from operating systems and caches make the KV cache go further. Paging stops memory being reserved for answers that never get that long; '
        'prefix caching stops the GPU recomputing the same instructions for every request. Dev counts what each is worth for Corvane, and where the gain is smaller than it sounds.')

sec('paging', 'Paging: memory on demand',
P('A request\'s final length is unknown when it starts. Early serving systems reserved one contiguous slab of KV cache for the <b>maximum</b> possible length. Most answers end far sooner, so most of the slab sat empty. '
  'PagedAttention splits the cache into small fixed-size blocks, like pages in an operating system, and gives a request a new block only when it needs one; a block table maps each request\'s tokens to wherever its blocks live (' + A('https://arxiv.org/abs/2309.06180', 'Kwon et al., 2023') + ').')
+ FACT('What the vLLM authors measured.', 'Existing systems used only 20.4% to 38.2% of KV cache memory to store real tokens, and vLLM\'s throughput was 2–4× higher than FasterTransformer and Orca at the same latency, more so with longer sequences and larger models (authors\' results, from the paper).')
+ PROG)

BLK = r'''<div class="calc" id="pg"><h4>🧱 Block allocator</h4>
<label>Mode<select id="pgm"><option value="r">reserve maximum (16,384 tokens)</option><option value="p">paged (16-token blocks)</option></select></label>
<button type="button" id="pga" style="align-self:end;border:1px solid #cbd5e1;background:#fff;border-radius:8px;padding:6px 14px;font:700 .9rem system-ui;cursor:pointer">+ Add a request</button>
<button type="button" id="pgr" style="align-self:end;border:1px solid #cbd5e1;background:#fff;border-radius:8px;padding:6px 14px;font:700 .9rem system-ui;cursor:pointer">Reset</button>
<div class="blk" id="pgg"></div><div class="calc-out" id="pgo"></div>
<small>Each square ≈ 1/256 of an H100's 53.6 GB KV budget (about 1,420 tokens), so paged waste rounds to zero here; real 16-token blocks waste at most 15 tokens per request. Request lengths are drawn around the drafter's 6,500 tokens. Colour = used, pale = reserved but empty.</small></div>
<script>(function(){var N=256,TOK=1420,MAX=16384,cells=[],reqs=0,used=0,res=0,full=false,C=['#4f46e5','#0891b2','#16a34a','#d97706','#dc2626','#7c3aed','#0d9488','#be123c'];
var g=document.getElementById('pgg');for(var i=0;i<N;i++){var e=document.createElement('i');g.appendChild(e);cells.push(e);}
function rnd(){var u=0;for(var i=0;i<6;i++)u+=Math.random();return Math.max(800,Math.round(6500+(u-3)*1600));}
function out(){document.getElementById('pgo').innerHTML='<div><span>Requests placed</span><b>'+reqs+'</b></div><div><span>Memory holding real tokens</span><b>'+(res?Math.round(used/res*100):0)+'%</b></div><div><span>Squares left</span><b>'+(N-res)+'</b></div>';}
function reset(){cells.forEach(function(c){c.style.background='';c.style.opacity='';});reqs=0;used=0;res=0;full=false;out();}
document.getElementById('pga').addEventListener('click',function(){var len=rnd(),p=document.getElementById('pgm').value=='p',take=Math.ceil((p?len:MAX)/TOK),real=Math.ceil(len/TOK);
if(res+take>N){full=true;out();return;}
var col=C[reqs%C.length];for(var k=0;k<take;k++){var c=cells[res+k];c.style.background=col;c.style.opacity=k<real?1:0.22;}res+=take;used+=real;reqs++;out();});
document.getElementById('pgr').addEventListener('click',reset);document.getElementById('pgm').addEventListener('change',reset);out();})();</script>'''

sec('try', 'Try it',
PREDICT('fit', 'On Corvane\'s H100, reserving 16,384 tokens per request versus paging: roughly how many more requests fit with paging?', ['About 10% more', 'About 2.5× more', 'About 10× more'], 1,
        '<b>About 2.5×</b>: 22 requests with reservations against 56 with paging, because drafter requests average about 6,500 tokens out of a possible 16,384.')
+ BLK
+ RUN('paged_prefix.py')
+ P('An honest note on the scoreboard: Part 4\'s "55 requests fit" already <b>assumed</b> memory was used exactly, which is what paging delivers. So paging does not raise Part 4\'s number; it is the reason Part 4\'s number is achievable at all. Without it, Corvane would be at 22.'))

sec('prefix', 'Prefix caching: do not read the same instructions twice',
P('Every drafter request starts with the same 1,500 tokens of instructions. If the engine keeps the KV cache for that prefix, later requests skip recomputing it. vLLM lists automatic prefix caching among its features; SGLang\'s RadixAttention keeps prefixes in a tree so that any shared start can be reused, and its authors report up to 6.4× higher throughput across their agent, few-shot, RAG and chat benchmarks (' + A('https://arxiv.org/abs/2312.07104', 'Zheng et al., 2024') + ', authors\' result).')
+ UL('<b>For the drafter the gain is modest.</b> 1,500 of 6,000 prompt tokens are shared, so even a 90% hit rate cuts first-token compute from ~199 ms to ~154 ms (script above).',
     '<b>For multi-turn chat it is large.</b> Each turn of the staff assistant re-sends the whole conversation. Six 2,500-token turns mean 52,500 prefill tokens without caching and 15,000 with it: 3.5× less work.',
     '<b>Order the prompt for it.</b> The cache only matches from the first token. Put fixed instructions and tool definitions first and the submission\'s variable fields last; a timestamp at the top of the prompt defeats it entirely.')
+ HYP('prompt order', 'Rewrite all four teams\' prompts so fixed text comes first and per-request data last.', 'It is free, and it is the precondition for any prefix-cache gain.',
      'Leave prompts as they are and accept a lower hit rate.', 'A team whose prompts share almost nothing (then caching does not matter for it).')
+ YT('Why does a timestamp at the very start of a prompt break prefix caching?', ['The cache matches the prompt from its first token. If the first tokens differ on every request, no prefix is ever shared, however much of the rest is identical.']))

sec('score', 'The scoreboard',
SCORE({'GPU': '1 × H100 (assumed)', 'Requests at once': '56 with paging (22 without)', 'First token': '~0.15–0.2 s compute (prefix cache)', 'Tokens/s per user': 'as Part 6', '$ per M tokens': 'lower for chat; small change for drafter'},
      'Paging makes Part 4\'s memory figure real; prefix caching mainly helps the staff assistant. Neither changes the decode cost per token. Part 8 does.')
+ REAL('check the prefix cache is working', '''vllm serve Qwen/Qwen3-8B --enable-prefix-caching
# send the same long instructions with different submissions, then read the metrics endpoint:
curl -s localhost:8000/metrics | grep -i prefix''', 'a prefix-cache hit rate that rises after the first few requests. If it stays near zero, look for something that changes at the start of each prompt.'))

sec('sources', 'Sources',
UL('Paging: ' + A('https://arxiv.org/abs/2309.06180', 'PagedAttention (Kwon et al., 2023)') + '. Prefix trees: ' + A('https://arxiv.org/abs/2312.07104', 'SGLang and RadixAttention (Zheng et al.)') + '.',
   'Engine features: ' + A('https://github.com/vllm-project/vllm', 'vLLM README') + ' (PagedAttention, prefix caching).',
   'Script: <code>data/code/srv-07-paged-prefix/paged_prefix.py</code> (calculated; request shapes assumed).'))
