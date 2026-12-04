HERO = ('Before a model can answer anything it has to be loaded, and before it can be loaded someone has to know what is in the download. '
        'Dev opens the Qwen3-8B repository file by file, counts its 8,190,735,360 parameters from the config alone, and works out how much GPU memory each number format needs.')

sec('files', 'What is in the download',
P('A model on Hugging Face is a folder of ordinary files. Qwen3-8B\'s repository holds these:')
+ TBL(['File', 'What it is', 'Where it matters later'], [
    ['<code>config.json</code>', 'The shape of the network: layers, hidden size, heads, vocabulary', 'Every memory calculation in this series (Parts 1, 4, 9)'],
    ['<code>generation_config.json</code>', 'Default sampling: temperature 0.6, top-p 0.95, top-k 20', 'Output quality and length (Part 2)'],
    ['<code>tokenizer.json</code>, <code>vocab.json</code>, <code>merges.txt</code>, <code>tokenizer_config.json</code>', 'How text becomes token IDs, and the chat template', 'Token counts, prices, prompt format (Part 2)'],
    ['<code>model-00001-of-00005.safetensors</code> … <code>00005</code>', 'The weights, split into five shards', 'Loading time and memory (Part 5)'],
    ['<code>model.safetensors.index.json</code>', 'Which tensor lives in which shard', 'Loading, and splitting across GPUs (Part 9)'],
    ['<code>LICENSE</code>', 'Apache 2.0', 'Whether Corvane may use it commercially: yes']])
+ FACT('Safetensors, in one line.', 'Each shard starts with 8 bytes giving the length of a JSON header; the header lists every tensor\'s name, number format, shape and byte offsets; raw numbers follow. '
       'Loading is a memory copy, with no code executed, which is why it replaced Python pickle files (' + A('https://huggingface.co/docs/safetensors/index', 'safetensors docs') + ').')
+ PROG)

sec('config', 'Reading config.json',
TBL(['Field', 'Value', 'What it means'], [
    ['num_hidden_layers', '36', 'The model is 36 identical blocks stacked'],
    ['hidden_size', '4,096', 'Each token is a list of 4,096 numbers inside the model'],
    ['num_attention_heads / num_key_value_heads', '32 / 8', 'Grouped-query attention: 4 query heads share each key/value head, so the KV cache is 4× smaller (Part 4)'],
    ['head_dim', '128', 'Size of each attention head'],
    ['intermediate_size', '12,288', 'Width of each block\'s feed-forward layer, where most parameters live'],
    ['vocab_size', '151,936', 'How many different tokens exist'],
    ['tie_word_embeddings', 'false', 'Input and output embeddings are separate matrices, so they are counted twice'],
    ['torch_dtype', 'bfloat16', 'Weights are stored as 16-bit numbers: 2 bytes each'],
    ['max_position_embeddings', '40,960', 'Position limit in the config; the model card states 32,768 tokens natively, 131,072 with YaRN scaling']]))

sec('count', 'Counting the parameters from the config',
PREDICT('bf16-size', 'How much memory do Qwen3-8B\'s weights take in their stored 16-bit format?', ['About 8 GB', 'About 16 GB', 'About 32 GB'], 1,
        '<b>About 16.4 GB</b>: 8.19 billion parameters × 2 bytes. The "8B" in the name is the parameter count, not gigabytes.')
+ RUN('model_size.py')
+ P('The count matches the figure Hugging Face reports to the last digit, which is the point: <b>every memory number in this series can be derived from config.json</b>. '
    'Notice where the parameters are. The feed-forward layers hold 151 million per block against 42 million for attention, and the two embedding matrices add 1.2 billion between them, because the vocabulary is large.'))

CALC = r'''<div class="calc" id="szc"><h4>🧮 Weight-size calculator</h4>
<label>Parameters (billions)<input type="number" id="szp" value="8.19" step="0.1" min="0.1"></label>
<label>Number format<select id="szf"><option value="16">BF16 / FP16 (2 bytes)</option><option value="8">FP8 / INT8 (1 byte)</option><option value="4.5">INT4 + scales (~4.5 bits)</option></select></label>
<div class="calc-out" id="szo"></div><small>Weights only. Part 4 adds the KV cache, which is what really limits how many users fit.</small></div>
<script>(function(){''' + GPUS_JS + r'''
function u(){var p=+document.getElementById('szp').value,b=+document.getElementById('szf').value,gb=p*b/8;
document.getElementById('szo').innerHTML='<div><span>Weights</span><b>'+gb.toFixed(1)+' GB</b></div>'+GPUS.map(function(g){var f=gb/(g[1]*0.9);
return '<div><span>'+g[0]+' ('+g[1]+' GB)</span><b>'+(f<1?'✅ '+Math.round(f*100)+'% of usable':'❌ does not fit')+'</b></div>';}).join('');}
['szp','szf'].forEach(function(i){document.getElementById(i).addEventListener('input',u);});u();})();</script>'''

sec('formats', 'Number formats and which GPU they fit',
P('The same model can be stored in fewer bits. Part 8 measures what that costs in quality; here we only count bytes. Try 70 billion parameters to see why Part 9 needs several GPUs.')
+ CALC
+ P('For Corvane\'s 8B model, every GPU on the list holds the weights even in 16-bit format. That is misleading: <i>fitting the weights</i> and <i>serving 28 users at once</i> are different questions, and the RTX 4090 that fits the weights has only about 3 GB left over for anything else.')
+ REAL('download a pinned version', '''pip install -U huggingface_hub
huggingface-cli download Qwen/Qwen3-8B --revision <commit-hash> --local-dir ./qwen3-8b
python -c "import json;print(json.load(open('qwen3-8b/model.safetensors.index.json'))['metadata'])"''',
       'pin a commit hash, not "main", so the weights cannot change under a running service; the index file\'s metadata gives the total size in bytes.'))

sec('score', 'The scoreboard',
SCORE({'GPU': 'H100 (assumed)', 'Requests at once': '28 needed', 'First token': '~0.2 s ideal', 'Tokens/s per user': '~143 ideal'}, 'New fact: the weights take 16.4 GB, leaving about 55 GB of an H100\'s usable memory for everything else.')
+ YT('Why does Dev pin a commit hash when downloading?', ['If the repository is updated, an unpinned download could silently change the model in production; a pinned hash makes the service reproducible and auditable.']))

sec('sources', 'Sources',
UL('Model: ' + A(QWEN, 'Qwen3-8B model card') + ', ' + A(QWEN + '/blob/main/config.json', 'config.json') + ', ' + A(QWEN + '/blob/main/generation_config.json', 'generation_config.json') + '.',
   'File format: ' + A('https://huggingface.co/docs/safetensors/index', 'safetensors documentation') + '. Grouped-query attention: ' + A('https://arxiv.org/abs/2305.13245', 'Ainslie et al., 2023') + '.',
   GPU_SRC,
   'Script: <code>data/code/srv-01-model-files/model_size.py</code>.'))
