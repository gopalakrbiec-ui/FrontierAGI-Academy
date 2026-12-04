HERO = ('Every answer a language model gives is produced by one loop: read everything so far, pick the next token, add it, repeat. '
        'Dev counts what that loop reads from memory on each turn, and finds the number that sets Corvane\'s speed limit.')

sec('tokens', 'Text becomes tokens',
P('The model never sees letters. The tokenizer splits text into pieces from a fixed vocabulary of 151,936 tokens and hands the model their ID numbers. Common words are one token; rare words, numbers and names are split into several. '
  'Everything in serving is counted in tokens: context limits, KV cache memory, speed and price.')
+ P('Before tokenizing, the server applies the model\'s <b>chat template</b>: it wraps each message in special marker tokens that say who is speaking. If the template is wrong, the model still answers, just worse, which is a common silent bug when moving between engines.')
+ FACT('Corvane\'s drafter prompt.', 'Instructions, field list and extracted values come to about 6,000 tokens 🔶; the one-page summary is about 500. Those two numbers are used in every calculation in this series.')
+ PROG)

LOOP = r'''<div class="calc" id="lp"><h4>🔁 The decode loop, one pass per token</h4>
<label>GPU<select id="lpg"></select></label><button type="button" id="lpb" style="align-self:end;border:1px solid #cbd5e1;background:#fff;border-radius:8px;padding:6px 14px;font:700 .9rem system-ui;cursor:pointer">▶ Generate</button>
<div class="tokrow" id="lpt"><span class="p">[6,000 prompt tokens: one prefill pass]</span></div>
<div class="calc-out"><div><span>Passes so far</span><b id="lpn">0</b></div><div><span>Bytes read so far</span><b id="lpr">0 GB</b></div><div><span>Ideal time so far (100% bandwidth)</span><b id="lps">0 ms</b></div></div>
<small>Each pass reads all 16.4 GB of weights plus the KV cache (144 KiB per token so far). Animation slowed down about 60×.</small></div>
<script>(function(){''' + GPUS_JS + r'''
var W=8190735360*2,KV=147456,P=6000,words='The insured operates three warehouses in Ohio with sprinklers in two . Five-year losses show one water claim of $42k . Missing : updated schedule of values .'.split(' ');
var sel=document.getElementById('lpg');GPUS.forEach(function(g,i){sel.add(new Option(g[0]+' ('+g[2]+' GB/s)',i));});sel.value=3;
var tm=null,k=0,read=0;function reset(){clearInterval(tm);tm=null;k=0;read=0;document.getElementById('lpt').innerHTML='<span class="p">[6,000 prompt tokens: one prefill pass]</span>';show();}
function show(){var bw=GPUS[+sel.value][2]*1e9;document.getElementById('lpn').textContent=k;document.getElementById('lpr').textContent=(read/1e9).toFixed(1)+' GB';document.getElementById('lps').textContent=(read/bw*1000).toFixed(0)+' ms';}
document.getElementById('lpb').addEventListener('click',function(){if(tm){reset();return;}reset();this.textContent='■ Reset';var b=this;
tm=setInterval(function(){if(k>=words.length){clearInterval(tm);tm=null;b.textContent='▶ Generate';return;}read+=W+(P+k)*KV;var s=document.createElement('span');s.textContent=words[k];document.getElementById('lpt').appendChild(s);k++;show();},300);});
sel.addEventListener('change',show);show();})();</script>'''

sec('loop', 'The loop',
P('Prefill reads the whole prompt in one pass and produces the first token. After that, <b>each new token needs a full forward pass</b>, and each pass must stream every weight from GPU memory into the compute units, because the GPU\'s on-chip memory is far too small to keep 16.4 GB there. '
  'The model also keeps the keys and values it computed for every earlier token, the KV cache, so it does not recompute them; but it has to read them on every pass too.')
+ LOOP
+ PREDICT('slower-step', 'Which takes longer on an H100 for Corvane\'s drafter: the 6,000-token prefill, or writing the 500-token answer?', ['The prefill', 'About the same', 'Writing the answer'], 2,
          '<b>Writing the answer</b>, by more than 10×. Prefill is one pass of heavy arithmetic (~0.2 s); writing is 500 passes that each wait on memory (~2.6 s even at full bandwidth).')
+ RUN('decode_loop.py')
+ P('The script makes the speed limit concrete: generating 500 tokens means reading <b>8.65 terabytes</b> from memory, almost all of it the same weights again and again. '
    'This is why the GPU\'s <b>memory bandwidth</b>, not its headline compute figure, sets how fast one user sees words. An H100 beats an L40S here by about 4×, though its compute advantage is under 3×.'))

sec('metrics', 'Two speeds a user feels',
TBL(['Metric', 'Set by', 'For the drafter (H100, ideal)'], [
    ['Time to first token', 'Prefill (arithmetic) plus any queueing', '~0.2 s'],
    ['Time per output token', 'Decode (memory reads)', '~5 to 7 ms → 140 to 200 tokens/s'],
    ['Total time', 'Mostly output length', '~2.8 to 3.7 s for 500 tokens']])
+ P('Two practical levers follow directly. <b>Shorter outputs</b> are the cheapest speed-up there is: asking for a 300-token summary instead of 500 saves 40% of the decode time. '
    'And <b>sampling settings</b> (temperature 0.6, top-p 0.95, top-k 20 by default for this model) change which token is picked, not how long each pass takes; but they can change how long the answer runs, which matters more.')
+ YT('Corvane\'s staff assistant answers questions in about 150 tokens; the drafter writes 500. Which feels faster to the user, and why?', ['The assistant: the time per token is the same, but there are a third as many passes. Prompt length barely matters by comparison.']))

sec('score', 'The scoreboard',
SCORE({'GPU': 'H100 (assumed)', 'Requests at once': '28 needed', 'First token': '~0.2 s ideal', 'Tokens/s per user': '~143–194 ideal'}, 'Tokens per second per user now counts the KV reads too. Still one request at a time; Part 3 asks what happens when several share each pass.')
+ REAL('time the first token and the rest', '''curl -s -o /dev/null -w "first byte %{time_starttransfer}s, total %{time_total}s\\n" \\
  http://localhost:8000/v1/chat/completions -H "Content-Type: application/json" \\
  -d '{"model":"Qwen/Qwen3-8B","messages":[{"role":"user","content":"..."}],"max_tokens":500,"stream":true}' ''',
       'first byte ≈ time to first token; (total − first byte) ÷ tokens ≈ time per output token. Compare with the ideal numbers above.'))

sec('sources', 'Sources',
UL('Model and sampling defaults: ' + A(QWEN, 'Qwen3-8B model card') + ' and ' + A(QWEN + '/blob/main/generation_config.json', 'generation_config.json') + '.',
   'KV cache and why decode is memory-bound: ' + A('https://arxiv.org/abs/2309.06180', 'Kwon et al., 2023 (PagedAttention / vLLM)') + '.',
   'Chat templates: ' + A('https://huggingface.co/docs/transformers/chat_templating', 'Hugging Face documentation') + '.',
   GPU_SRC, 'Script: <code>data/code/srv-02-decode-loop/decode_loop.py</code> (ideal bounds at 100% bandwidth).'))
