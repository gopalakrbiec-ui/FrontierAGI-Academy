# Bigger models: how many H100s, how fast with tensor parallelism, and why mixture-of-experts is different.
# Shapes from each model's config.json; speeds are ideal bounds; all-reduce latency is an ASSUMED figure.
M = {  # name: (total params, active params, layers, kv_heads, head_dim)
    'Qwen3-8B':        (8_190_735_360,   8_190_735_360,   36, 8, 128),
    'Qwen3-32B':       (32_762_123_264,  32_762_123_264,  64, 8, 128),
    'Qwen3-235B-A22B': (235_093_634_560, 22_000_000_000,  94, 4, 128)}   # 22B active: model card's rounded figure
HBM, BW, EFF = 80e9, 3.35e12, 0.7
AR = {'NVLink': 10e-6, 'PCIe': 40e-6}       # assumed time per all-reduce of one step's activations
print(f"{'model':16}{'weights BF16':>13}{'KV/token':>10}{'H100s for weights':>18}{'+55 drafter caches':>19}")
for n, (p, a, L, kv, hd) in M.items():
    kvt = 2 * L * kv * hd * 2
    w = p * 2
    g1 = -(-w // (HBM * 0.9))
    g2 = -(-(w + 55 * 6500 * kvt) // (HBM * 0.9))
    print(f"{n:16}{w/1e9:11.0f}GB{kvt/1024:8.0f}KiB{int(g1):18}{int(g2):19}")
print()
print("Qwen3-32B, one user, tensor parallel across n GPUs (each reads 1/n of the weights, then 2 all-reduces per layer)")
p, a, L = M['Qwen3-32B'][:3]
print(f"{'GPUs':>5}{'weight read':>13}{'all-reduce NVLink':>19}{'tok/s NVLink':>14}{'tok/s PCIe':>12}")
for g in [1, 2, 4, 8]:
    read = p * 2 / g / (BW * EFF)
    comm = 0 if g == 1 else 2 * L
    tn, tp = read + comm * AR['NVLink'], read + comm * AR['PCIe']
    print(f"{g:5}{read*1000:11.1f}ms{comm*AR['NVLink']*1000:17.2f}ms{1/tn:14.0f}{1/tp:12.0f}")
print()
print("Qwen3-235B-A22B: 128 experts per layer, 8 chosen per token. How many experts does one decode step touch?")
for b in [1, 8, 32, 128]:
    touched = 128 * (1 - (1 - 8 / 128) ** b)          # if choices were uniform and independent
    print(f"   batch {b:4}: ~{touched:5.1f} of 128 experts per layer -> reads ~{touched/128:4.0%} of expert weights")
print("   (real routing is not uniform; popular experts get touched more often)")
