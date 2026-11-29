# How much memory does a model need to run locally? Weights + KV cache.
# Model shapes are generic examples (dense transformers with grouped-query attention),
# not any specific model's published configuration. Rough guide only: runtimes add overhead.
MODELS = [  # name, parameters (billions), layers, KV heads, head dim
    ("4B",  4,  36, 8, 128),
    ("12B", 12, 48, 8, 128),
    ("27B", 27, 62, 8, 128),
    ("70B", 70, 80, 8, 128),
]
BITS = [16, 8, 4]
CONTEXT = [8_000, 32_000, 128_000]
HARDWARE = [("Laptop 16 GB", 16), ("Laptop 32 GB / Mac", 32), ("GPU 24 GB", 24), ("GPU 80 GB", 80)]
OVERHEAD = 1.10   # runtime buffers, activations (our assumption)

def weights_gb(params_b, bits): return params_b * 1e9 * bits / 8 / 1e9
def kv_gb(layers, kv_heads, head_dim, ctx, bytes_per=2):
    return 2 * layers * kv_heads * head_dim * ctx * bytes_per / 1e9   # keys + values, 16-bit cache

print("Weights only (GB):")
print(f"{'model':<6}" + "".join(f"{str(b) + '-bit':>9}" for b in BITS))
for name, p, *_ in MODELS:
    print(f"{name:<6}" + "".join(f"{weights_gb(p, b):>9.1f}" for b in BITS))
print("KV cache at 16-bit (GB):")
print(f"{'model':<6}" + "".join(f"{c // 1000:>8}k" for c in CONTEXT))
for name, p, L, kvh, hd in MODELS:
    print(f"{name:<6}" + "".join(f"{kv_gb(L, kvh, hd, c):>9.1f}" for c in CONTEXT))
print("Fits at 4-bit with a 32k context (weights + cache + 10%):")
for name, p, L, kvh, hd in MODELS:
    need = (weights_gb(p, 4) + kv_gb(L, kvh, hd, 32_000)) * OVERHEAD
    fits = [h for h, gb in HARDWARE if need <= gb]
    print(f"  {name:<5} needs {need:5.1f} GB -> {', '.join(fits) if fits else 'none of these'}")
