HERO = ('Corvane\'s underwriters like the summaries but want better ones, so Dev is asked to try bigger models: a dense 32-billion-parameter model and a mixture-of-experts model with 235 billion parameters, of which only 22 billion work on each token. '
        'Neither fits Part 4\'s picture of one model on one GPU. This part shows the ways to split a model, what each costs, and why "235B" and "22B active" are both true.')

Q32 = 'https://huggingface.co/Qwen/Qwen3-32B'
Q235 = 'https://huggingface.co/Qwen/Qwen3-235B-A22B'

sec('why', 'Why split a model at all',
P('Two reasons, and they need different splits. <b>Memory</b>: the weights plus the KV cache for enough users do not fit on one GPU. <b>Speed</b>: one GPU\'s bandwidth limits how fast one user\'s tokens come, and splitting the weights across GPUs lets them be read in parallel.')
+ RUN('many_gpus.py')
+ P('The first table, from each model\'s own config.json (' + A(Q32, 'Qwen3-32B') + ', ' + A(Q235, 'Qwen3-235B-A22B') + '): the 32B model\'s weights fit on one H100, but not with 55 drafter caches beside them; the 235B model needs about seven H100s for its weights alone, in 16-bit form.')
+ PREDICT('moe', 'The mixture-of-experts model has 235B parameters but uses 22B per token. How much GPU memory do its weights need in 16-bit form?', ['About 44 GB (22B × 2 bytes)', 'About 470 GB (235B × 2 bytes)', 'Somewhere in between'], 1,
          '<b>About 470 GB.</b> Every expert must be in memory, because any token may be routed to any of them. "22B active" describes arithmetic per token, not memory.')
+ PROG)

sec('ways', 'Four ways to spread the work',
TBL(['Split', 'What each GPU holds', 'What crosses between GPUs', 'Good for', 'Cost'], [
    ['Tensor parallel', 'A slice of every layer\'s weight matrices', 'Partial results, twice per layer, every token (all-reduce)', 'Faster tokens for one user; big models in one server', 'Needs very fast links between the GPUs'],
    ['Pipeline parallel', 'A block of whole layers', 'Activations between stages', 'Models too big for one server', 'Stages wait for each other ("bubbles") unless many requests are in flight'],
    ['Data parallel (replicas)', 'A full copy of the model', 'Nothing (separate requests)', 'More users, the same model', 'Each copy needs all the memory'],
    ['Expert parallel', 'A subset of the experts (mixture-of-experts models)', 'Tokens sent to whichever GPU holds their experts', 'Large MoE models', 'All-to-all traffic; uneven load when some experts are popular']])
+ P('Tensor parallelism for transformers was set out in ' + A('https://arxiv.org/abs/1909.08053', 'Megatron-LM (Shoeybi et al., 2019)') + '; splitting experts across devices in ' + A('https://arxiv.org/abs/2006.16668', 'GShard (Lepikhin et al., 2020)') + '. vLLM lists tensor, pipeline, data, expert and context parallelism among its features.'))

sec('links', 'The link between GPUs decides tensor parallelism',
P('In the script\'s second table, splitting Qwen3-32B over more GPUs cuts the weight-reading time per token in proportion, but adds two synchronisations per layer, 128 per token. With an assumed 10 µs per synchronisation over NVLink 🔶, eight GPUs give one user about 210 tokens/s; over PCIe at an assumed 40 µs, about 116.')
+ FACT('Data-sheet link speeds.', 'NVIDIA lists 900 GB/s of NVLink bandwidth for the H100 SXM and 128 GB/s for PCIe Gen5 (' + A('https://www.nvidia.com/en-us/data-center/h100/', 'H100 data sheet') + '). For the small messages of one decode step, the delay per synchronisation matters more than bandwidth, which is why our figures are assumed latencies, not derived from these numbers.')
+ P('<i>Our reading:</i> tensor parallelism belongs inside one server with fast GPU-to-GPU links. Across servers, use replicas or pipeline stages instead.'))

sec('moe', 'Mixture of experts: cheap arithmetic, expensive memory',
P('Each of Qwen3-235B-A22B\'s 94 layers has 128 experts, and a router sends each token to 8 of them (from its ' + A(Q235 + '/blob/main/config.json', 'config.json') + '). One token does the arithmetic of a 22B model. But the third table shows the catch for serving: with a batch of 32 different requests, those requests together touch most of the experts in every layer, so the GPUs read most of the 470 GB of weights each step anyway.')
+ UL('<b>For one user</b>, a MoE model is fast for its size: few weights are read per token.',
     '<b>For a full batch</b>, it behaves more like its total size for memory reads, while its arithmetic stays small. Its advantage then is quality per unit of compute, not memory.',
     '<b>It needs many GPUs</b> just to hold it, so it only pays at high, steady traffic.')
+ HYP('bigger model', 'Test Qwen3-32B in FP8 on 2 H100s per replica (tensor parallel within a server) against the 8B on the golden set; do not try the 235B model.', 'The 32B model fits two GPUs with room for caches; the 235B model needs a full 8-GPU server per replica, which Corvane\'s traffic cannot keep busy.',
      'Use a hosted API for the largest model and keep the 8B for bulk work.', 'Golden-set results showing the 8B is good enough (then stay small), or that only the largest model is.'))

sec('score', 'The scoreboard',
SCORE({'GPU': '2 × H100 per 32B replica (plan)', 'Requests at once': 'to be measured', 'First token': 'to be measured', 'Tokens/s per user': '~66 ideal at TP=2', '$ per M tokens': '~2× the 8B per replica-hour'},
      'A 32B replica costs two GPUs, so it must be clearly better on the golden set to justify it. Part 10 takes whichever model wins and runs it on a cluster.')
+ REAL('serve the 32B model on two GPUs', '''vllm serve Qwen/Qwen3-32B --tensor-parallel-size 2 --quantization fp8 --max-model-len 16384
# check the GPUs are linked by NVLink, not only PCIe:
nvidia-smi topo -m''', 'NV-type links between the two GPUs in the topology table; if they only share PCIe, expect noticeably slower tokens.')
+ YT('Why does a batch of 32 requests make a mixture-of-experts model read most of its weights?', ['Each request picks 8 of 128 experts per layer, and different requests pick different ones. Together 32 requests cover most experts, so most expert weights are read in that step.']))

sec('sources', 'Sources',
UL('Models: ' + A(Q32, 'Qwen3-32B') + ' and ' + A(Q235, 'Qwen3-235B-A22B') + ' model cards and config files (layers, heads, experts, parameter counts, Apache 2.0 licence).',
   'Parallelism: ' + A('https://arxiv.org/abs/1909.08053', 'Megatron-LM') + ', ' + A('https://arxiv.org/abs/2006.16668', 'GShard') + '; engine support from the ' + A('https://github.com/vllm-project/vllm', 'vLLM README') + '.',
   'Link speeds: ' + A('https://www.nvidia.com/en-us/data-center/h100/', 'H100 data sheet') + '. All-reduce latencies in the script are assumptions.',
   'Script: <code>data/code/srv-09-many-gpus/many_gpus.py</code>.'))
