# One request, end to end: a first-principles time budget for one Corvane drafter call.
# Ideal-hardware estimates from published specs, NOT measurements. Inputs marked "assumed" are ours.
P = 8_190_735_360          # Qwen3-8B parameters (Hugging Face safetensors total)
BYTES = 2                  # bfloat16 weights
PEAK = 989e12              # H100 SXM dense BF16 FLOP/s (NVIDIA data sheet)
BW = 3.35e12               # H100 SXM HBM3 bytes/s (NVIDIA data sheet)
MFU, MBU = 0.5, 0.7        # assumed share of peak compute / bandwidth actually reached

prompt, out = 6_000, 500   # assumed: instructions + extracted fields; a one-page summary
prefill = 2 * P * prompt / (PEAK * MFU)          # ~2 FLOPs per parameter per token
per_tok = P * BYTES / (BW * MBU)                 # each new token reads every weight once
print(f"weights in memory      {P*BYTES/1e9:6.2f} GB")
print(f"prefill {prompt} tokens   {prefill*1000:6.0f} ms  (compute-limited)")
print(f"decode, per token      {per_tok*1000:6.1f} ms  (memory-limited) = {1/per_tok:.0f} tokens/s")
print(f"decode {out} tokens      {out*per_tok:6.2f} s")
print(f"whole request          {prefill+out*per_tok:6.2f} s, of which decode {out*per_tok/(prefill+out*per_tok):.0%}")

# Load, assumed: Corvane-wide use (drafter, claims summaries, staff assistant)
month, days, hours, peak_x = 2_000_000, 22, 10, 3
rate = month / (days * hours * 3600) * peak_x    # requests per second at peak
conc = rate * (prefill + out * per_tok)          # Little's law: in flight = rate x time
print(f"peak arrival rate      {rate:6.1f} requests/s")
print(f"requests in flight     {conc:6.0f}  (Little's law)")
