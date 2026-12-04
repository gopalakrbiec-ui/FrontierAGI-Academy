# Roofline: is a step limited by compute or by memory? Decode at batch b does ~2*P*b FLOPs
# while reading ~2*P bytes of BF16 weights, so its intensity is ~b FLOPs per byte (KV reads ignored here).
P = 8_190_735_360
gpus = [('RTX 4090', 165e12, 1008e9), ('L40S', 362e12, 864e9), ('A100 80GB', 312e12, 2039e9), ('H100 SXM', 989e12, 3350e9)]
print(f"{'GPU':10}{'BF16 TFLOP/s':>13}{'TB/s':>6}{'ridge (FLOP/byte)':>19}")
for g, f, b in gpus:
    print(f"{g:10}{f/1e12:13.0f}{b/1e12:6.2f}{f/b:19.0f}")
print()
print("H100, decode, ideal: time per step = max(compute time, weight-read time)")
f, bw = 989e12, 3350e9
print(f"{'batch':>6}{'FLOP/byte':>10}{'limited by':>12}{'ms/step':>9}{'tokens/s total':>16}{'per user':>10}")
for b in [1, 8, 32, 128, 295, 512]:
    tc, tm = 2 * P * b / f, 2 * P / bw
    t = max(tc, tm)
    print(f"{b:6}{b:10}{'compute' if tc > tm else 'memory':>12}{t*1000:9.2f}{b/t:16.0f}{1/t:10.0f}")
print()
print(f"prefill of 6,000 tokens: intensity ~6000 FLOP/byte, far above every ridge -> compute-limited")
