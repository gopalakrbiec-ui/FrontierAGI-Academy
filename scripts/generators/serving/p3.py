HERO = ('A GPU has two speed limits: how fast it can do arithmetic and how fast it can read memory. '
        'The roofline model shows which one a job hits. Dev uses it to find the most important fact in serving: for decoding, the GPU is almost idle unless many requests share each pass.')

sec('two', 'Two limits, one ratio',
P('For any piece of work, count the arithmetic it needs (FLOPs) and the bytes it must read. Their ratio is its <b>arithmetic intensity</b>, in FLOPs per byte. '
  'A GPU has its own ratio, peak FLOP/s divided by bandwidth in bytes/s, called the <b>ridge point</b>. Work with intensity below the ridge waits on memory; above it, on arithmetic. This is the roofline model (' + A('https://dl.acm.org/doi/10.1145/1498765.1498785', 'Williams, Waterman and Patterson, 2009') + ').')
+ UL('<b>Decode, one request:</b> ~2 FLOPs per parameter, ~2 bytes per parameter read → intensity ≈ 1.',
     '<b>Decode, batch of b requests:</b> the same weights are read once and used b times → intensity ≈ b.',
     '<b>Prefill of 6,000 tokens:</b> weights read once, used 6,000 times → intensity ≈ 6,000.')
+ PROG)

ROOF = r'''<div class="calc" id="rf"><h4>📈 Roofline explorer</h4>
<label>GPU<select id="rfg"></select></label><label>Batch size (decode) <input type="range" id="rfb" min="0" max="12" step="0.25" value="0"><span id="rfbv"></span></label>
<svg id="rfs" viewBox="0 0 560 260" style="width:100%;max-width:640px;display:block;background:#fff;border:1px solid #e2e8f0;border-radius:8px" role="img" aria-label="Roofline chart"></svg>
<div class="calc-out" id="rfo"></div><small>Log scales. Decode intensity ≈ batch size (16-bit weights; KV cache reads ignored until Part 4). Prefill dot: 6,000-token prompt.</small></div>
<script>(function(){''' + GPUS_JS + r'''
var sel=document.getElementById('rfg');GPUS.forEach(function(g,i){sel.add(new Option(g[0],i));});sel.value=3;
var X0=0,X1=4,Y0=11,Y1=15.2,L=50,Rr=545,T=12,B=225;function x(v){return L+(Math.log10(v)-X0)/(X1-X0)*(Rr-L);}function y(v){return B-(Math.log10(v)-Y0)/(Y1-Y0)*(B-T);}
function u(){var g=GPUS[+sel.value],pk=g[3]*1e12,bw=g[2]*1e9,ridge=pk/bw,b=Math.round(Math.pow(2,+document.getElementById('rfb').value));document.getElementById('rfbv').textContent=' '+b;
var s='';[1,10,100,1000,10000].forEach(function(v){s+='<line x1="'+x(v)+'" y1="'+T+'" x2="'+x(v)+'" y2="'+B+'" stroke="#f1f5f9"/><text x="'+x(v)+'" y="'+(B+14)+'" font-size="10" text-anchor="middle" fill="#64748b">'+v+'</text>';});
[1e11,1e12,1e13,1e14,1e15].forEach(function(v){s+='<text x="'+(L-4)+'" y="'+(y(v)+3)+'" font-size="10" text-anchor="end" fill="#64748b">'+(v/1e12>=1?v/1e12+'T':v/1e9+'G')+'</text>';});
s+='<polyline fill="none" stroke="#4f46e5" stroke-width="3" points="'+x(1)+','+y(bw)+' '+x(ridge)+','+y(pk)+' '+x(10000)+','+y(pk)+'"/>';
s+='<text x="'+(x(ridge)+4)+'" y="'+(y(pk)-5)+'" font-size="10" fill="#4f46e5">ridge ≈ '+Math.round(ridge)+' FLOP/byte</text>';
var ai=b,perf=Math.min(pk,bw*ai);s+='<circle cx="'+x(ai)+'" cy="'+y(perf)+'" r="7" fill="#f59e0b" stroke="#fff" stroke-width="2"/><text x="'+(x(ai)+9)+'" y="'+(y(perf)+14)+'" font-size="11" fill="#b45309">decode, batch '+b+'</text>';
s+='<circle cx="'+x(6000)+'" cy="'+y(pk)+'" r="6" fill="#16a34a"/><text x="'+(x(6000)-6)+'" y="'+(y(pk)+18)+'" font-size="11" text-anchor="end" fill="#15803d">prefill</text>';
s+='<text x="'+((L+Rr)/2)+'" y="'+(B+28)+'" font-size="10" text-anchor="middle" fill="#334155">arithmetic intensity (FLOP per byte)</text><text x="12" y="'+((T+B)/2)+'" font-size="10" fill="#334155" transform="rotate(-90 12 '+((T+B)/2)+')" text-anchor="middle">FLOP/s</text>';
document.getElementById('rfs').innerHTML=s;var P=8190735360,t=Math.max(2*P*b/pk,2*P/bw);
document.getElementById('rfo').innerHTML='<div><span>Limited by</span><b>'+(ai<ridge?'memory':'compute')+'</b></div><div><span>Compute in use</span><b>'+Math.min(100,ai/ridge*100).toFixed(1)+'%</b></div><div><span>Tokens/s, all users</span><b>'+Math.round(b/t).toLocaleString()+'</b></div><div><span>Tokens/s per user</span><b>'+Math.round(1/t)+'</b></div>';}
sel.addEventListener('change',u);document.getElementById('rfb').addEventListener('input',u);u();})();</script>'''

sec('roofline', 'The roofline, interactive',
PREDICT('idle', 'An H100 decoding for one user: what share of its arithmetic capacity is in use?', ['Under 1%', 'About 10%', 'About 50%'], 0,
        '<b>Under 1%</b>: intensity 1 against a ridge of about 295 means roughly 0.3%. The rest of the time the arithmetic units wait for memory.')
+ ROOF
+ P('Slide the batch size up. Until the dot reaches the ridge, <b>each extra request rides along almost for free</b>: the weights are read once per pass whatever the batch, so total tokens per second grows in step with the batch while each user\'s speed stays the same. '
    'Past the ridge, the GPU runs out of arithmetic and every user slows down.'))

sec('numbers', 'The same thing in numbers',
RUN('roofline.py')
+ P('Three conclusions Dev takes away:')
+ UL('<b>Batching is the whole game.</b> At batch 128 an H100 produces, on paper, 128× the tokens of batch 1 for the same GPU-hour. Cost per token falls by the same factor.',
     '<b>Prefill and decode want different things.</b> Prefill is already compute-bound at batch 1; decode needs a big batch to use the GPU. Mixing them in one batch is the scheduler\'s problem (Part 6), and splitting them across machines is Part 10\'s.',
     '<b>These numbers are too good.</b> 26,000 tokens a second at batch 128 assumes every request\'s KV cache is free to read and fits in memory. It is not, and it does not. Part 4 fixes that.')
+ YT('A cheaper GPU has half the H100\'s bandwidth and a third of its compute. For one user, how much slower does it decode?', ['About 2× slower: single-user decode is memory-bound, so only bandwidth matters. The compute deficit would only show up at large batches.']))

sec('choose', 'What this means for choosing a GPU',
TBL(['GPU', 'Memory', 'Bandwidth', 'BF16 dense', 'Ridge', 'Good at'], [
    ['RTX 4090', '24 GB', '1.0 TB/s', '165 T', '164', 'Development; one or two users of a small model'],
    ['L40S', '48 GB', '0.86 TB/s', '362 T', '419', 'Prefill-heavy or small-batch work; low bandwidth for its compute'],
    ['A100 80GB', '80 GB', '2.0 TB/s', '312 T', '153', 'Memory-heavy batching at a lower price'],
    ['H100 SXM', '80 GB', '3.35 TB/s', '989 T', '295', 'Large batches of long requests']])
+ P('<i>Our reading:</i> for decoding, compare GPUs by <b>bandwidth per dollar and memory per dollar</b>, not by headline TFLOPS. Corvane will price these in Part 11.')
+ SCORE({'GPU': 'H100 (assumed)', 'Requests at once': '28 needed', 'First token': '~0.2 s ideal', 'Tokens/s per user': '~200 until the ridge'}, 'Batching looks almost free. Part 4 checks whether 28 requests, each with its own KV cache, actually fit.'))

sec('sources', 'Sources',
UL('Roofline model: ' + A('https://dl.acm.org/doi/10.1145/1498765.1498785', 'Williams, Waterman and Patterson, "Roofline", Communications of the ACM, 2009') + '.',
   'Decode as a memory-bound workload and the case for batching: ' + A('https://arxiv.org/abs/2309.06180', 'Kwon et al., 2023') + '.',
   GPU_SRC, 'Script: <code>data/code/srv-03-gpu-roofline/roofline.py</code> (ideal bounds; KV reads ignored here on purpose).'))
