# Two memory tricks, counted. (1) Reserve-for-the-maximum vs paged blocks. (2) Prefix caching.
# Calculated with Part 4's numbers and assumed request shapes; not engine measurements.
import random
KV, BUDGET, BLOCK = 147_456, 53.6e9, 16          # bytes/token, H100 KV budget (Part 4), tokens per block
random.seed(5)
lens = [max(300, int(random.gauss(6500, 1600))) for _ in range(10_000)]   # prompt + output, drafter-like
avg = sum(lens) / len(lens)
print("1) How many requests fit at once")
for name, per in [('reserve max length 16,384', 16_384), ('reserve max length 8,192', 8_192),
                  ('paged, 16-token blocks', avg + BLOCK / 2), ('exact (no waste)', avg)]:
    n = int(BUDGET // (per * KV))
    print(f"   {name:28}{n:5} requests   waste {max(0, 1 - avg / per):5.0%}")
print()
print("2) Prefix caching: the drafter's 1,500-token instructions are identical in every request")
shared, prompt = 1_500, 6_000
P, PEAK = 8_190_735_360, 989e12 * 0.5
for hit in [0.0, 0.5, 0.9]:
    pre = prompt - hit * shared
    print(f"   cache hit rate {hit:4.0%}: prefill {pre:6,.0f} tokens -> {2*P*pre/PEAK*1000:5.0f} ms first-token compute")
turns = 6
print(f"   staff assistant, {turns}-turn chat of 2,500-token turns: without cache "
      f"{sum(2500*k for k in range(1, turns+1)):,} prefill tokens, with cache {2500*turns:,}")
