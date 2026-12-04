# How many Corvane drafter requests fit on one GPU at once, and how fast each one then runs.
# Ideal-hardware estimates; "assumed" inputs are ours. vLLM's default gpu_memory_utilization is 0.9.
P, WB = 8_190_735_360, 2
KV_TOK = 2 * 36 * 8 * 128 * 2                     # bytes per token (K and V, all layers, BF16)
ctx = 6_500                                        # assumed: 6,000 prompt + 500 output
OVERHEAD = 2e9                                     # assumed: activations, CUDA graphs, buffers
print(f"KV cache: {KV_TOK/1024:.0f} KiB per token, {ctx*KV_TOK/1e9:.2f} GB per request, "
      f"{32768*KV_TOK/1e9:.1f} GB at the full 32,768-token context")
print()
print(f"{'GPU':10}{'memory':>7}{'KV budget GB':>13}{'requests':>9}{'ms/step':>9}{'tok/s per user':>15}{'tok/s total':>12}")
for g, mem, bw in [('RTX 4090', 24, 1008), ('L40S', 48, 864), ('A100 80GB', 80, 2039), ('H100 SXM', 80, 3350)]:
    budget = mem * 1e9 * 0.9 - P * WB - OVERHEAD
    n = max(0, int(budget // (ctx * KV_TOK)))
    step = (P * WB + n * ctx * KV_TOK) / (bw * 1e9)   # weights once + every request's cache
    print(f"{g:10}{mem:6}G{budget/1e9:13.1f}{n:9}{step*1000:9.1f}{1/step:15.0f}{n/step:12.0f}")
print()
price = 2.50                                       # assumed rental price, $ per H100-hour
n = int((80e9 * 0.9 - P * WB - OVERHEAD) // (ctx * KV_TOK))
step = (P * WB + n * ctx * KV_TOK) / 3350e9
print(f"H100 at full batch: {n/step*3600/1e6:.1f}M output tokens/hour -> ${price/(n/step*3600/1e6):.2f} per million (ideal, at ${price}/h)")
