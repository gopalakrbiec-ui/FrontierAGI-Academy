HERO = ('Corvane\'s CFO wants the GPU bill halved. Two families of techniques promise it: store the numbers in fewer bits, and let a small model guess several tokens that the big model checks at once. '
        'Dev works out what each can save, when each stops helping, and why neither ships before it passes Corvane\'s own quality test.')

sec('bits', 'Fewer bits per number',
P('Weights and the KV cache are stored as 16-bit numbers by default. Storing them in 8 or 4 bits shrinks memory and, because decoding is limited by memory reads (Part 2), speeds each step up roughly in proportion.')
+ UL('<b>FP8</b>: an 8-bit floating-point format with two encodings, E4M3 and E5M2; its authors report matching 16-bit result quality across the models they tested (' + A('https://arxiv.org/abs/2209.05433', 'Micikevicius et al., 2022') + '). Recent data-centre GPUs, including the H100, compute in it directly.',
     '<b>4-bit weights</b>: GPTQ quantises weights to 3 or 4 bits in one pass "with negligible accuracy degradation" by its authors\' measures (' + A('https://arxiv.org/abs/2210.17323', 'Frantar et al.') + '); AWQ protects the ~1% of weights that matter most, found from activations (' + A('https://arxiv.org/abs/2306.00978', 'Lin et al.') + ').',
     '<b>KV cache in FP8</b> halves the cache, which is what limited the batch in Part 4.')
+ PREDICT('kv8', 'Which change lets the most drafter requests run at once on an H100: 4-bit weights, or an 8-bit KV cache?', ['4-bit weights', 'The 8-bit KV cache', 'About the same'], 1,
          'The <b>8-bit KV cache</b>: 111 requests against 68. The weights are only 16 GB; the cache for 55 requests is 53 GB, so halving the cache frees far more room.')
+ RUN('cheaper.py')
+ P('Read part 1 of the output carefully. Per-user speed stays at ~48 tokens/s in every row, because the engine fills the freed memory with more requests, which is where the saving shows up: total tokens per second rises from ~2,700 to ~6,200 with FP8 weights and cache. That is <b>about 2.3× the tokens from the same GPU-hour</b>, on paper.')
+ PROG)

sec('quality', 'The part the numbers leave out: quality',
P('Every published "negligible loss" was measured on the authors\' benchmarks, not on Corvane\'s submissions. Dev\'s rule is that no format change ships until it passes the same golden set the triage agent already uses (' + L('ns-insurance-build', 'North Star Part 2b') + '):')
+ TBL(['Test', 'Pass mark 🔶'], [
    ['Key-field accuracy on 600 golden submissions', 'No more than 0.5 points below the BF16 model'],
    ['Underwriters grade 100 summaries side by side (blind)', 'Preferred or tied in ≥ 90% against BF16'],
    ['Long-context spot check (30,000-token guideline prompts)', 'No new factual errors'],
    ['Structured output (JSON) validity', '100%, as today']])
+ HYP('formats', 'FP8 weights and FP8 KV cache, subject to the golden-set test; no 4-bit in production yet.', 'FP8 gives most of the memory gain, is computed natively on the H100 and has the strongest published quality record of the options.',
      'Go straight to 4-bit weights to fit on cheaper GPUs.', 'A 4-bit model passing the same test, or a move to GPUs without FP8 support.'))

SPEC = r'''<div class="calc" id="sp"><h4>🎲 When does speculative decoding pay?</h4>
<label>Acceptance rate α<input type="range" id="spa" min="0.3" max="0.95" step="0.05" value="0.8"><span id="spav"></span></label>
<label>Draft length γ<input type="number" id="spg" value="4" min="1" max="10"></label>
<label>Draft cost c (vs big model)<input type="number" id="spc" value="0.05" step="0.01" min="0"></label>
<label>Batch size<input type="range" id="spb" min="1" max="256" step="1" value="8"><span id="spbv"></span></label>
<div class="calc-out" id="spo"></div><small>Expected tokens per check = (1−α^(γ+1))/(1−α) (Leviathan et al.). The check costs γ+1 tokens of arithmetic per request; once batch × (γ+1) passes the H100 ridge (~295), the step becomes compute-bound and longer. Simplified model, weights only.</small></div>
<script>(function(){var R=295;function v(i){return +document.getElementById(i).value;}
function u(){var a=v('spa'),g=v('spg'),c=v('spc'),b=v('spb');document.getElementById('spav').textContent=' '+a.toFixed(2);document.getElementById('spbv').textContent=' '+b;
var e=(1-Math.pow(a,g+1))/(1-a),base=Math.max(1,b/R),spec=(g*c+1)*Math.max(1,b*(g+1)/R),s=e*base/spec;
document.getElementById('spo').innerHTML='<div><span>Tokens per check</span><b>'+e.toFixed(2)+'</b></div><div><span>Step cost vs normal</span><b>'+(spec/base).toFixed(2)+'×</b></div><div><span>Speed-up per user</span><b>'+(s>=1?'✅ ':'❌ ')+s.toFixed(2)+'×</b></div>';}
['spa','spg','spc','spb'].forEach(function(i){document.getElementById(i).addEventListener('input',u);});u();})();</script>'''

sec('spec', 'Guessing ahead: speculative decoding',
P('A small, cheap "draft" model proposes several tokens; the big model checks them all in one pass and keeps the ones it agrees with. Because the check uses a sampling rule that keeps the big model\'s output distribution unchanged, the answers are the same as without it, just faster when the draft guesses well (' + A('https://arxiv.org/abs/2211.17192', 'Leviathan et al., 2023') + ': 2–3× on T5-XXL, authors\' result). '
  'EAGLE drafts from the big model\'s own internal features instead of a separate model and reports 2.7–3.5× lower latency on a 70B chat model (' + A('https://arxiv.org/abs/2401.15077', 'Li et al., 2024') + ', authors\' result). vLLM lists n-gram, suffix, EAGLE and other methods.')
+ SPEC
+ UL('<b>It pays when the GPU has spare arithmetic</b>: small batches, memory-bound decoding. Move the batch slider up and watch the gain vanish once the checks push the step past the ridge (about 49–74 requests for γ = 3–5, from the script).',
     '<b>It pays when guesses are good</b>: predictable text (forms, code, repeated phrasing) accepts more drafts than open-ended prose.',
     '<b>It costs memory and complexity</b>: a draft model or extra heads, and one more thing to test.')
+ HYP('speculative decoding', 'Use it only for the staff assistant at quiet hours (small batches); not for the drafter at month-end peak.', 'At peak the GPU runs large batches, where verification arithmetic eats the gain; off-peak it is latency, not throughput, that users feel.',
      'Turn it on everywhere and let the engine decide per batch.', 'An engine that adapts draft length to load, measured on Corvane\'s mix.'))

DECK1 = DECK('dk-srv-8', 'Halving the cost per token: proposal', 'Dev Malhotra, platform lead', 'Henrik Dahl, CFO', 'week 6', [
 {'t': 'Where the cost is', 'k': 'bullets', 'c': ['Each GPU carries ~1 drafter request/s at target (Part 6 simulation)', 'Memory for the KV cache limits how many requests share a GPU', 'So: shrink the cache, fit more per GPU'], 'n': 'Ideal-model numbers; real numbers come from the engine test.'},
 {'t': 'What FP8 buys (calculated)', 'k': 'bars', 'c': [('BF16 weights + cache', 2667, 6600, '2,667 tok/s · 55 requests'), ('FP8 weights + cache', 6167, 6600, '6,167 tok/s · 128 requests')], 'n': 'Same per-user speed, 2.3× the total on paper.', 'tag': 'calculated, not measured'},
 {'t': 'Conditions', 'k': 'bullets', 'c': ['Pass the 600-submission golden set and a blind underwriter review', 'Speculative decoding only off-peak, for the assistant', 'Re-measure cost per million tokens on the real engine'], 'n': 'Henrik asked for the measured figure before the budget is cut.'},
 {'t': 'Decision', 'k': 'quote', 'c': ('Run the quality test. If FP8 passes, plan capacity on the FP8 numbers; if not, we pay for BF16.', 'Henrik Dahl, CFO (made up)'), 'n': ''}], color='#0f766e')

sec('decide', 'The proposal',
DECK1)

sec('score', 'The scoreboard',
SCORE({'GPU': '1 × H100 (assumed)', 'Requests at once': '128 with FP8 weights + cache (calc.)', 'First token': 'as Part 7', 'Tokens/s per user': '~48 at full batch (calc.)', '$ per M tokens': '~$0.11 ideal with FP8 🔶'},
      'On paper FP8 more than doubles tokens per GPU-hour ($2.50/h ÷ ~22M tokens/h). Pending: the golden-set quality test, and a real measurement replacing the ideal model. Part 9 asks what changes when Corvane wants a bigger model.')
+ REAL('turn on FP8 in vLLM', '''vllm serve Qwen/Qwen3-8B --quantization fp8 --kv-cache-dtype fp8
# then re-run the golden set and the load test from Part 5 against it''', 'that the start-up log reports a larger KV cache and higher maximum concurrency, then compare golden-set scores with the BF16 run before anything else.'))

sec('sources', 'Sources',
UL('Formats: ' + A('https://arxiv.org/abs/2209.05433', 'FP8 formats') + ', ' + A('https://arxiv.org/abs/2210.17323', 'GPTQ') + ', ' + A('https://arxiv.org/abs/2306.00978', 'AWQ') + '. Quality claims are the authors\' own.',
   'Speculative decoding: ' + A('https://arxiv.org/abs/2211.17192', 'Leviathan et al.') + ' (formulas and 2–3× result), ' + A('https://arxiv.org/abs/2401.15077', 'EAGLE') + '; engine support from the ' + A('https://github.com/vllm-project/vllm', 'vLLM README') + '.',
   'Script: <code>data/code/srv-08-cheaper/cheaper.py</code> (calculated with Part 4\'s idealised model).'))
