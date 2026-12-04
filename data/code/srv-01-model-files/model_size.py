# Count Qwen3-8B's parameters from its config.json, then size it in different number formats.
cfg = dict(vocab=151936, hidden=4096, inter=12288, layers=36, q_heads=32, kv_heads=8, head_dim=128)  # from config.json
h, d = cfg['hidden'], cfg['head_dim']
attn = h * cfg['q_heads'] * d + 2 * h * cfg['kv_heads'] * d + cfg['q_heads'] * d * h   # q, k, v, o projections
mlp = 3 * h * cfg['inter']                                                             # gate, up, down
norms = 2 * h + 2 * d                                                                  # two RMSNorms + q_norm, k_norm
layer = attn + mlp + norms
emb = cfg['vocab'] * h                                                                 # input embeddings
total = cfg['layers'] * layer + emb + emb + h                                         # + untied output head + final norm
print(f"per layer: attention {attn/1e6:.1f}M  MLP {mlp/1e6:.1f}M  norms {norms}")
print(f"36 layers {36*layer/1e9:.3f}B + embeddings {emb/1e9:.3f}B + output head {emb/1e9:.3f}B")
print(f"total {total:,}  (Hugging Face reports 8,190,735,360: {'match' if total == 8_190_735_360 else 'MISMATCH'})")
print()
fmts = [('BF16', 16), ('FP8', 8), ('INT4 + scales (~4.5 bits)', 4.5)]
gpus = [('RTX 4090', 24), ('L40S', 48), ('A100 80GB', 80), ('H100 80GB', 80)]
print(f"{'format':28}{'weights GB':>11}  fits (weights < 90% of memory)")
for name, bits in fmts:
    gb = total * bits / 8 / 1e9
    fits = ', '.join(g for g, m in gpus if gb < 0.9 * m)
    print(f"{name:28}{gb:11.2f}  {fits}")
