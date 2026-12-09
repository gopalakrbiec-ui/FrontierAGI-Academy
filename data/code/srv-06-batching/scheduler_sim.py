# One GPU, three scheduling policies, the same arrivals. A step-by-step SIMULATION with an idealised
# cost model (Part 4): each step reads all weights plus every running request's KV cache at 70% of
# H100 bandwidth, plus prefill arithmetic at 50% of peak. Not a measurement of any engine.
import random
P, W, KV = 8_190_735_360, 8_190_735_360 * 2, 147_456
BW, PEAK = 3.35e12 * 0.7, 989e12 * 0.5
MAX_RUN = 55                                   # KV cache room for ~55 drafter requests (Part 4)

def arrivals(rate, n, seed=3):
    random.seed(seed); t, out = 0.0, []
    for i in range(n):
        t += random.expovariate(rate)
        out.append([t, max(500, int(random.gauss(6000, 1500))), max(50, int(random.gauss(500, 150)))])
    return out

def run(policy, rate=6.0, n=600, chunk=2048, static_batch=16):
    reqs = arrivals(rate, n); now, i = 0.0, 0
    waiting, running, done = [], [], []
    while len(done) < n:
        while i < n and reqs[i][0] <= now: waiting.append({'arr': reqs[i][0], 'pin': reqs[i][1], 'pout': reqs[i][2], 'pre': 0, 'gen': 0, 'ttft': None, 'tok': []}); i += 1
        if policy == 'static':                  # fill a batch, run it to the end, only then admit more
            if not running and (len(waiting) >= static_batch or (waiting and i == n)):
                running, waiting = waiting[:static_batch], waiting[static_batch:]
        else:                                   # continuous: admit whenever there is room
            while waiting and len(running) < MAX_RUN: running.append(waiting.pop(0))
        if not running: now = reqs[i][0] if i < n else now + 0.001; continue
        budget = chunk if policy == 'chunked' else 10**9
        pre_tok = 0
        for r in running:                       # prefill work this step
            if r['pre'] < r['pin'] and budget > 0:
                take = min(r['pin'] - r['pre'], budget); r['pre'] += take; budget -= take; pre_tok += take
        ctx = sum(r['pre'] + r['gen'] for r in running)
        step = (W + ctx * KV) / BW + 2 * P * pre_tok / PEAK
        now += step
        for r in running:                       # every fully-prefilled request emits one token
            if r['pre'] == r['pin']:
                if r['ttft'] is None: r['ttft'] = now - r['arr']
                r['gen'] += 1; r['tok'].append(now)
        for r in [r for r in running if r['gen'] >= r['pout']]:
            running.remove(r); done.append(r)
    pct = lambda xs, q: sorted(xs)[int(q * (len(xs) - 1))]
    ttft = [r['ttft'] for r in done]
    gaps = [b - a for r in done for a, b in zip(r['tok'], r['tok'][1:])]
    return pct(ttft, .5), pct(ttft, .95), pct(gaps, .95) * 1000, pct(gaps, .99) * 1000, max(gaps) * 1000, sum(r['gen'] for r in done) / now

print("A) Same arrivals (1.5 requests/s), three policies")
print(f"{'policy':22}{'TTFT p50':>9}{'TTFT p95':>9}{'gap p95':>9}{'gap p99':>9}{'worst':>8}{'tok/s':>7}")
for name, pol, ch in [('static batches of 16', 'static', 0), ('continuous', 'continuous', 0), ('chunked, 2,048/step', 'chunked', 2048), ('chunked, 512/step', 'chunked', 512)]:
    a, b, c, d, m, e = run(pol, rate=1.5, chunk=ch or 2048)
    print(f"{name:22}{a:8.2f}s{b:8.2f}s{c:7.0f}ms{d:7.0f}ms{m:6.0f}ms{e:7,.0f}")
print()
print("B) Chunked prefill (512 tokens/step), rising load: where does one GPU stop meeting the targets?")
print(f"{'req/s':>6}{'TTFT p95':>10}{'gap p95':>9}{'meets both?':>13}")
for rate in [1.0, 1.5, 1.8, 2.0, 2.5, 7.6]:
    a, b, c, d, m, e = run('chunked', rate=rate, chunk=512)
    print(f"{rate:6.1f}{b:9.2f}s{c:7.0f}ms{'yes' if b < 1 and c < 33 else 'no':>13}")
print("\n(600 drafter-like requests per run; targets: TTFT p95 < 1 s, gap between tokens p95 < 33 ms)")
