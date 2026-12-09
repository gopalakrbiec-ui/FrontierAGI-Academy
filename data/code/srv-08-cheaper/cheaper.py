# Two ways to make each token cheaper, with Part 4's idealised H100 model. Calculated, not measured.
P, BW, PEAK = 8_190_735_360, 3.35e12, 989e12
CTX, OVER, USE = 6_500, 2e9, 80e9 * 0.9
print("1) Smaller numbers: weights and KV cache formats")
print(f"{'weights':8}{'KV':6}{'weights GB':>11}{'requests':>9}{'tok/s per user':>15}{'tok/s total':>12}")
for wn, wb in [('BF16', 2), ('FP8', 1), ('INT4', 0.5625)]:
    for kn, kb in [('BF16', 2), ('FP8', 1)]:
        kv = 2 * 36 * 8 * 128 * kb
        n = int((USE - P * wb - OVER) // (CTX * kv))
        step = (P * wb + n * CTX * kv) / BW
        print(f"{wn:8}{kn:6}{P*wb/1e9:11.1f}{n:9}{1/step:15.0f}{n/step:12,.0f}")
print("   (quality cost not shown: it must be measured on your own test set, see the article)")
print()
print("2) Speculative decoding: a draft proposes g tokens, the big model checks them in one pass")
print("   expected tokens per pass = (1 - a^(g+1)) / (1 - a); speed-up = that / (g*c + 1)")
print(f"{'accept a':>9}{'g':>3}{'tokens/pass':>12}{'speed-up (c=0.05)':>19}")
for a in [0.6, 0.8, 0.9]:
    for g in [3, 5]:
        e = (1 - a ** (g + 1)) / (1 - a)
        print(f"{a:9.1f}{g:3}{e:12.2f}{e/(g*0.05+1):18.2f}x")
print()
ridge = PEAK / BW
print(f"3) When it stops helping: verifying g+1 tokens multiplies arithmetic by g+1.")
for g in [3, 5]:
    print(f"   g={g}: decode turns compute-bound above a batch of about {ridge/(g+1):.0f} (ridge {ridge:.0f} / {g+1}), weights only")
