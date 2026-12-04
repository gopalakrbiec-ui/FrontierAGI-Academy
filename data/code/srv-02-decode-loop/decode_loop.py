# The decode loop as a counter: how many bytes each step must read, and what that means for speed.
# Ideal-hardware lower bounds from data-sheet bandwidth; real engines reach a fraction of it.
WEIGHTS = 8_190_735_360 * 2                 # Qwen3-8B in BF16, bytes
KV_PER_TOKEN = 2 * 36 * 8 * 128 * 2         # K and V, 36 layers, 8 KV heads, head_dim 128, 2 bytes
prompt, out = 6_000, 500

read = 0
for step in range(out):                     # one forward pass per new token
    ctx = prompt + step                     # every earlier token is in the KV cache
    read += WEIGHTS + ctx * KV_PER_TOKEN    # all weights + the whole cache, every step
print(f"KV cache per token        {KV_PER_TOKEN:,} bytes")
print(f"bytes read for {out} tokens {read/1e12:.2f} TB  (weights alone {out*WEIGHTS/1e12:.2f} TB)")
print()
print(f"{'GPU':10}{'GB/s':>7}{'ms/token':>10}{'tokens/s':>10}{'500 tokens':>12}")
for g, bw in [('RTX 4090', 1008), ('L40S', 864), ('A100 80GB', 2039), ('H100 SXM', 3350)]:
    t = read / (bw * 1e9)                   # 100% of bandwidth: a floor, not a forecast
    print(f"{g:10}{bw:7}{t/out*1000:10.1f}{out/t:10.0f}{t:11.1f}s")
